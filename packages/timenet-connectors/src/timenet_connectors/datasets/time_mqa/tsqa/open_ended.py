"""Printed samples and known source errors in the open-ended TSQA file."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re

from pydantic import TypeAdapter, ValidationError

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.time_mqa.tsqa.free_answer import FreeAnswerRow
from timenet_connectors.datasets.time_mqa.tsqa.release import PrintedSeries, ReleaseRow


_BLOCKLIST = Path(__file__).with_name("malformed.json")


@dataclass(frozen=True)
class MalformedQuestion:
    """A malformed token and the fingerprint of the original question."""

    token: str
    question_sha256: str

    def matches(self, question: str) -> bool:
        """Only the exact question from the pinned release is excluded."""
        return self.token in question and sha256(question.encode()).hexdigest() == self.question_sha256

    @staticmethod
    def load_blocklist() -> dict[int, MalformedQuestion]:
        """The known errors are indexed by data row number.

        Returns:
            The entries for the open-ended file.

        Raises:
            TimeNetConnectorError: If the blocklist cannot be read.
        """
        try:
            return TypeAdapter(dict[int, MalformedQuestion]).validate_json(_BLOCKLIST.read_bytes())
        except (OSError, ValidationError) as exc:
            raise TimeNetConnectorError(f"Cannot read {_BLOCKLIST}: {exc}") from exc


_LIST = re.compile(r"\[(?P<label>Data Set [AB]: )?(?P<samples>[^\[\]]*)\]")
_GAPS = frozenset({"?", "???", "_", "__", "____", "X", "null", "NaN", "NA", ""})


def parse_open_ended(row: ReleaseRow) -> FreeAnswerRow:
    """Bracketed samples are separated from labels, options and prose.

    Returns:
        The released answer and the series in question order.

    Raises:
        TimeNetConnectorError: If a numeric list contains a malformed sample.
    """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
    series = []
    for match in _LIST.finditer(row.question):
        samples = match["samples"].strip()
        # A range, an option label or an abbreviated sequence has no complete sample list.
        if not re.search(r"\d", samples) or re.match(r"[A-Da-d]\)", samples):
            continue
        if "," not in samples and re.fullmatch(r"-?[\d.]+(?:-| to )-?[\d.]+", samples):
            continue
        items = [item.strip() for item in samples.removesuffix(",").split(",")]
        # The last value can be preceded by "and" or followed by the question mark.
        if len(items) > 1:
            items[-1] = items[-1].removeprefix("and ")
            if items[-1] not in _GAPS:
                items[-1] = items[-1].removesuffix("?")
        values = []
        for item in items:
            if item == "...":
                continue
            if item in _GAPS:
                values.append(None)
            else:
                number = re.sub(r"^[-\u2013] *", "-", item)
                try:
                    values.append(PrintedSeries.parse_sample(number))
                except TimeNetConnectorError as exc:
                    raise row.malformed(str(exc)) from exc
        # An ellipsis can stand for any number of steps. The original text is kept.
        if "..." in items:
            continue
        # The label in a comparison is kept in the prompt.
        start, end = match.span("samples") if match["label"] else match.span()
        series.append(PrintedSeries(start, end, tuple(values)))
    return FreeAnswerRow(row, tuple(series))
