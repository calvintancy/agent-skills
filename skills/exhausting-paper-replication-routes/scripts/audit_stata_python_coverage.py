#!/usr/bin/env python3
"""Validate complete Stata-file/section coverage by executed Python routes."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


EXECUTED = {"ported_executed", "equivalent_behavior_executed"}
BLOCKED = {"blocked_missing_input", "blocked_underidentified"}
NONEXECUTABLE = {"not_applicable_comment_or_declaration"}
ALLOWED = EXECUTED | BLOCKED | NONEXECUTABLE


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def relative(path: Path, repo_root: Path) -> str:
    try:
        return path.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def discover(roots: list[Path], repo_root: Path) -> dict[str, Path]:
    found: dict[str, Path] = {}
    for root in roots:
        if not root.exists():
            raise FileNotFoundError(f"coverage root does not exist: {root}")
        candidates = [root] if root.is_file() else root.rglob("*")
        for candidate in candidates:
            if candidate.is_file() and candidate.suffix.lower() in {".do", ".ado"}:
                found[relative(candidate, repo_root)] = candidate
    return dict(sorted(found.items()))


def hashed_paths(
    values: object,
    hashes: object,
    repo_root: Path,
    field: str,
    errors: list[str],
) -> None:
    if not isinstance(values, list) or not values:
        errors.append(f"{field} must be a non-empty list")
        return
    if not isinstance(hashes, dict):
        errors.append(f"{field}_sha256 must be an object keyed by path")
        hashes = {}
    if set(value for value in values if isinstance(value, str)) != set(hashes):
        errors.append(f"{field}_sha256 keys must exactly match {field}")
    for value in values:
        if not isinstance(value, str) or not value:
            errors.append(f"{field} contains a non-string/empty path")
            continue
        artifact = Path(value) if Path(value).is_absolute() else repo_root / value
        if not artifact.is_file():
            errors.append(f"{field} path does not exist: {value}")
        elif hashes.get(value) != digest(artifact):
            errors.append(f"{field} sha256 mismatch: {value}")


def terminal_statuses(
    values: object,
    hashes: object,
    repo_root: Path,
    prefix: str,
    execution_source_sha256: object,
    execution_source_hashes: object,
    errors: list[str],
) -> None:
    hashed_paths(values, hashes, repo_root, f"{prefix} status_paths", errors)
    if not isinstance(values, list):
        return
    for value in values:
        if not isinstance(value, str):
            continue
        artifact = Path(value) if Path(value).is_absolute() else repo_root / value
        if not artifact.is_file():
            continue
        try:
            status = json.loads(artifact.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{prefix} status is not valid JSON ({value}): {exc}")
            continue
        terminal = status.get("terminal")
        state = status.get("status", status.get("state"))
        exit_code = status.get("direct_exit_code")
        if terminal is not True:
            errors.append(f"{prefix} status is not explicitly terminal: {value}")
        if state not in {"completed", "succeeded"}:
            errors.append(f"{prefix} status is not successful: {value} ({state!r})")
        if exit_code != 0:
            errors.append(f"{prefix} direct_exit_code is not zero: {value} ({exit_code!r})")
        if isinstance(execution_source_hashes, dict):
            if status.get("python_source_hashes") != execution_source_hashes:
                errors.append(f"{prefix} process-start Python hash map mismatch: {value}")
        elif status.get("python_source_sha256") != execution_source_sha256:
            errors.append(f"{prefix} process-start Python hash mismatch: {value}")


def validate(manifest: dict, files: dict[str, Path], repo_root: Path) -> list[str]:
    errors: list[str] = []
    entries = manifest.get("entries")
    if manifest.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")
    if not isinstance(entries, list):
        return errors + ["entries must be a list"]

    indexed: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("stata_path"), str):
            errors.append("every entry must be an object with string stata_path")
            continue
        path = entry["stata_path"]
        if path in indexed:
            errors.append(f"duplicate manifest entry: {path}")
        indexed[path] = entry

    missing = sorted(set(files) - set(indexed))
    extra = sorted(set(indexed) - set(files))
    errors.extend(f"unmapped Stata file: {path}" for path in missing)
    errors.extend(f"manifest path was not discovered: {path}" for path in extra)

    for stata_path in sorted(set(files) & set(indexed)):
        source = files[stata_path]
        entry = indexed[stata_path]
        line_count = len(source.read_text(encoding="utf-8", errors="replace").splitlines())
        if entry.get("sha256") != digest(source):
            errors.append(f"sha256 mismatch: {stata_path}")
        if entry.get("line_count") != line_count:
            errors.append(f"line_count mismatch for {stata_path}: expected {line_count}")
        sections = entry.get("sections")
        if not isinstance(sections, list) or not sections:
            errors.append(f"sections missing: {stata_path}")
            continue
        expected_start = 1
        for index, section in enumerate(sections, start=1):
            prefix = f"{stata_path} section {index}"
            if not isinstance(section, dict):
                errors.append(f"{prefix} must be an object")
                continue
            start, end = section.get("line_start"), section.get("line_end")
            if not isinstance(start, int) or not isinstance(end, int) or start > end:
                errors.append(f"{prefix} has invalid line range")
                continue
            if start != expected_start:
                errors.append(f"{prefix} must start at line {expected_start}, got {start}")
            expected_start = end + 1
            status = section.get("status")
            if status not in ALLOWED:
                errors.append(f"{prefix} has unsupported status: {status!r}")
            elif status in EXECUTED:
                hashed_paths(
                    section.get("python_paths"),
                    section.get("python_paths_sha256"),
                    repo_root,
                    f"{prefix} python_paths",
                    errors,
                )
                hashed_paths(
                    section.get("evidence_paths"),
                    section.get("evidence_paths_sha256"),
                    repo_root,
                    f"{prefix} evidence_paths",
                    errors,
                )
                source_hash = section.get("execution_source_sha256")
                python_hashes = section.get("python_paths_sha256")
                source_hashes = section.get("execution_source_hashes")
                if source_hashes is not None:
                    if not isinstance(source_hashes, dict) or not source_hashes:
                        errors.append(f"{prefix} execution_source_hashes must be a non-empty object")
                    elif not isinstance(python_hashes, dict) or source_hashes != python_hashes:
                        errors.append(f"{prefix} execution_source_hashes must exactly match current python_paths_sha256")
                elif not isinstance(source_hash, str) or not isinstance(python_hashes, dict) or source_hash not in python_hashes.values():
                    errors.append(f"{prefix} execution_source_sha256 must match a current python_paths hash")
                terminal_statuses(
                    section.get("status_paths"),
                    section.get("status_paths_sha256"),
                    repo_root,
                    prefix,
                    source_hash,
                    source_hashes,
                    errors,
                )
                commands = section.get("execution_commands")
                if (
                    not isinstance(commands, list)
                    or not commands
                    or any(not isinstance(command, str) or not command.strip() for command in commands)
                ):
                    errors.append(f"{prefix} execution_commands must be a non-empty string list")
            else:
                if not isinstance(section.get("reason"), str) or not section["reason"].strip():
                    errors.append(f"{prefix} requires a reason")
                if status in BLOCKED and (
                    not isinstance(section.get("reopen_condition"), str)
                    or not section["reopen_condition"].strip()
                ):
                    errors.append(f"{prefix} requires a reopen_condition")
                if status in BLOCKED:
                    boundary = section.get("boundary_execution")
                    if not isinstance(boundary, dict):
                        errors.append(f"{prefix} blocked row requires boundary_execution evidence")
                    else:
                        hashed_paths(
                            boundary.get("python_paths"),
                            boundary.get("python_paths_sha256"),
                            repo_root,
                            f"{prefix} boundary python_paths",
                            errors,
                        )
                        hashed_paths(
                            boundary.get("evidence_paths"),
                            boundary.get("evidence_paths_sha256"),
                            repo_root,
                            f"{prefix} boundary evidence_paths",
                            errors,
                        )
                        source_hash = boundary.get("execution_source_sha256")
                        source_hashes = boundary.get("execution_source_hashes")
                        python_hashes = boundary.get("python_paths_sha256")
                        if source_hashes is not None:
                            if not isinstance(source_hashes, dict) or not source_hashes:
                                errors.append(f"{prefix} boundary execution_source_hashes must be a non-empty object")
                            elif not isinstance(python_hashes, dict) or source_hashes != python_hashes:
                                errors.append(f"{prefix} boundary execution_source_hashes must exactly match current python_paths_sha256")
                        elif not isinstance(source_hash, str) or not isinstance(python_hashes, dict) or source_hash not in python_hashes.values():
                            errors.append(f"{prefix} boundary execution_source_sha256 must match a current python_paths hash")
                        terminal_statuses(
                            boundary.get("status_paths"),
                            boundary.get("status_paths_sha256"),
                            repo_root,
                            f"{prefix} boundary",
                            source_hash,
                            source_hashes,
                            errors,
                        )
                        commands = boundary.get("execution_commands")
                        if (
                            not isinstance(commands, list)
                            or not commands
                            or any(not isinstance(command, str) or not command.strip() for command in commands)
                        ):
                            errors.append(f"{prefix} boundary execution_commands must be a non-empty string list")
        if expected_start != line_count + 1:
            errors.append(
                f"section ranges do not cover all of {stata_path}: "
                f"last covered line {expected_start - 1}, file has {line_count}"
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--root", action="append", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    roots = [path if path.is_absolute() else repo_root / path for path in args.root]
    manifest_path = args.manifest if args.manifest.is_absolute() else repo_root / args.manifest
    try:
        files = discover(roots, repo_root)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        errors = validate(manifest, files, repo_root)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"valid": False, "errors": [str(exc)]}, indent=2))
        return 2

    report = {
        "valid": not errors,
        "discovered_stata_files": len(files),
        "manifest_entries": len(manifest.get("entries", [])),
        "errors": errors,
    }
    print(json.dumps(report, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
