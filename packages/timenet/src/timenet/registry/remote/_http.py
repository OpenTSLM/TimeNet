"""The HTTP transport for :class:`~timenet.registry.RemoteRegistry`.

Owns how the SDK talks to the hosted registry. It prefixes ``/api/v1`` and attaches the bearer token
and a ``timenet/<version>`` User-Agent to API calls. It resolves presigned download URLs without
leaking the token to object storage. It maps HTTP status codes and network failures onto TimeNet
errors. A sync :class:`httpx.Client` serves the control plane. :meth:`new_async_client` hands out an
:class:`httpx.AsyncClient` sharing the same configuration for the parallel downloader.
"""

import asyncio
from collections.abc import Awaitable, Callable, Generator, Mapping
from contextlib import contextmanager
import importlib.metadata
import logging
import math
import time
from typing import Any, BinaryIO, cast

import httpx

from timenet.errors import TimeNetDatasetNotFoundError, TimeNetRegistryError, TimeNetUnreachableError


_LOG = logging.getLogger(__name__)

API_PREFIX = "/api/v1"
_STREAM_CHUNK_BYTES = 1 << 20

# 429 retry: the service rate-limits, so a burst of calls (per-file presign resolves during a
# download) can be told to back off. Retry a bounded number of times, waiting the Retry-After the
# service asks for, capped so a hostile header cannot stall the client indefinitely.
_MAX_RETRIES = 5
_MAX_RETRY_WAIT_SECONDS = 30.0
_DEFAULT_BACKOFF_SECONDS = 1.0


def _retry_after_seconds(response: httpx.Response, attempt: int) -> float:
    """Return how long to wait before retrying a 429, from ``Retry-After`` or exponential backoff.

    Args:
        response: The 429 response.
        attempt: The zero-based retry attempt, used for the backoff when no header is present.

    Returns:
        The delay in seconds. A ``Retry-After`` is returned as sent, so a retry never comes early.
    """
    delay = _DEFAULT_BACKOFF_SECONDS * 2**attempt
    try:
        # The service sends an integer number of seconds. An HTTP date, or a negative or
        # non-finite value, falls back to the backoff.
        header = float(response.headers.get("retry-after", "nan"))
    except ValueError:
        header = math.nan
    if math.isfinite(header) and header >= 0:
        delay = header
    return delay


def _retry_delay(response: httpx.Response, attempt: int, waited: float) -> float | None:
    """Return how long to wait before retrying a response, or ``None`` to stop.

    Logs a warning for each retry so a caller sees why a download pauses.

    Args:
        response: The response to the last attempt.
        attempt: The zero-based retry attempt.
        waited: The seconds already spent waiting on earlier retries.

    Returns:
        The delay in seconds, or ``None`` if the response is not a 429 or the delay does not fit the
        remaining wait budget. Then the caller surfaces the 429 at once, with the server's Retry-After.
    """
    if response.status_code != httpx.codes.TOO_MANY_REQUESTS:
        return None
    delay = _retry_after_seconds(response, attempt)
    if waited + delay > _MAX_RETRY_WAIT_SECONDS:
        return None
    _LOG.warning(
        "registry rate-limited (429) on %s, retrying in %gs (retry %d)",
        response.request.url.path,
        delay,
        attempt + 1,
    )
    return delay


def _send_with_retry(send: Callable[[], httpx.Response]) -> httpx.Response:
    """Issue a request, retrying while the service answers 429, honoring Retry-After.

    Args:
        send: Issues the request and returns the response; called again for each retry.

    Returns:
        The first non-429 response, or the last 429 once the retry budget is spent (so the caller's
        :func:`_raise_for_status` still surfaces it).
    """
    waited = 0.0
    for attempt in range(_MAX_RETRIES):
        response = send()
        delay = _retry_delay(response, attempt, waited)
        if delay is None:
            return response
        time.sleep(delay)
        waited += delay
    return send()


async def _send_with_retry_async(
    send: Callable[[], Awaitable[httpx.Response]], rate_limited: asyncio.Lock
) -> httpx.Response:
    """Issue an async request, retrying while the service answers 429, honoring Retry-After.

    Requests run in parallel until the service answers 429. Then they queue, and only the first one
    retries. If all of them retried, they would compete for the few requests that the service allows,
    and some would run out of retries. The service also blocks callers that send too many requests, and
    it counts the refused ones.

    The delay that the service asks for starts when its answer arrives, so the time in the queue counts
    toward it. Requests that were refused together can therefore all retry once the same delay is over.

    Args:
        send: Issues the request and returns the response; called again for each retry.
        rate_limited: Held by the request that waits for the service. The requests of a download share it.

    Returns:
        The first non-429 response, or the last 429 once the retry budget is spent.
    """
    loop = asyncio.get_running_loop()
    response = None if rate_limited.locked() else await send()
    answered_at = loop.time()
    if response is not None and response.status_code != httpx.codes.TOO_MANY_REQUESTS:
        return response
    async with rate_limited:
        waited = 0.0
        if response is None:
            response = await send()
            answered_at = loop.time()
        for attempt in range(_MAX_RETRIES):
            delay = _retry_delay(response, attempt, waited)
            if delay is None:
                return response
            await asyncio.sleep(max(0.0, answered_at + delay - loop.time()))
            waited += delay
            response = await send()
            answered_at = loop.time()
        return response


@contextmanager
def _reaching(where: str) -> Generator[None]:
    """Name ``where`` in the error of a request that fails on the network.

    Args:
        where: The registry or storage location to name in the error.

    Raises:
        TimeNetUnreachableError: If a request fails to reach ``where``.
    """
    try:
        yield
    except httpx.TransportError as error:
        raise TimeNetUnreachableError(f"cannot reach {where}: {error}") from error


def timenet_user_agent() -> str:
    """Return the ``timenet/<version>`` User-Agent used for backend tracing.

    Returns:
        The User-Agent string; ``timenet/0+unknown`` if the package metadata is unavailable.
    """
    try:
        version = importlib.metadata.version("timenet")
    except importlib.metadata.PackageNotFoundError:
        version = "0+unknown"
    return f"timenet/{version}"


class RegistryForbiddenError(TimeNetRegistryError):
    """The registry service refused the request (403)."""


def _refusal_reason(response: httpx.Response) -> str:
    """Return the reason that the service gives for a 401 or a 403.

    Args:
        response: The error response.

    Returns:
        The whole ``detail`` text of a JSON body, otherwise the start of the body.
    """
    try:
        detail = response.json()["detail"]
    except (ValueError, KeyError, TypeError):
        detail = None
    return detail if isinstance(detail, str) else response.text[:200]


def _raise_for_status(response: httpx.Response, *, anonymous: bool = False) -> None:
    """Map an error response onto a TimeNet error.

    Args:
        response: The response to check.
        anonymous: The request went to the registry API without a token. Then a 401 or a 403 says how to set one.

    Raises:
        TimeNetDatasetNotFoundError: On 404.
        RegistryForbiddenError: On 403, with the reason that the service gives.
        TimeNetRegistryError: On any other 4xx/5xx, with the status and a body snippet. A 401 carries the reason
            that the service gives.
    """
    if not response.is_error:
        return
    body = response.text[:200]
    if response.status_code == httpx.codes.NOT_FOUND:
        raise TimeNetDatasetNotFoundError(f"registry 404 for {response.request.url}: {body}")
    if response.status_code == httpx.codes.TOO_MANY_REQUESTS:
        retry = response.headers.get("retry-after", "?")
        raise TimeNetRegistryError(f"registry rate-limited (429), retry after {retry}s: {body}")
    failed = f"registry request to {response.request.url} failed ({response.status_code})"
    hint = ". Set TIMENET_TOKEN or pass token= to RemoteRegistry." if anonymous else ""
    refused = f"{failed}: {_refusal_reason(response)}{hint}"
    if response.status_code == httpx.codes.FORBIDDEN:
        raise RegistryForbiddenError(refused)
    if response.status_code == httpx.codes.UNAUTHORIZED:
        raise TimeNetRegistryError(refused)
    raise TimeNetRegistryError(f"{failed}: {body}")


def _download_path(dataset_id: str, version: str, relpath: str) -> str:
    """Return the API path for a version-relative file's presigned download.

    Args:
        dataset_id: The ``org/name`` id.
        version: The version string.
        relpath: The version-relative file path.

    Returns:
        The ``/api/v1/datasets/.../download/...`` path.
    """
    return f"{API_PREFIX}/datasets/{dataset_id}/{version}/download/{relpath}"


def _redirect_target(response: httpx.Response, path: str, *, anonymous: bool) -> str:
    """Return a download response's redirect ``Location``, or raise if it did not redirect.

    Args:
        response: The download response fetched with ``follow_redirects=False``.
        path: The requested path, for the error message.
        anonymous: The request carried no token.

    Returns:
        The presigned URL from the ``Location`` header.

    Raises:
        TimeNetRegistryError: If the response is not a redirect.
    """
    if response.is_redirect:
        return response.headers["location"]
    _raise_for_status(response, anonymous=anonymous)
    raise TimeNetRegistryError(f"expected a redirect from {path}, got {response.status_code}")


class RegistryHttpClient:
    """An HTTP client for the registry API and signed file URLs."""

    @property
    def token(self) -> str | None:
        """The bearer token sent to the registry API, if any."""
        return self._token

    @property
    def transport(self) -> httpx.BaseTransport | None:
        """The httpx transport override, used by tests."""
        return self._transport

    def __init__(
        self,
        base_url: str,
        *,
        token: str | None = None,
        timeout: float = 30.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        """Open a client against a registry service root.

        Args:
            base_url: The service root, e.g. ``https://registry.timenet.ai``. A trailing slash is
                stripped. The ``/api/v1`` prefix is added per request.
            token: Bearer token, or ``None`` for anonymous.
            timeout: Per-request timeout in seconds.
            transport: An httpx transport for testing (e.g. ``httpx.MockTransport``). ``None`` uses the
                default network transport.
        """
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._timeout = timeout
        self._transport = transport
        self._user_agent = timenet_user_agent()
        # follow_redirects=True so a presigned object-store GET that 3xx-redirects (an S3 region
        # redirect, a CDN in front of storage) is followed to the bytes; resolve_presigned overrides
        # this per-call with follow_redirects=False to capture the API's own download redirect.
        self._client = httpx.Client(
            base_url=self._base_url,
            transport=transport,
            timeout=timeout,
            follow_redirects=True,
        )

    def api_headers(self) -> dict[str, str]:
        """Return the headers for a registry API call: the User-Agent plus, when set, the token.

        The ``timenet/<version>`` User-Agent identifies the SDK to the backend for tracing and the
        bearer token authenticates the call. Both stay on API calls only; presigned object-store
        requests send neither.

        Returns:
            A dict with ``User-Agent`` and, when a token is set, ``Authorization``.
        """
        headers = {"User-Agent": self._user_agent}
        if self._token:
            headers["Authorization"] = f"Bearer {self._token}"
        return headers

    def get_text(self, path: str) -> str:
        """Fetch the text body from a registry API path.

        Args:
            path: A path under ``/api/v1``.

        Returns:
            The response text.
        """
        with _reaching(self._base_url):
            response = _send_with_retry(lambda: self._client.get(f"{API_PREFIX}{path}", headers=self.api_headers()))
        _raise_for_status(response, anonymous=not self._token)
        return response.text

    def post(self, path: str, *, content: bytes | None = None, json: Any = None) -> httpx.Response:
        """POST to an API path with a raw body or a JSON body.

        Args:
            path: A path under ``/api/v1``.
            content: The request bytes, mutually exclusive with ``json``.
            json: A JSON-serializable body.

        Returns:
            The raw response (already status-checked).
        """
        with _reaching(self._base_url):
            response = _send_with_retry(
                lambda: self._client.post(f"{API_PREFIX}{path}", content=content, json=json, headers=self.api_headers())
            )
        _raise_for_status(response, anonymous=not self._token)
        return response

    def resolve_presigned(self, dataset_id: str, version: str, relpath: str) -> str:
        """Get a signed download URL for a dataset file.

        Args:
            dataset_id: The ``org/name`` id.
            version: The version string.
            relpath: The version-relative file path.

        Returns:
            The presigned URL from the redirect ``Location``.

        Raises:
            TimeNetRegistryError: If the download endpoint does not redirect.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _redirect_target
        path = _download_path(dataset_id, version, relpath)
        with _reaching(self._base_url):
            response = _send_with_retry(
                lambda: self._client.get(path, headers=self.api_headers(), follow_redirects=False)
            )
        return _redirect_target(response, path, anonymous=not self._token)

    def stream_to(self, url: str, sink: BinaryIO) -> None:
        """Stream a presigned URL's bytes into a binary sink (no auth header).

        Args:
            url: The presigned URL.
            sink: A writable binary file object.
        """
        with _reaching(f"the storage of {self._base_url}"), self._client.stream("GET", url) as response:
            if response.is_error:
                response.read()  # a streaming response has no body until read; _raise_for_status needs it
                _raise_for_status(response)
            for chunk in response.iter_bytes(_STREAM_CHUNK_BYTES):
                sink.write(chunk)

    def put(self, url: str, *, content: bytes, headers: Mapping[str, str]) -> None:
        """PUT bytes to a presigned upload URL (no auth header).

        Args:
            url: The presigned PUT URL.
            content: The request body.
            headers: Headers the presign requires (e.g. the checksum binding).
        """
        with _reaching(f"the storage of {self._base_url}"):
            response = self._client.put(url, content=content, headers=dict(headers))
        _raise_for_status(response)

    def new_async_client(self) -> httpx.AsyncClient:
        """Build an async client sharing this client's base URL and transport.

        The downloader only fetches presigned object URLs, which carry neither the token nor the
        User-Agent, so no default headers are attached.

        Returns:
            An :class:`httpx.AsyncClient` for the parallel downloader to manage in its own context.
        """
        # An injected transport (e.g. httpx.MockTransport) implements both the sync and async
        # transport protocols; only the async view is valid for an AsyncClient.
        transport = cast("httpx.AsyncBaseTransport | None", self._transport)
        return httpx.AsyncClient(
            base_url=self._base_url,
            transport=transport,
            timeout=self._timeout,
            follow_redirects=True,  # follow a presigned object-store 3xx redirect to the bytes
        )
