"""Async, scheme-dispatching artifact downloads for connectors.

The high-level entry points are :func:`download_files` (a list of :class:`Artifact`, any mix of ``s3://``
and ``http(s)://``) and :func:`ensure_archive` (download a zip and extract it once). Downloads report
progress through the ambient :func:`progress_sink`. The per-transport backends live in :mod:`.http` and
:mod:`.s3`. :func:`google_drive_download_url` and :meth:`Artifact.from_google_drive` address a Google Drive
file by its ID.
"""

from timenet_connectors.download.fetch import Artifact, download_files, ensure_archive, find_dir_containing
from timenet_connectors.download.http import google_drive_download_url
from timenet_connectors.download.progress import DownloadCallback, DownloadProgress, progress_sink


__all__ = [
    "Artifact",
    "DownloadCallback",
    "DownloadProgress",
    "download_files",
    "ensure_archive",
    "find_dir_containing",
    "google_drive_download_url",
    "progress_sink",
]
