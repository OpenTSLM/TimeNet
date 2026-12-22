"""Reader for the pickled test cases in the HEARTS release."""

import functools
from pathlib import Path
import pickle  # ruff: ignore[suspicious-pickle-import] - every load goes through _RestrictedUnpickler, never bare pickle.load
from typing import Any

from pydantic import TypeAdapter

from timenet.errors import TimeNetConnectorError


_ALLOWED_GLOBALS: frozenset[tuple[str, str]] = frozenset(
    {
        ("builtins", "slice"),
        ("numpy", "dtype"),
        ("numpy", "ndarray"),
        ("numpy._core.multiarray", "_reconstruct"),
        ("numpy._core.multiarray", "scalar"),
        ("pandas._libs.arrays", "__pyx_unpickle_NDArrayBacked"),
        ("pandas._libs.internals", "_unpickle_block"),
        ("pandas._libs.tslibs.timestamps", "_unpickle_timestamp"),
        ("pandas.core.arrays.datetimes", "DatetimeArray"),
        ("pandas.core.arrays.timedeltas", "TimedeltaArray"),
        ("pandas.core.frame", "DataFrame"),
        ("pandas.core.indexes.base", "Index"),
        ("pandas.core.indexes.base", "_new_Index"),
        ("pandas.core.indexes.range", "RangeIndex"),
        ("pandas.core.internals.managers", "BlockManager"),
    }
)
"""Python objects that may be loaded from the released pickle files."""

_PAYLOAD_ADAPTER = TypeAdapter(dict[str, Any])


class _RestrictedUnpickler(pickle.Unpickler):  # ruff: ignore[suspicious-pickle-usage] - this class is the guard S301 asks for
    """Pickle references are resolved using an allowlist."""

    def find_class(self, module: str, name: str) -> Any:
        """The named Python object is resolved if it is in the allowlist.

        Returns:
            The object named by the module and name.

        Raises:
            TimeNetConnectorError: If the module and name are outside the allowlist.
        """
        if (module, name) not in _ALLOWED_GLOBALS:
            raise TimeNetConnectorError(
                f"HEARTS pickle names {module}.{name}, which this reader does not load. "
                "Inspect the file with pickletools.genops before allowing it."
            )
        return super().find_class(module, name)


@functools.lru_cache(maxsize=2)
def load_payload(path: str) -> dict[str, Any]:
    """Test cases are read from disk. The two most recent reads are cached.

    Returns:
        The dictionary stored in the case file.

    Raises:
        ImportError: If a package required to read the case is missing.
    """
    try:
        with Path(path).open("rb") as handle:
            return _PAYLOAD_ADAPTER.validate_python(_RestrictedUnpickler(handle).load())
    except ModuleNotFoundError as exc:
        raise ImportError(
            f"reading HEARTS needs {exc.name}, declared in this connector's requirements.txt. The released "
            "files are pandas 2.x pickles, so pandas 3 cannot rebuild them"
        ) from exc
