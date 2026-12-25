"""Recommend connector tests from changes between two committed Git trees."""

import argparse
import ast
from collections import defaultdict, deque
from dataclasses import dataclass, field
import io
import os
import re
import subprocess  # ruff: ignore[suspicious-subprocess-import] - use Git with argv and no shell

import yaml


_CONNECTORS = "packages/timenet-connectors"
_SOURCE = f"{_CONNECTORS}/src"
_DATASETS = "timenet_connectors/datasets"
_DATASET_ROOT = f"{_SOURCE}/{_DATASETS}/"
_IMPORT_ROOT = ("timenet_connectors", "datasets")
_CONNECTOR_DEPTH = len(_IMPORT_ROOT) + 2
# The TimeNet DatasetId pattern, also safe in terminal and Markdown output.
_ID = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*/[A-Za-z0-9_-][A-Za-z0-9._-]*")
_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
_MAX_BLOB_SIZE = 2 * 1024 * 1024
_DOC_NAMES = {"AGENTS.md", "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "LICENSE"}


class _AnalysisError(Exception):
    """An analysis failure with a fixed, safe explanation."""


class _CardLoader(yaml.SafeLoader):
    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> dict[object, object]:
        """Reject duplicate keys in connector cards."""
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            raise _AnalysisError("A dataset card has duplicate keys.")
        return mapping


@dataclass(frozen=True)
class _Blob:
    oid: bytes
    mode: bytes
    size: int

    @property
    def regular(self) -> bool:
        return self.mode in {b"100644", b"100755"}


@dataclass
class _Snapshot:
    tree: dict[str, _Blob]
    ids: dict[str, str]
    parents: dict[str, set[str]]


@dataclass
class _Report:
    total: int | None = None
    direct: set[str] = field(default_factory=set)
    removed: set[str] = field(default_factory=set)
    dependents: dict[str, tuple[str, str]] = field(default_factory=dict)
    reasons: set[str] = field(default_factory=set)

    def render(self, *, markdown: bool) -> str:
        """Render fixed explanations and validated dataset IDs."""
        lines = ["## Connector impact" if markdown else "Connector impact"]

        def section(title: str, items: list[str]) -> None:
            lines.extend(("", f"### {title}" if markdown else title))
            lines.extend(f"- {item}" for item in (items or ["None"]))

        def display(dataset_id: str) -> str:
            return f"`{dataset_id}`" if markdown else dataset_id

        section("Direct changes", [display(dataset_id) for dataset_id in sorted(self.direct)])
        section("Removed IDs", [display(dataset_id) for dataset_id in sorted(self.removed)])
        section(
            "Affected dependents",
            [
                f"{display(dataset_id)} ({kind} {display(parent)})"
                for dataset_id, (parent, kind) in sorted(self.dependents.items())
            ],
        )
        total = "unknown" if self.total is None else str(self.total)
        if self.reasons:
            count = f"{total} of {total}" if self.total is not None else "total unknown"
            lines.extend(("", f"Recommendation: full connector suite ({count})."))
            section("Full-suite reasons", sorted(self.reasons))
        else:
            count = len(self.direct) + len(self.dependents)
            lines.extend(("", f"Recommended connectors: {count} of {total}."))
        lines.extend(("", "Advisory only. CI coverage is unchanged."))
        return "\n".join(lines)


def _git(*args: str, input_data: bytes | None = None) -> bytes:
    try:
        # A partial clone may lack a blob. Report that instead of contacting its remote.
        result = subprocess.run(  # ruff: ignore[subprocess-without-shell-equals-true] - arguments are separate and the executable is fixed
            ["git", *args],  # ruff: ignore[start-process-with-partial-path] - Git is resolved on PATH
            input=input_data,
            capture_output=True,
            check=True,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_NO_REPLACE_OBJECTS": "1"},
        )
    except (OSError, subprocess.CalledProcessError) as error:
        raise _AnalysisError("Git could not read the committed history. Check the refs and checkout depth.") from error
    return result.stdout


def _resolve(ref: str) -> str:
    return _git("rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").strip().decode("ascii")


def _merge_base(base: str, head: str) -> str:
    bases = _git("merge-base", "--all", base, head).decode("ascii").splitlines()
    if len(bases) != 1:
        raise _AnalysisError("Git did not find a unique merge base.")
    merge_base = bases[0]
    # CI's checkout contains the PR base as a parent of the merge commit. In a
    # shallow checkout of diverged branches, hidden history can change the answer.
    if merge_base not in {base, head} and _git("rev-parse", "--is-shallow-repository").strip() == b"true":
        raise _AnalysisError("The refs diverge in a shallow checkout. Git may be missing merge-base history.")
    return merge_base


def _tree(ref: str) -> dict[str, _Blob]:
    tree = {}
    for entry in _git("ls-tree", "-rlz", ref, "--", _DATASET_ROOT.rstrip("/")).split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        mode, _, oid, size = metadata.split()
        path = os.fsdecode(raw_path)
        if not path.startswith(_DATASET_ROOT):
            raise _AnalysisError("The datasets directory is not a regular Git tree.")
        tree[path.removeprefix(_DATASET_ROOT)] = _Blob(oid, mode, 0 if size == b"-" else int(size))
    return tree


def _read_blobs(blobs: list[_Blob]) -> dict[bytes, bytes]:
    if any(not blob.regular or blob.size > _MAX_BLOB_SIZE for blob in blobs):
        raise _AnalysisError("A dataset card or Python file is oversized or is not a regular Git file.")
    sizes = {blob.oid: blob.size for blob in blobs}
    if not sizes:
        return {}
    # Request object IDs, so arbitrary path bytes never enter the batch protocol.
    response = _git("cat-file", "--batch", input_data=b"\n".join(sizes) + b"\n")
    with io.BytesIO(response) as stream:
        contents = {}
        for oid, size in sizes.items():
            if stream.readline().split() != [oid, b"blob", str(size).encode("ascii")]:
                raise _AnalysisError("Git could not read a dataset card or Python blob.")
            contents[oid] = stream.read(size)
            if stream.read(1) != b"\n":
                raise _AnalysisError("Git returned an incomplete blob.")
        return contents


def _parent_ids(parents: object) -> set[str]:
    if not isinstance(parents, dict):
        raise _AnalysisError("A dataset card has invalid parent references.")
    ids = set()
    for reference in parents.values():
        if isinstance(reference, str):
            dataset_id, _, version = reference.partition("@")
        elif isinstance(reference, dict):
            dataset_id, version = reference.get("dataset_id"), reference.get("version")
        else:
            raise _AnalysisError("A dataset card has an invalid parent reference.")
        if not (isinstance(dataset_id, str) and _ID.fullmatch(dataset_id)):
            raise _AnalysisError("A dataset card has an invalid parent dataset ID.")
        if not (isinstance(version, str) and _VERSION.fullmatch(version)):
            raise _AnalysisError("A dataset card has an invalid parent version.")
        ids.add(dataset_id)
    return ids


def _snapshot(ref: str) -> _Snapshot:
    tree = _tree(ref)
    cards = {path: blob for path, blob in tree.items() if path == f"{_folder(path)}/dataset.yaml"}
    contents = _read_blobs(list(cards.values()))
    ids: dict[str, str] = {}
    parents: dict[str, set[str]] = {}
    for path, blob in cards.items():
        try:
            card = yaml.load(contents[blob.oid], Loader=_CardLoader)  # ruff: ignore[unsafe-yaml-load] - inherits yaml.SafeLoader
        except (yaml.YAMLError, RecursionError, ValueError) as error:
            raise _AnalysisError("A dataset card could not be parsed.") from error
        dataset_id = card.get("dataset_id") if isinstance(card, dict) else None
        if not isinstance(dataset_id, str) or not _ID.fullmatch(dataset_id):
            raise _AnalysisError("A dataset card is missing a valid dataset ID.")
        if dataset_id in parents:
            raise _AnalysisError("A committed tree has duplicate dataset IDs.")
        ids[path.rsplit("/", 1)[0]] = dataset_id
        parents[dataset_id] = _parent_ids(card.get("parents", {}))
    return _Snapshot(tree, ids, parents)


def _import_paths(node: ast.AST, package: tuple[str, ...]) -> list[tuple[str, ...]]:
    if isinstance(node, ast.Import):
        return [tuple(alias.name.split(".")) for alias in node.names]
    if not isinstance(node, ast.ImportFrom):
        return []
    if node.level > len(package):
        raise _AnalysisError("A connector has a relative import outside its package.")
    prefix = package[: len(package) + 1 - node.level] if node.level else ()
    module = (*prefix, *node.module.split(".")) if node.module else prefix
    # The imported name can be the connector itself, as in "from .. import other".
    return [module, *((*module, alias.name) for alias in node.names)]


def _parse_python(source: bytes) -> ast.Module:
    try:
        return ast.parse(source)
    except (SyntaxError, ValueError, RecursionError) as error:
        raise _AnalysisError("A connector Python file could not be parsed.") from error


def _import_dependencies(path: str, source: bytes, ids: dict[str, str]) -> set[str]:
    package = (*_IMPORT_ROOT, *path.split("/")[:-1])
    targets = set()
    for node in ast.walk(_parse_python(source)):
        for location in _import_paths(node, package):
            if location[: len(_IMPORT_ROOT)] != _IMPORT_ROOT:
                continue
            if location[-1] == "*" and len(location) <= _CONNECTOR_DEPTH:
                raise _AnalysisError("A connector uses a wildcard import across connector packages.")
            if len(location) >= _CONNECTOR_DEPTH:
                target = ids.get("/".join(location[len(_IMPORT_ROOT) : _CONNECTOR_DEPTH]))
                if target is None:
                    raise _AnalysisError("A static import under the datasets package has no identifiable connector.")
                targets.add(target)
    return targets


def _reverse_dependencies(old: _Snapshot, new: _Snapshot) -> dict[str, dict[str, str]]:
    reverse: dict[str, dict[str, str]] = defaultdict(dict)
    sources = {
        blob
        for snapshot in (old, new)
        for path, blob in snapshot.tree.items()
        if path.endswith(".py") and _folder(path) in snapshot.ids
    }
    contents = _read_blobs(sorted(sources, key=lambda blob: blob.oid))
    for snapshot, other in ((old, new), (new, old)):
        # Resolve against the source tree first. The other tree also lets a
        # surviving import point to a connector moved or deleted by the change.
        ids = other.ids | snapshot.ids
        for path, blob in snapshot.tree.items():
            owner = snapshot.ids.get(_folder(path))
            if owner is None or not path.endswith(".py"):
                continue
            for target in _import_dependencies(path, contents[blob.oid], ids) - {owner}:
                reverse[target][owner] = "imports"
        for owner, parents in snapshot.parents.items():
            for parent in parents - {owner}:
                reverse[parent][owner] = "declares parent"
    return reverse


def _folder(path: str) -> str:
    return "/".join(path.split("/", 2)[:2])


def _is_org_marker(path: str, old: _Snapshot, new: _Snapshot) -> bool:
    # The first connector in an organization often adds a docstring-only __init__.py.
    # Treat edits to an existing organization and any executable code as shared changes.
    if path.count("/") != 1 or not path.endswith("/__init__.py"):
        return False
    present, absent = (new, old) if path in new.tree else (old, new)
    prefix = path.removesuffix("__init__.py")
    if any(name.startswith(prefix) for name in absent.tree) or not any(name.startswith(prefix) for name in present.ids):
        return False
    blob = present.tree[path]
    module = _parse_python(_read_blobs([blob])[blob.oid])
    return not module.body or (len(module.body) == 1 and ast.get_docstring(module) is not None)


def _change(path: str, old: _Snapshot, new: _Snapshot, report: _Report, propagate: set[str]) -> None:
    if path.startswith(_DATASET_ROOT):
        local = path.removeprefix(_DATASET_ROOT)
        folder = _folder(local)
        owners = {snapshot.ids[folder] for snapshot in (old, new) if folder in snapshot.ids}
        relative = local.removeprefix(f"{folder}/")
        if owners and relative != local:
            if any(local in snapshot.tree and not snapshot.tree[local].regular for snapshot in (old, new)):
                report.reasons.add("A changed connector path is not a regular Git file.")
            if relative in _DOC_NAMES or relative.startswith("docs/"):
                return
            report.direct.update(owners & new.parents.keys())
            if not relative.startswith("tests/"):
                propagate.update(owners)
            return
        if not _is_org_marker(local, old, new):
            report.reasons.add("A dataset path is shared or has no identifiable connector.")
    elif (
        path.startswith("docs/")
        or (path.endswith(".md") and ("/" not in path or path.startswith(".agents/skills/")))
        or path in {"LICENSE", "zensical.toml", f"{_CONNECTORS}/README.md", "packages/timenet/README.md"}
    ):
        return
    elif path.startswith(f"{_CONNECTORS}/"):
        report.reasons.add("Shared connector code or configuration changed.")
    elif path.startswith("packages/timenet/"):
        report.reasons.add("TimeNet core changed.")
    elif path.startswith(".github/") or path in {"Makefile", ".pre-commit-config.yaml", "conftest.py"}:
        report.reasons.add("CI or shared test configuration changed.")
    elif path in {"uv.lock", "pyproject.toml", ".python-version"}:
        report.reasons.add("Workspace dependencies or configuration changed.")
    else:
        report.reasons.add("A changed path could not be classified.")


def _expand(propagate: set[str], old: _Snapshot, new: _Snapshot, report: _Report) -> None:
    if not (report.direct or report.removed):
        return
    reverse = _reverse_dependencies(old, new)
    queue = deque(sorted(propagate))
    seen = set(propagate)
    while queue:
        parent = queue.popleft()
        for dependent, kind in sorted(reverse.get(parent, {}).items()):
            if dependent in seen:
                continue
            if dependent in new.parents and dependent not in report.direct:
                report.dependents[dependent] = (parent, kind)
            queue.append(dependent)
            seen.add(dependent)


def _analyze(base_ref: str, head_ref: str) -> _Report:
    report = _Report()
    try:
        head = _resolve(head_ref)
        new = _snapshot(head)
        report.total = len(new.ids)
        merge_base = _merge_base(_resolve(base_ref), head)
        if merge_base == head:
            return report
        old = _snapshot(merge_base)
        report.removed = old.parents.keys() - new.parents.keys()
        if (old.ids.keys() - new.ids.keys()) & {_folder(path) for path in new.tree}:
            report.reasons.add("A former connector folder still has files but no dataset card.")
        propagate = set(report.removed)
        # With rename detection disabled, both sides of each move are classified
        # in their original locations, including moves across connector boundaries.
        for raw_path in _git(
            "diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", merge_base, head, "--"
        ).split(b"\0"):
            if raw_path:
                _change(os.fsdecode(raw_path), old, new, report, propagate)
        _expand(propagate, old, new, report)
    except _AnalysisError as error:
        report.reasons.add(str(error))
    return report


def main() -> None:
    """Print an advisory connector impact report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="Base Git ref")
    parser.add_argument("--head", default="HEAD", help="Head Git ref (default: HEAD)")
    parser.add_argument("--markdown", action="store_true", help="Format the report as Markdown")
    args = parser.parse_args()
    print(_analyze(args.base, args.head).render(markdown=args.markdown))


if __name__ == "__main__":
    main()
