"""The script that made splits.json.xz, the train, validation and test split of stead-tasks.

We ran this script once, offline, and committed its output. The connector reads splits.json.xz and
does not run this script, so you do not need to run it. It is here only to show how the split was
made. A new run can give another split, because the result depends on the version of scikit-learn
and on every recording: one recording less moves about 30 % of the others to another split.

The script makes an 80/10/10 split with StratifiedSplitter. It keeps all recordings of one clock hour
together and gives each split the same share of noise. The file names the hours, not the recordings.

To run it from the root of the repository, give the folder with metadata.csv and waveforms.hdf5, the
two files that the parent connector downloads::

    uv run --with "h5py>=3.10" python -m timenet_connectors.datasets.timenet.stead_tasks.generate_splits <folder>
"""

import hashlib
import json
import lzma
from pathlib import Path
import sys

from timenet.types import Split
from timenet_connectors.datasets.smousavi05.stead.connector import SteadConnector, SteadSource
from timenet_connectors.datasets.timenet.stead_tasks.connector import (
    SPLITS_PATH,
    STEAD_METADATA_SHA256,
    Recording,
    format_hour,
    is_noise_by_instrument,
    read_recording,
)
from timenet_connectors.splitting import StratifiedSplitter


SEED = 42


def main() -> None:
    """Split the recordings of the folder that the first argument names, and write splits.json.xz.

    Raises:
        SystemExit: If metadata.csv is not the pinned table.
    """
    folder = Path(sys.argv[1])
    source = SteadSource(metadata_path=folder / "metadata.csv", waveforms_path=folder / "waveforms.hdf5")
    with source.metadata_path.open("rb") as file:
        source_sha256 = hashlib.file_digest(file, "sha256").hexdigest()
    if source_sha256 != STEAD_METADATA_SHA256:
        raise SystemExit(f"{source.metadata_path} has the SHA-256 {source_sha256}, not {STEAD_METADATA_SHA256}")

    parent = SteadConnector().convert(source)
    recordings = [read_recording(record) for record in parent.records if not is_noise_by_instrument(record)]
    splits = StratifiedSplitter[Recording](
        train_folds=8,
        validation_folds=1,
        test_folds=1,
        stratify_by=type,
        group_by=format_hour,
        seed=SEED,
    ).split(recordings)
    print(splits.counts)
    content = {
        "source_sha256": source_sha256,
        "train_keys": sorted({format_hour(recording) for recording in splits[Split.TRAIN]}),
        "validation_keys": sorted({format_hour(recording) for recording in splits[Split.VALIDATION]}),
        "test_keys": sorted({format_hour(recording) for recording in splits[Split.TEST]}),
    }
    SPLITS_PATH.write_bytes(lzma.compress((json.dumps(content, indent=2) + "\n").encode()))


if __name__ == "__main__":
    main()
