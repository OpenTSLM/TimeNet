"""Recommend connector tests from changes between two committed Git trees."""

import argparse
import ast
from collections import defaultdict, deque
from collections.abc import Container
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
_NESTED_FOLDER_DEPTH = 2
# The TimeNet DatasetId pattern, also safe in terminal and Markdown output.
_ID = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*/[A-Za-z0-9_-][A-Za-z0-9._-]*")
_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
_MAX_BLOB_SIZE = 2 * 1024 * 1024
_DOC_NAMES = {"AGENTS.md", "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "LICENSE"}


class _AnalysisError(Exception):
    """An analysis failure with a fixed, safe explanation."""


class _CardLoader(yaml.SafeLoader):
    def compose_mapping_node(self, anchor: str | None) -> yaml.MappingNode:
        """Check each mapping before PyYAML merges defaults into it."""
        node = super().compose_mapping_node(anchor)
        keys = set()
        merge = object()
        for key, _ in node.value:
            if not isinstance(key, yaml.ScalarNode):
                raise _AnalysisError("A dataset card has a non-scalar key.")
            value = merge if key.tag == "tag:yaml.org,2002:merge" else self.construct_object(key)
            if value in keys:
                raise _AnalysisError("A dataset card has duplicate keys.")
            keys.add(value)
        return node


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


_ModulePath = tuple[str, ...]
_OwnedModule = tuple[_ModulePath, str]
_ModuleImporters = dict[_ModulePath, set[_OwnedModule]]


@dataclass
class _Changes:
    """Track test modules separately so only imported helpers affect other connectors."""

    connectors: set[str]
    test_modules: set[_OwnedModule] = field(default_factory=set)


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
    for entry in _git("ls-tree", "--full-tree", "-rlz", ref, "--", _DATASET_ROOT.rstrip("/")).split(b"\0"):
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
    cards = {
        path: blob
        for path, blob in tree.items()
        if path.endswith("/dataset.yaml") and path.count("/") in {1, _NESTED_FOLDER_DEPTH}
    }
    contents = _read_blobs(list(cards.values()))
    ids: dict[str, str] = {}
    parents: dict[str, set[str]] = {}
    for path, blob in cards.items():
        try:
            card = yaml.load(contents[blob.oid], Loader=_CardLoader)  # ruff: ignore[unsafe-yaml-load] - inherits yaml.SafeLoader
        except (yaml.YAMLError, RecursionError, TypeError, ValueError) as error:
            raise _AnalysisError("A dataset card could not be parsed.") from error
        dataset_id = card.get("dataset_id") if isinstance(card, dict) else None
        if not isinstance(dataset_id, str) or not _ID.fullmatch(dataset_id):
            raise _AnalysisError("A dataset card is missing a valid dataset ID.")
        if dataset_id in parents:
            raise _AnalysisError("A committed tree has duplicate dataset IDs.")
        ids[path.rsplit("/", 1)[0]] = dataset_id
        parents[dataset_id] = _parent_ids(card.get("parents", {}))
    if any("/" in folder and folder.split("/", 1)[0] in ids for folder in ids):
        raise _AnalysisError("A committed tree has overlapping connector folders.")
    return _Snapshot(tree, ids, parents)


def _parse_python(source: bytes) -> ast.Module:
    try:
        return ast.parse(source)
    except (SyntaxError, ValueError, RecursionError) as error:
        raise _AnalysisError("A connector Python file could not be parsed.") from error


def _raw_imports(source: bytes) -> list[tuple[int, _ModulePath]]:
    imports = []
    for node in ast.walk(_parse_python(source)):
        if isinstance(node, ast.Import):
            imports.extend((0, tuple(alias.name.split("."))) for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = tuple(node.module.split(".")) if node.module else ()
            # Include the imported name so "from .. import other" resolves
            # to the sibling connector even when the package alone would not.
            imports.extend((node.level, (*module, alias.name)) for alias in node.names)
    return imports


def _package(path: str) -> _ModulePath:
    return tuple(path.split("/")[:-1])


def _folder(parts: _ModulePath, folders: Container[str]) -> str | None:
    nested = "/".join(parts[:_NESTED_FOLDER_DEPTH])
    if len(parts) >= _NESTED_FOLDER_DEPTH and nested in folders:
        return nested
    return parts[0] if parts and parts[0] in folders else None


def _module_path(path: str) -> _ModulePath:
    return tuple(path.removesuffix(".py").removesuffix("/__init__").split("/"))


def _import_target(parts: _ModulePath, snapshot: _Snapshot, other: _Snapshot) -> str:
    wildcard = parts[-1:] == ("*",)
    module = parts[:-1] if wildcard else parts
    folder = _folder(module, snapshot.ids)
    if folder is not None:
        return snapshot.ids[folder]
    # A surviving import can still reference a moved or deleted connector. A
    # former flat connector may now be an organization with several connectors.
    folder = _folder(module, other.ids)
    if folder is not None and ("/" in folder or not any(name.startswith(f"{folder}/") for name in snapshot.ids)):
        return other.ids[folder]
    if wildcard:
        raise _AnalysisError("A connector uses a wildcard import across connector packages.")
    raise _AnalysisError("A static import under the datasets package has no identifiable connector.")


def _reverse_dependencies(
    old: _Snapshot, new: _Snapshot, *, track_modules: bool
) -> tuple[dict[str, dict[str, str]], _ModuleImporters]:
    reverse: dict[str, dict[str, str]] = defaultdict(dict)
    sources = [
        (snapshot, other, path, blob, snapshot.ids[folder])
        for snapshot, other in ((old, new), (new, old))
        for path, blob in snapshot.tree.items()
        if path.endswith(".py") and (folder := _folder(_package(path), snapshot.ids)) is not None
    ]
    # Parse each distinct blob once. Relative imports and card IDs still depend
    # on where the file lives in each revision.
    contents = _read_blobs([blob for _, _, _, blob, _ in sources])
    raw_imports = {oid: _raw_imports(source) for oid, source in contents.items()}
    importers: _ModuleImporters = {}
    if track_modules:
        importers = {_module_path(path): set() for _, _, path, _, _ in sources}
    depths = {len(module) for module in importers}
    for snapshot, other, path, blob, owner in sources:
        package = (*_IMPORT_ROOT, *_package(path))
        for level, module in raw_imports[blob.oid]:
            if level > len(package):
                raise _AnalysisError("A connector has a relative import outside its package.")
            location = (*package[: len(package) + 1 - level], *module) if level else module
            if location[: len(_IMPORT_ROOT)] != _IMPORT_ROOT:
                continue
            parts = location[len(_IMPORT_ROOT) :]
            target = _import_target(parts, snapshot, other)
            if target != owner:
                reverse[target][owner] = "imports"
            # An import also loads each package's __init__.py. Only index
            # prefixes that correspond to actual Python files in either tree.
            for depth in depths:
                if parts[:depth] in importers:
                    importers[parts[:depth]].add((_module_path(path), owner))
    for snapshot in (old, new):
        for owner, parents in snapshot.parents.items():
            for parent in parents - {owner}:
                reverse[parent][owner] = "declares parent"
    return reverse, importers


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


def _change_dataset(local: str, old: _Snapshot, new: _Snapshot, report: _Report, changes: _Changes) -> None:
    parts = _package(local)
    for snapshot in (old, new):
        blob = snapshot.tree.get(local)
        if blob is None:
            continue
        folder = _folder(parts, snapshot.ids)
        if folder is None:
            if not _is_org_marker(local, old, new):
                report.reasons.add("A dataset path is shared or has no identifiable connector.")
            continue
        if not blob.regular:
            report.reasons.add("A changed connector path is not a regular Git file.")
        relative = local.removeprefix(f"{folder}/")
        if relative in _DOC_NAMES or relative.startswith("docs/"):
            continue
        owner = snapshot.ids[folder]
        if owner in new.parents:
            report.direct.add(owner)
        if relative.startswith("tests/"):
            if relative.endswith(".py"):
                changes.test_modules.add((_module_path(local), owner))
        else:
            changes.connectors.add(owner)


def _change(path: str, old: _Snapshot, new: _Snapshot, report: _Report, changes: _Changes) -> None:
    if path.startswith(_DATASET_ROOT):
        _change_dataset(path.removeprefix(_DATASET_ROOT), old, new, report, changes)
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


def _test_dependents(changed: set[_OwnedModule], importers: _ModuleImporters) -> dict[str, str]:
    """Follow local re-exports until an import crosses into another connector."""
    dependents = {}
    seen = set(changed)
    queue = deque(sorted(changed))
    while queue:
        module, owner = queue.popleft()
        for importer in sorted(importers.get(module, ())):
            _, consumer = importer
            if consumer != owner:
                dependents.setdefault(consumer, owner)
            elif importer not in seen:
                # Another module in the same connector may re-export this helper.
                queue.append(importer)
                seen.add(importer)
    return dependents


def _expand(changes: _Changes, old: _Snapshot, new: _Snapshot, report: _Report) -> None:
    if not (changes.connectors or changes.test_modules):
        return
    reverse, importers = _reverse_dependencies(old, new, track_modules=bool(changes.test_modules))
    queue = deque(sorted(changes.connectors))
    seen = set(changes.connectors)

    def visit(dependent: str, parent: str, kind: str) -> None:
        if dependent in seen:
            return
        if dependent in new.parents and dependent not in report.direct:
            report.dependents[dependent] = (parent, kind)
        queue.append(dependent)
        seen.add(dependent)

    for dependent, parent in sorted(_test_dependents(changes.test_modules, importers).items()):
        visit(dependent, parent, "imports")
    while queue:
        parent = queue.popleft()
        for dependent, kind in sorted(reverse.get(parent, {}).items()):
            visit(dependent, parent, kind)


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
        missing_folders = old.ids.keys() - new.ids.keys()
        if missing_folders and any(
            _folder(parts, missing_folders) and _folder(parts, new.ids) is None for parts in map(_package, new.tree)
        ):
            report.reasons.add("A former connector folder still has files but no dataset card.")
        changes = _Changes(set(report.removed))
        # With rename detection disabled, both sides of each move are classified
        # in their original locations, including moves across connector boundaries.
        for raw_path in _git(
            "diff", "--no-ext-diff", "--no-relative", "--no-renames", "--name-only", "-z", merge_base, head, "--"
        ).split(b"\0"):
            if raw_path:
                _change(os.fsdecode(raw_path), old, new, report, changes)
        _expand(changes, old, new, report)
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
