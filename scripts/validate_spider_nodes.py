#!/usr/bin/env python3
"""Validate changed Siri-Jaal parent and Spider Web child records.

This is a static documentation contract check. It does not validate runtime
integrations, external links, deployments, or repository permissions.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+\.md)(?:#[^)]+)?\)")


def section(text: str, heading: str) -> str:
    match = re.search(
        rf"^##\s+{re.escape(heading)}\s*$([\s\S]*?)(?=^##\s+|\Z)",
        text,
        re.MULTILINE,
    )
    return match.group(1) if match else ""


def validate_parent_text(text: str) -> list[str]:
    errors: list[str] = []
    child_section = section(text, "Two child nodes") or section(text, "Child edges")
    links = MARKDOWN_LINK.findall(child_section)
    if len(links) != 2:
        errors.append(f"expected exactly 2 child Markdown links in the child section; found {len(links)}")
    if len(set(links)) != 2:
        errors.append("child links must point to two distinct files")
    if "PENDING" not in text:
        errors.append("parent must explicitly mark future descendants or uncreated work as PENDING")
    return errors


def validate_child_text(text: str) -> list[str]:
    errors: list[str] = []
    if not re.search(r"^\s*-?\s*\*\*Node ID:\*\*\s*\S+", text, re.MULTILINE):
        errors.append("missing non-empty Node ID field")
    parent_match = re.search(r"^\s*-?\s*\*\*Parent:\*\*\s*\[[^]]+\]\(([^)]+\.md)(?:#[^)]+)?\)", text, re.MULTILINE)
    if not parent_match:
        errors.append("missing Markdown parent backlink")
    elif re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", parent_match.group(1)) or parent_match.group(1).startswith("/") :
        errors.append("parent backlink must use a repository-relative Markdown path")
    if not re.search(r"next[- ]generation", text, re.IGNORECASE):
        errors.append("missing next-generation expansion rule")
    if "PENDING" not in text:
        errors.append("must state that uncreated descendants remain PENDING")
    return errors


def validate_link_targets(
    source: Path, text: str, repo_root: Path | None = None
) -> list[str]:
    """Check relative Markdown targets and, when supplied, keep them in the repo."""
    errors: list[str] = []
    root = repo_root.resolve() if repo_root is not None else None
    for target in MARKDOWN_LINK.findall(text):
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target) or target.startswith("/"):
            continue
        resolved = (source.parent / target.split("#", 1)[0]).resolve()
        if root is not None and not resolved.is_relative_to(root):
            errors.append(f"Markdown link target escapes repository root: {target}")
            continue
        if not resolved.is_file():
            errors.append(f"Markdown link target does not exist: {target}")
    return errors


def validate_path(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    normalized = path.as_posix()
    if normalized.startswith("governance/siri-jaal/SIRI-"):
        errors = validate_parent_text(text)
    elif normalized.startswith("governance/spider-web/nodes/"):
        errors = validate_child_text(text)
    else:
        return []
    return errors + validate_link_targets(path, text, Path.cwd())


def main(argv: list[str]) -> int:
    errors: list[str] = []
    for raw_path in argv:
        path = Path(raw_path)
        if not path.is_file():
            errors.append(f"{raw_path}: changed governance file is missing from checkout")
            continue
        if not (
            raw_path.startswith("governance/siri-jaal/SIRI-")
            or raw_path.startswith("governance/spider-web/nodes/")
        ):
            continue
        for error in validate_path(path):
            errors.append(f"{raw_path}: {error}")
    if errors:
        print("\n".join(f"FAIL: {error}" for error in errors))
        return 1
    print("PASS: changed Siri-Jaal / Spider Web node contracts and local links are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
