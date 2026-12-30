"""Read JSON and JSON Lines source rows."""

from collections.abc import Generator
import json
from typing import Any, Generic, NamedTuple

from timenet.errors import TimeNetConnectorError
from timenet_connectors.sources.readers.base import DataReader, RowT


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


class JsonArrayDataReader(DataReader[RowT]):
    """Read rows from a UTF-8 JSON array, loaded into memory."""

    def iter_rows(self) -> Generator[RowT, None, None]:
        """Yield validated elements of the array.

        Yields:
            Validated source rows.

        Raises:
            TimeNetConnectorError: If the file or an element is invalid.
        """
        try:
            with self.path.open(encoding="utf-8") as handle:
                values = json.load(handle, object_pairs_hook=_reject_duplicate_keys)
        except (OSError, UnicodeError, ValueError, RecursionError) as exc:
            raise TimeNetConnectorError(f"{self.path}: {exc}") from exc
        if not isinstance(values, list):
            raise TimeNetConnectorError(f"{self.path}: expected a JSON array")
        for index, value in enumerate(values, start=1):
            yield self._validate(value, f"entry {index}")


class PositionedRow(NamedTuple, Generic[RowT]):
    """Validated row and the byte position to seek to when loading its text later."""

    offset: int
    row: RowT


class JsonlDataReader(DataReader[RowT]):
    """Read one JSON value per line of a UTF-8 file."""

    def iter_rows(self) -> Generator[RowT, None, None]:
        """Yield validated lines.

        Yields:
            Validated source rows.
        """
        for item in self.iter_rows_with_offsets():
            yield item.row

    def iter_rows_with_offsets(self) -> Generator[PositionedRow[RowT], None, None]:
        """Read a JSONL file with positions for deferred access to large fields.

        Yields:
            Validated rows with byte offsets in the original file.

        Raises:
            TimeNetConnectorError: If the file or a line is invalid.
        """
        try:
            with self.path.open("rb") as handle:
                offset = 0
                for number, line in enumerate(handle, start=1):
                    try:
                        value = json.loads(line.decode("utf-8"), object_pairs_hook=_reject_duplicate_keys)
                    except (ValueError, RecursionError) as exc:
                        raise TimeNetConnectorError(f"{self.path}: line {number}: {exc}") from exc
                    yield PositionedRow(offset, self._validate(value, f"line {number}"))
                    offset += len(line)
        except OSError as exc:
            raise TimeNetConnectorError(f"{self.path}: {exc}") from exc
