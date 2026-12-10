"""The syrupy extension that stores the Markdown of a prompt snapshot.

syrupy is the optional extra ``timenet[snapshots]``, so only
:func:`~timenet.testing.assert_prompt_snapshot` imports this module.
"""

from syrupy.extensions.single_file import SingleFileSnapshotExtension, WriteMode


class MarkdownSnapshotExtension(SingleFileSnapshotExtension):
    """Store a snapshot as a Markdown file, compared as text, so that a failure shows a diff."""

    _write_mode = WriteMode.TEXT
    file_extension = "md"
