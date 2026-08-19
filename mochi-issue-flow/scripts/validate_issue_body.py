#!/usr/bin/env python3
"""Validate carrier-neutral executable issue bodies before and after writes."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


CHECKBOX_RE = re.compile(r"^\s*- \[([ xX])\] .+")
PLAIN_BULLET_RE = re.compile(r"^\s*- (?!\[[ xX]\] ).+")
FULL_URL_RE = re.compile(r"https?://[^\s)]+")

REQUIRED_SECTIONS = {
    "capability": (
        "Implementation checklist",
        "Dependencies checklist",
        "Verification checklist",
    ),
    "migration": (
        "Implementation checklist",
        "Dependencies checklist",
        "Verification checklist",
        "Closeout checklist",
    ),
}


def split_sections(markdown: str) -> dict[str, list[str]]:
    """Return section bodies keyed by level-two or level-three headings."""
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in markdown.splitlines():
        heading = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if heading:
            current = heading.group(1)
            sections.setdefault(current, [])
        elif current is not None:
            sections[current].append(line)
    return sections


def validate(
    markdown: str,
    issue_type: str,
    parent_url: str | None = None,
    allow_checked: bool = False,
) -> list[str]:
    """Return deterministic validation errors; an empty list means valid."""
    errors: list[str] = []
    sections = split_sections(markdown)

    for name in REQUIRED_SECTIONS[issue_type]:
        lines = sections.get(name)
        if lines is None:
            errors.append(f"missing required section: {name}")
            continue

        checkboxes = [line for line in lines if CHECKBOX_RE.match(line)]
        if not checkboxes:
            errors.append(f"section has no checkbox: {name}")
        for line in lines:
            if PLAIN_BULLET_RE.match(line):
                errors.append(f"plain bullet in checklist section {name}: {line.strip()}")
            match = CHECKBOX_RE.match(line)
            if match and match.group(1).lower() == "x" and not allow_checked:
                errors.append(f"checked item requires --allow-checked: {line.strip()}")

    if parent_url and parent_url not in markdown:
        errors.append("parent or tracking carrier URL is missing from body")

    dependency_lines = sections.get("Dependencies checklist", [])
    for line in dependency_lines:
        if CHECKBOX_RE.match(line) and re.search(r"(?<!\w)#\d+\b", line) and not FULL_URL_RE.search(line):
            errors.append(f"dependency carrier must use a full URL: {line.strip()}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("body_file", type=Path)
    parser.add_argument("--type", choices=tuple(REQUIRED_SECTIONS), required=True)
    parser.add_argument("--parent-url")
    parser.add_argument("--allow-checked", action="store_true")
    args = parser.parse_args()

    markdown = args.body_file.read_text(encoding="utf-8")
    errors = validate(markdown, args.type, args.parent_url, args.allow_checked)
    print(json.dumps({"errors": errors, "valid": not errors}, ensure_ascii=False, sort_keys=True))
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())
