import asyncio
import json
from pathlib import Path
import pickle
from unittest.mock import AsyncMock, call

from _demo_child import _child_of_the_demo
from _fake_registry import build_fake, build_publish_fake, range_server, read_file, registry_server
import httpx
import numpy as np
from pydantic import ValidationError
import pytest

from timenet.client import TimeNet
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import (
    TimeFFormatError,
    TimeFValidationError,
    TimeNetAccessError,
    TimeNetDatasetNotFoundError,
    TimeNetFileError,
    TimeNetRegistryError,
)
from timenet.format.checksums import file_checksum
from timenet.manifest import Manifest
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import LocalRegistry, RemoteRegistry, copy_release, open_local_version
from timenet.sources import FoundInRegistry, NotServed
from timenet.testing import assert_datasets_equal, make_dataset
from timenet.types import Access, DatasetFilter, DatasetSchema, Domain, License, Version
from timenet.types.parent_dataset_card import ParentDatasetCard
from timenet.types.reference_keys import ParentAlias
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter


@pytest.fixture
def version_dir(tmp_path) -> tuple[Path, Manifest]:
    dataset = make_dataset()
    dataset.derive_schema()
    with TimeFWriter(tmp_path, dataset) as writer:
        writer.write()
    manifest = Manifest.model_validate_json(next(tmp_path.rglob("manifest.json")).read_text())
    return next(tmp_path.rglob("manifest.json")).parent, manifest


def _remote(version_dir, tmp_path, **kw):
    directory, _ = version_dir
    transport, requests = build_fake(directory, token=kw.pop("token", None))
    registry = RemoteRegistry("http://api.local", transport=transport, **kw)
    return registry, requests


def test_list_datasets_maps_summaries(version_dir, tmp_path):
    registry, requests = _remote(version_dir, tmp_path)
    _, manifest = version_dir
    metadatas = registry.list_datasets()
    assert [m.dataset_id for m in metadatas] == [manifest.metadata.dataset_id]
    assert str(metadatas[0].dataset_version) == str(manifest.metadata.dataset_version)
    assert all(isinstance(d, Domain) for d in metadatas[0].domains)
    assert metadatas[0].license_url is None
    assert metadatas[0].access is Access.OPEN
    assert metadatas[0].access_url is None
    assert [request.url.path for request in requests] == ["/api/v1/datasets"]


def test_list_datasets_rejects_malformed_payload_with_field_path(tmp_path):
    def handler(request):
        assert request.url.path == "/api/v1/datasets"
        return httpx.Response(200, json={"datasets": [{"dataset_id": 3}]})

    registry = RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))
    with pytest.raises(ValidationError, match=r"datasets\.0\.dataset_id"):
        registry.list_datasets()


def test_list_datasets_exposes_pydantic_json_errors(tmp_path):
    registry = RemoteRegistry(
        "http://api.local",
        transport=httpx.MockTransport(lambda _request: httpx.Response(200, content=b"not json")),
    )
    with pytest.raises(ValidationError, match="Invalid JSON"):
        registry.list_datasets()


def test_list_datasets_preserves_optional_license_and_access_fields(tmp_path):
    summary = {
        "dataset_id": "demo/restricted",
        "version": "1.0.0",
        "name": "Restricted",
        "description": "A restricted dataset.",
        "license": "OTHER",
        "license_url": "https://example.org/license",
        "domains": ["general"],
        "tags": [],
        "access": "credentialed",
        "access_url": "https://example.org/access",
    }

    def handler(request):
        assert request.url.path == "/api/v1/datasets"
        return httpx.Response(200, json={"datasets": [summary]})

    registry = RemoteRegistry(
        "http://api.local",
        transport=httpx.MockTransport(handler),
    )
    metadata = registry.list_datasets()[0]
    assert metadata.license is License.OTHER
    assert metadata.license_url == "https://example.org/license"
    assert metadata.access is Access.CREDENTIALED
    assert metadata.access_url == "https://example.org/access"


@pytest.mark.parametrize(
    ("manifest_updates", "summary_updates"),
    [
        (
            {"license": "OTHER", "license_url": "https://example.org/license"},
            {"license": "OTHER"},
        ),
        (
            {"access": "credentialed", "access_url": "https://example.org/credentials"},
            {"access": "credentialed"},
        ),
        (
            {"access": "restricted", "access_url": "https://example.org/dua"},
            {"access": "restricted"},
        ),
    ],
)
def test_list_datasets_fetches_pinned_manifest_for_incomplete_summary(
    version_dir,
    tmp_path,
    manifest_updates,
    summary_updates,
):
    _, manifest = version_dir
    manifest_payload = manifest.to_dict()
    manifest_payload["metadata"].update(manifest_updates)
    expected = Manifest.model_validate(manifest_payload).metadata
    summary = {
        "dataset_id": manifest.dataset_id,
        "version": str(manifest.metadata.dataset_version),
        "name": manifest.metadata.name,
        "description": manifest.metadata.description,
        "license": manifest.metadata.license.value,
        "domains": [domain.value for domain in manifest.metadata.domains],
        "tags": list(manifest.metadata.tags),
    }
    summary.update(summary_updates)
    paths = []

    def handler(request):
        paths.append(request.url.path)
        if request.url.path == "/api/v1/datasets":
            return httpx.Response(200, json={"datasets": [summary]})
        return httpx.Response(200, json=manifest_payload)

    registry = RemoteRegistry(
        "http://api.local",
        transport=httpx.MockTransport(handler),
    )
    assert registry.list_datasets() == [expected]
    assert paths == [
        "/api/v1/datasets",
        f"/api/v1/datasets/{manifest.dataset_id}/{manifest.metadata.dataset_version}/manifest",
    ]


def test_search_filters_by_domain(version_dir, tmp_path):
    registry, _ = _remote(version_dir, tmp_path)
    _, manifest = version_dir
    domain = manifest.metadata.domains[0]
    assert registry.search(DatasetFilter(domain=(domain,)))
    assert registry.search(DatasetFilter(domain=(Domain.FINANCE,))) == [] or manifest.metadata.domains == (
        Domain.FINANCE,
    )


def test_open_file_streams_bytes(version_dir, tmp_path):
    registry, _ = _remote(version_dir, tmp_path)
    directory, manifest = version_dir
    relpath = manifest.files.all_parts()[0]
    with registry.open_file(manifest.metadata.dataset_id, str(manifest.metadata.dataset_version), relpath) as fh:
        assert fh.read() == (directory / relpath).read_bytes()


def test_token_required_when_configured(version_dir, tmp_path):
    registry, _ = _remote(version_dir, tmp_path, token="tok_rw")
    # constructed without passing the token -> anonymous -> 401 mapped to TimeNetRegistryError
    with pytest.raises(TimeNetRegistryError):
        registry.list_datasets()


def test_full_download_writes_identical_bytes(version_dir, tmp_path):
    registry, _ = _remote(version_dir, tmp_path)
    directory, manifest = version_dir
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)
    dest = tmp_path / "out" / release.dataset_id / str(release.version)
    registry.download_release(release, dest)
    for part in manifest.files.all_parts():
        assert (dest / part).read_bytes() == (directory / part).read_bytes()
    assert (dest / "manifest.json").exists()


def test_a_download_into_the_local_registry_reads_the_remote_manifest_for_the_plan_and_for_the_copy(
    version_dir, tmp_path
):
    registry, requests = _remote(version_dir, tmp_path)
    directory, manifest = version_dir
    store = LocalRegistry(tmp_path / "store")

    path = TimeNet(sources=[store, registry]).download(manifest.metadata.dataset_id)

    assert (path / "manifest.json").read_bytes() == (directory / "manifest.json").read_bytes()
    # The plan reads the manifest once, and the copy reads it again before it writes.
    assert sum(request.url.path.endswith("/manifest") for request in requests) == 2


def test_full_download_waits_out_a_rate_limited_presign(version_dir, tmp_path, monkeypatch, caplog):
    directory, manifest = version_dir
    transport, _ = build_fake(directory)
    limited = set()

    def handler(request):
        if "/download/" in request.url.path and request.url.path not in limited:
            limited.add(request.url.path)
            return httpx.Response(429, headers={"Retry-After": "1"}, json={"detail": "rate limit exceeded"})
        return transport.handle_request(request)

    sleep = AsyncMock()
    monkeypatch.setattr("timenet.registry.remote._http.asyncio.sleep", sleep)
    monkeypatch.setattr(asyncio.BaseEventLoop, "time", lambda _loop: 0.0)
    registry = RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)
    dest = tmp_path / "out" / release.dataset_id / str(release.version)

    registry.download_release(release, dest)

    assert limited
    assert sleep.await_args_list == [call(1.0)] * len(limited)
    assert sum("rate-limited (429)" in message for message in caplog.messages) == len(limited)
    for part in manifest.files.all_parts():
        assert (dest / part).read_bytes() == (directory / part).read_bytes()


def test_only_one_request_of_a_download_waits_while_the_registry_limits_requests(version_dir, tmp_path, monkeypatch):
    directory, manifest = version_dir
    transport, _ = build_fake(directory)
    allowed, waiting, most_waiting = 1, 0, 0

    def handler(request):
        nonlocal allowed
        if "/download/" in request.url.path:
            if allowed == 0:
                return httpx.Response(429, headers={"Retry-After": "1"}, json={"detail": "rate limit exceeded"})
            allowed -= 1
        return transport.handle_request(request)

    async def sleep(_seconds):
        nonlocal allowed, waiting, most_waiting
        waiting += 1
        most_waiting = max(most_waiting, waiting)
        for _ in range(100):  # let the other files of the download run
            await yield_to_other_tasks(0)
        waiting -= 1
        allowed = 1

    yield_to_other_tasks = asyncio.sleep
    monkeypatch.setattr("timenet.registry.remote._http.asyncio.sleep", sleep)
    registry = RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)
    dest = tmp_path / "out" / release.dataset_id / str(release.version)

    registry.download_release(release, dest)

    assert len(list(manifest.files.all_parts())) > 2
    assert most_waiting == 1
    for part in manifest.files.all_parts():
        assert (dest / part).read_bytes() == (directory / part).read_bytes()


def test_requests_that_are_refused_together_all_retry_once_the_same_delay_is_over(version_dir, tmp_path, monkeypatch):
    directory, manifest = version_dir
    transport, _ = build_fake(directory)
    yield_to_other_tasks = asyncio.sleep
    now = 0.0
    sent_at = []

    class SlowTransport(httpx.MockTransport):
        async def handle_async_request(self, request):
            for _ in range(100):  # let the other files send their requests before this one is answered
                await yield_to_other_tasks(0)
            return await super().handle_async_request(request)

    def handler(request):
        if "/download/" in request.url.path:
            sent_at.append(now)
            if now < 1:
                return httpx.Response(429, headers={"Retry-After": "1"}, json={"detail": "rate limit exceeded"})
        return transport.handle_request(request)

    async def sleep(seconds):
        nonlocal now
        for _ in range(200):  # let the registry answer the requests that were already sent
            await yield_to_other_tasks(0)
        now += seconds

    monkeypatch.setattr("timenet.registry.remote._http.asyncio.sleep", sleep)
    monkeypatch.setattr(asyncio.BaseEventLoop, "time", lambda _loop: now)
    registry = RemoteRegistry("http://api.local", transport=SlowTransport(handler))
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)

    registry.download_release(release, tmp_path / "out" / release.dataset_id / str(release.version))

    files = len(list(manifest.files.all_files()))
    assert files > 2
    assert sent_at == [0.0] * files + [1.0] * files


def test_full_download_fails_once_the_rate_limit_outlasts_the_retry_budget(version_dir, tmp_path, monkeypatch):
    directory, manifest = version_dir
    transport, _ = build_fake(directory)

    def handler(request):
        if "/download/" in request.url.path:
            return httpx.Response(429, json={"detail": "rate limit exceeded"})
        return transport.handle_request(request)

    monkeypatch.setattr("timenet.registry.remote._http.asyncio.sleep", AsyncMock())
    registry = RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)
    dest = tmp_path / "out" / release.dataset_id / str(release.version)

    with pytest.raises(TimeNetRegistryError, match="429"):
        registry.download_release(release, dest)
    assert not dest.exists()


def test_a_corrupted_remote_download_names_the_file_and_its_checksums(version_dir, tmp_path):
    registry, _ = _remote(version_dir, tmp_path)
    directory, manifest = version_dir
    part = manifest.files.control[0]
    original = (directory / part.path).read_bytes()
    # The same size, so only the checksum shows the change.
    (directory / part.path).write_bytes(bytes([original[0] ^ 1]) + original[1:])
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)
    dest = tmp_path / "out" / release.dataset_id / str(release.version)

    with pytest.raises(TimeNetFileError) as caught:
        registry.download_release(release, dest)

    error = caught.value
    # A caller that handles format errors still catches it.
    assert isinstance(error, TimeFFormatError)
    assert (error.release, error.path, error.expected) == (release, part.path, part.checksum)
    assert error.actual == file_checksum(directory / part.path)
    assert not dest.exists()


def test_a_remote_download_whose_size_differs_from_its_record_names_both_sizes(version_dir, tmp_path):
    registry, _ = _remote(version_dir, tmp_path)
    directory, manifest = version_dir
    payload = json.loads((directory / "manifest.json").read_text())
    record = payload["files"]["control"][0]
    # The manifest records one byte more. The checksum still matches, so only the size check sees it.
    record["size"] += 1
    (directory / "manifest.json").write_text(json.dumps(payload))
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)
    dest = tmp_path / "out" / release.dataset_id / str(release.version)

    with pytest.raises(TimeNetFileError) as caught:
        registry.download_release(release, dest)

    error = caught.value
    size = record["size"]
    assert (error.release, error.owner, error.path) == (release, f"download of {release}", record["path"])
    assert (error.expected, error.actual) == (f"{size:,} bytes", f"{size - 1:,} bytes")
    assert str(error) == (
        f"download of {release}: file '{record['path']}' has {size - 1:,} bytes, expected {size:,} bytes."
    )
    assert not dest.exists()


@pytest.mark.parametrize("entry_point", ["open", "load"])
def test_load_full_round_trips(version_dir, tmp_path, entry_point):
    directory, manifest = version_dir
    with registry_server(directory) as server:
        registry = RemoteRegistry(server.url)
        client = TimeNet(sources=[registry])
        if entry_point == "open":
            with client.open(manifest.metadata.dataset_id) as reader:
                assert_datasets_equal(make_dataset(), reader.read())
        else:
            loaded = client.load(manifest.metadata.dataset_id)
    if entry_point == "load":
        # Every value was loaded, so the dataset reads after the registry is gone.
        assert_datasets_equal(make_dataset(), loaded)


@pytest.mark.parametrize("expire_urls", [False, True])
def test_load_full_round_trips_after_pickling_and_url_expiry(version_dir, tmp_path, expire_urls):
    directory, manifest = version_dir
    used_urls: set[str] = set()

    def single_use_download(request):
        url = str(request.url)
        if url in used_urls:
            return httpx.Response(403, text="expired signed URL")
        used_urls.add(url)
        return read_file(directory, request)

    with registry_server(directory, serve_file=single_use_download if expire_urls else None) as server:
        registry = RemoteRegistry(server.url)
        client = TimeNet(sources=[registry])
        with client.open(manifest.metadata.dataset_id) as reader:
            # A worker must reopen its own clients, including after the main process has read values.
            reader.get(Signal, make_dataset().records[0].signals[0].id).to_arrow()
            with pickle.loads(pickle.dumps(reader)) as restored:
                loaded = restored.read(load=LoadPlan.ALL_EAGER)
    assert_datasets_equal(make_dataset(), loaded)


@pytest.mark.parametrize("support_ranges", [True, False])
def test_small_signal_read_fetches_ranges_and_keeps_registry_token_private(tmp_path, support_ranges):
    values = np.random.default_rng(7).normal(size=2**21).astype("float32")
    template = make_dataset()
    signal = Signal.from_values(
        values,
        spec=template.records[0].signals[0].spec,
        name="large",
        time_axis=RegularAxis.from_rate_hz(100),
    )
    dataset = TimeFDataset(metadata=template.metadata)
    dataset.add_record(record=Record(sources=(Source(name="Monitor", signals=(signal,)),)))
    with TimeFWriter(
        tmp_path / "origin", dataset, chunk_max_bytes=2**18, row_group_target_bytes=2**18, compression="none"
    ) as writer:
        writer.write()
    directory = tmp_path / "origin" / dataset.metadata.dataset_id / "1.0.0"

    def serve_file(request):
        if support_ranges:
            return read_file(directory, request)
        return httpx.Response(200, content=(directory / request.url.path.lstrip("/")).read_bytes())

    with registry_server(directory, serve_file=serve_file) as server:
        remote = RemoteRegistry(server.url, token="private-token")
        with TimeNet(sources=[remote]).open(dataset.metadata.dataset_id, "1.0.0") as reader:
            assert all(response.request.url.path.startswith("/api/v1/") for response in server.responses)
            if not support_ranges:
                # The get reads the catalog, which already needs range requests.
                with pytest.raises(TimeNetRegistryError, match="range requests"):
                    reader.get(Signal, signal.id).read_steps(100, 120)
                return
            selected = reader.get(Signal, signal.id)
            np.testing.assert_array_equal(selected.read_steps(100, 120).to_numpy(), values[100:120])
            downloads = [
                response for response in server.responses if not response.request.url.path.startswith("/api/v1/")
            ]
            payloads = [response for response in downloads if response.request.url.path.endswith(".parquet")]
            assert payloads
            assert sum(len(response.content) for response in payloads) < values.nbytes // 4
            assert all("Range" in response.request.headers for response in payloads)
            assert all("Authorization" not in response.request.headers for response in downloads)
            transferred = len(server.responses)
            np.testing.assert_array_equal(selected.read_steps(100, 120).to_numpy(), values[100:120])
            assert len(server.responses) == transferred


def test_put_dataset_publishes_uploads_and_finalizes(tmp_path):
    transport, state = build_publish_fake(token="tok_rw")
    registry = RemoteRegistry("http://api.local", token="tok_rw", transport=transport)
    dataset = make_dataset()
    assert registry.put_dataset(dataset) == DatasetRef.parse(f"{dataset.metadata.dataset_id}@1.0.0")
    assert state["finalized"] is True
    # every declared file was uploaded
    assert set(state["store"]) == set(state["published"])


def test_put_dataset_refuses_force_and_uploads_nothing(tmp_path):
    transport, state = build_publish_fake(token="tok_rw")
    registry = RemoteRegistry("http://api.local", token="tok_rw", transport=transport)
    with pytest.raises(TimeFValidationError, match="never writes a published version again"):
        registry.put_dataset(make_dataset(), force=True)
    assert state["manifest"] is None
    assert not state["store"]


def test_put_dataset_refuses_a_payload_source_the_service_does_not_hold_before_publishing(tmp_path):
    local = LocalRegistry(tmp_path / "local")
    local.put_dataset(make_dataset())
    transport, state = build_publish_fake(token="tok_rw")
    registry = RemoteRegistry("http://api.local", token="tok_rw", transport=transport)
    with TimeFReader(open_local_version(local.root / "timenet/hello-world/1.0.0")) as reader:
        parent = reader.read()
        child = TimeFDataset.from_parts(
            metadata=parent.metadata.model_copy(update={"dataset_id": "test/child"}),
            records=parent.records,
            tasks=(),
            schema=DatasetSchema(),
            last_ids=parent.last_ids,
        )
        with pytest.raises(
            TimeNetDatasetNotFoundError, match=r"of test/child@1\.0\.0 is not in registry http://api\.local"
        ):
            registry.put_dataset(child)
    assert state["manifest"] is None
    assert not state["store"]


def test_put_dataset_rejects_a_publish_list_that_drops_a_manifest_file(tmp_path):
    import httpx  # ruff: ignore[import-outside-top-level]

    def handler(request):
        # The service omits every declared file from its upload list. put_dataset() must reject that before
        # uploading, rather than publish an incomplete version.
        if request.method == "GET":
            # The service does not hold the version yet.
            return httpx.Response(404)
        if request.url.path.endswith("/publish"):
            return httpx.Response(200, json={"files": []})
        return httpx.Response(200, json={})

    registry = RemoteRegistry("http://api.local", token="tok_rw", transport=httpx.MockTransport(handler))
    with pytest.raises(TimeNetRegistryError, match="disagrees with the manifest"):
        registry.put_dataset(make_dataset())


def test_put_dataset_rejects_unsafe_publish_paths(tmp_path):
    def handler(request):
        if request.method == "GET":
            # The service does not hold the version yet.
            return httpx.Response(404)
        if request.url.path.endswith("/publish"):
            return httpx.Response(200, json={"files": ["../escape"]})
        return httpx.Response(200, json={})

    registry = RemoteRegistry("http://api.local", token="tok_rw", transport=httpx.MockTransport(handler))
    with pytest.raises(ValidationError, match="stay within the dataset root"):
        registry.put_dataset(make_dataset())


def test_put_dataset_rejects_malformed_upload_grant(tmp_path):
    def handler(request):
        if request.method == "GET":
            # The service does not hold the version yet.
            return httpx.Response(404)
        if request.url.path.endswith("/publish"):
            manifest = json.loads(request.content)
            files = [part["path"] for group in manifest["files"].values() for part in group]
            return httpx.Response(200, json={"files": files})
        if request.url.path.endswith("/publish/upload-url"):
            return httpx.Response(200, json={"url": "not-a-url", "headers": []})
        return httpx.Response(200, json={})

    registry = RemoteRegistry("http://api.local", token="tok_rw", transport=httpx.MockTransport(handler))
    with pytest.raises(ValidationError, match="headers"):
        registry.put_dataset(make_dataset())


def test_latest_detail_rejects_non_string_version(tmp_path):
    def handler(request):
        assert request.url.path == "/api/v1/datasets/demo/example"
        return httpx.Response(200, json={"version": 3})

    registry = RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))
    with pytest.raises(ValidationError, match="version"):
        registry.get_manifest("demo/example")


def test_put_dataset_without_write_token_is_rejected(tmp_path):
    transport, _ = build_publish_fake(token="tok_rw")
    registry = RemoteRegistry("http://api.local", transport=transport)  # anonymous
    with pytest.raises(TimeNetRegistryError):
        registry.put_dataset(make_dataset())


def _remote_over(root: Path, blob_url: str, requests: list[str]) -> RemoteRegistry:
    """Serve the releases under ``root`` through the registry API, with the files at ``blob_url``.

    Each request path goes into ``requests``.
    """

    def handler(request):
        path = request.url.path
        requests.append(path)
        if request.url.host == "127.0.0.1":
            return httpx.Response(200, content=(root / path.lstrip("/")).read_bytes())
        relative = path.removeprefix("/api/v1/datasets/")
        if relative.endswith("/manifest"):
            return httpx.Response(
                200, content=(root / relative.removesuffix("manifest") / "manifest.json").read_bytes()
            )
        if "/download/" in relative:
            return httpx.Response(307, headers={"location": blob_url + "/" + relative.replace("/download/", "/")})
        return httpx.Response(404)

    return RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))


@pytest.mark.parametrize("backend", ["parquet", "zarr"])
def test_child_streams_physical_sources_and_downloads_for_offline_reads(tmp_path, backend):
    origin = tmp_path / "origin"
    local = LocalRegistry(origin)
    parent = make_dataset()
    build_only = parent.metadata.model_copy(update={"dataset_id": "test/build-only"})
    parent._import_state.parent_cards[ParentAlias("build-only")] = ParentDatasetCard(metadata=build_only)
    local.put_dataset(parent, values_backend=backend)
    parent_id = parent.metadata.dataset_id
    with TimeFReader(open_local_version(local.root / parent_id / "1.0.0")) as reader:
        reference = DatasetRef(dataset_id=parent_id, version=parent.metadata.dataset_version)
        child = TimeFDataset(
            metadata=parent.metadata.model_copy(
                update={"dataset_id": "test/child", "parents": {ParentAlias("parent"): reference}}
            )
        )
        imported = child.import_from(reader, alias=ParentAlias("parent"), records=[parent.records[0].id])
        expected = parent.records[0].signals[0].to_arrow()
        signal_id = imported.records[parent.records[0].id].signals[0].id
        local.put_dataset(child)
    requests: list[str] = []
    cache = tmp_path / "cache"
    with range_server(origin) as blob_url:
        remote = _remote_over(origin, blob_url, requests)
        with TimeNet(sources=[remote]).open("test/child", "1.0.0") as reader:
            assert all("/download/" not in path for path in requests)
            assert reader.get(Signal, signal_id).to_arrow().equals(expected)
            assert any(parent_id + "/1.0.0/download/" in path for path in requests)
            assert not any(parent_id + "/1.0.0/download/control.duckdb" in path for path in requests)
        copy_release(DatasetRef.parse("test/child@1.0.0"), remote, LocalRegistry(cache))
    assert not any("test/build-only" in path for path in requests)
    requests.clear()
    # The local registry holds the child and its payload source, so the read asks the remote registry nothing.
    with TimeNet(sources=[LocalRegistry(cache), remote]).open("test/child", "1.0.0") as reader:
        assert reader.get(Signal, signal_id).to_arrow().equals(expected)
    assert requests == []
    assert (cache / parent_id / "1.0.0/control.duckdb").exists()
    with TimeFReader(open_local_version(cache / "test/child/1.0.0")) as reader:
        reader.verify()
        assert reader.get(Signal, signal_id).to_arrow().equals(expected)
    # The parent is already complete: preparing it again requires no network requests.
    prepared_requests = list(requests)
    parent = DatasetRef.parse(f"{parent_id}@1.0.0")
    manifest = LocalRegistry(cache).get_manifest(parent_id, "1.0.0")
    remote.download_release(parent, cache / parent_id / "1.0.0", manifest=manifest)
    assert (cache / parent_id / "1.0.0/control.duckdb").is_file()
    assert requests == prepared_requests


def test_a_remote_read_takes_a_payload_source_that_the_local_registry_holds_from_it(tmp_path):
    origin, demo = _child_of_the_demo(tmp_path / "origin")
    store = LocalRegistry(tmp_path / "store")
    store.put_dataset(make_dataset())
    requests: list[str] = []
    with range_server(origin.root) as blob_url:
        remote = _remote_over(origin.root, blob_url, requests)
        with TimeNet(sources=[store, remote]).open("test/child", "1.0.0") as reader:
            signal = reader.read().records[0].signals[0]
            assert signal.to_arrow().equals(make_dataset().records[0].signals[0].to_arrow())
    # The child comes from the remote registry, and the files of its payload source from the local registry.
    assert any("test/child/1.0.0/download/" in path for path in requests)
    assert not [path for path in requests if demo.dataset_id in path]


def _gated_release(origin: Path, page: str) -> tuple[str, DatasetRef]:
    """Write a release that is not open into ``origin``; return its ID and the release whose card is credentialed."""
    dataset = make_dataset()
    gated = {"access": Access.CREDENTIALED, "access_url": "https://example.org/dua"}
    release = DatasetRef(dataset_id=dataset.metadata.dataset_id, version=dataset.metadata.dataset_version)
    if page == "own":
        dataset._metadata = dataset.metadata.model_copy(update=gated)
    else:
        # The card of the release stays open. Its lineage holds an ancestor, which is credentialed.
        ancestor = make_dataset().metadata.model_copy(update={"dataset_id": "test/ancestor", **gated})
        dataset._import_state.lineage["test/ancestor@1.0.0"] = ParentDatasetCard(metadata=ancestor)
        release = DatasetRef.parse("test/ancestor@1.0.0")
    dataset.derive_schema()
    with TimeFWriter(origin, dataset) as writer:
        writer.write()
    return dataset.metadata.dataset_id, release


@pytest.mark.parametrize("entry_point", ["open", "download"])
def test_a_read_or_a_download_raises_the_access_error_if_the_service_refuses_the_release(tmp_path, entry_point):
    dataset_id, release = _gated_release(tmp_path / "origin", "own")
    transport, requests = build_fake(next((tmp_path / "origin").rglob("manifest.json")).parent, gate=True)
    remote = RemoteRegistry("http://api.local", transport=transport)
    client = TimeNet(sources=[LocalRegistry(tmp_path / "local"), remote])

    with pytest.raises(TimeNetAccessError) as caught:
        getattr(client, entry_point)(dataset_id)

    assert caught.value.dataset == release
    assert caught.value.access is None
    assert "dataset is gated; a token grant is required. Set TIMENET_TOKEN" in str(caught.value)
    assert not any("/download/" in request.url.path or request.url.host == "blob.local" for request in requests)
    assert not (tmp_path / "local").exists()


def test_a_remote_registry_answers_not_served_for_a_release_that_the_service_refuses(tmp_path):
    dataset_id, release = _gated_release(tmp_path / "origin", "own")
    transport, requests = build_fake(next((tmp_path / "origin").rglob("manifest.json")).parent, gate=True)
    remote = RemoteRegistry("http://api.local", transport=transport)

    answer = remote.resolve(dataset_id, None)

    assert isinstance(answer, NotServed)
    assert (answer.version, answer.access, answer.requirements) == (release.version, None, ())
    assert answer.reason is not None
    assert "dataset is gated; a token grant is required. Set TIMENET_TOKEN" in answer.reason
    assert not any("/download/" in request.url.path or request.url.host == "blob.local" for request in requests)
    # A local registry serves every release that it holds.
    local = LocalRegistry(tmp_path / "origin")
    assert local.resolve(dataset_id, None) == FoundInRegistry(Version(1, 0, 0), local)


@pytest.mark.parametrize("page", ["own", "ancestor"])
def test_a_remote_registry_serves_a_release_that_is_not_open_if_the_service_serves_it(tmp_path, page):
    dataset_id, _ = _gated_release(tmp_path / "origin", page)
    transport, _ = build_fake(next((tmp_path / "origin").rglob("manifest.json")).parent)
    remote = RemoteRegistry("http://api.local", transport=transport)
    local = LocalRegistry(tmp_path / "local")

    assert remote.resolve(dataset_id, None) == FoundInRegistry(Version(1, 0, 0), remote)
    TimeNet(sources=[local, remote]).download(dataset_id)

    assert local.damage(DatasetRef.parse(f"{dataset_id}@1.0.0")) is None


def test_a_gated_release_with_an_open_card_is_not_served(version_dir, tmp_path):
    directory, manifest = version_dir
    served, _ = build_fake(directory)

    def handler(request):
        if request.url.path.endswith("/manifest"):
            return httpx.Response(403, json={"detail": "dataset is gated; a token grant is required"})
        return served.handle_request(request)

    remote = RemoteRegistry("http://api.local", transport=httpx.MockTransport(handler))

    answer = remote.resolve(manifest.dataset_id, None)

    assert isinstance(answer, NotServed)
    assert answer.reason is not None
    assert "dataset is gated; a token grant is required. Set TIMENET_TOKEN" in answer.reason


def test_put_release_raises_the_refusal_of_the_service(version_dir, tmp_path):
    directory, _ = version_dir
    detail = (
        "dataset access is credentialed; this registry does not accept non-open datasets "
        "(set ALLOW_CREDENTIALED_DATASETS=true to allow)"
    )
    requests: list[httpx.Request] = []

    def handler(request):
        requests.append(request)
        return httpx.Response(403, json={"detail": detail})

    remote = RemoteRegistry("http://api.local", token="tok_rw", transport=httpx.MockTransport(handler))

    with pytest.raises(TimeNetRegistryError) as caught:
        remote.put_release(directory)

    assert str(caught.value).endswith(f"/publish failed (403): {detail}")
    # The publish request is the first write, so the refusal comes before any upload.
    assert [request.method for request in requests if request.method != "GET"] == ["POST"]


def test_resolve_keeps_the_manifest_that_it_fetched(version_dir, tmp_path):
    registry, requests = _remote(version_dir, tmp_path)
    _, manifest = version_dir
    dataset_id = manifest.metadata.dataset_id

    answer = registry.resolve(dataset_id, None)

    assert isinstance(answer, FoundInRegistry)
    assert answer.manifest == manifest
    assert sum(request.url.path.endswith("/manifest") for request in requests) == 1


def _offline(request):
    raise httpx.ConnectError("the network is down", request=request)


def test_an_unreachable_registry_raises_a_registry_error_that_names_it(tmp_path):
    remote = RemoteRegistry("http://api.local", transport=httpx.MockTransport(_offline))

    with pytest.raises(TimeNetRegistryError, match=r"^cannot reach http://api\.local: the network is down$"):
        remote.resolve("timenet/hello-world", None)


def test_a_network_drop_during_the_parallel_download_raises_a_registry_error(version_dir, tmp_path):
    _, manifest = version_dir
    remote = RemoteRegistry("http://api.local", transport=httpx.MockTransport(_offline))
    release = DatasetRef(dataset_id=manifest.metadata.dataset_id, version=manifest.metadata.dataset_version)

    with pytest.raises(TimeNetRegistryError, match=r"^cannot reach http://api\.local: the network is down$"):
        remote.download_release(release, tmp_path / "copy", manifest=manifest)
