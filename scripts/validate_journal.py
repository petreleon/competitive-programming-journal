#!/usr/bin/env python3
"""Validate daily competitive-programming journal files."""

from __future__ import annotations

import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOURNAL_DIR = ROOT / "journal"
NAME_RE = re.compile(r"^(\d{8})-competitive-programming\.md$")
REQUIRED_HEADINGS = (
    "## Daily objective",
    "## Sessions",
    "## Problems summary",
    "## Concepts practised",
    "## Mistakes and debugging patterns",
    "## What improved today",
    "## Next session",
    "## Daily metrics",
    "## AI assistance disclosure",
)


def main() -> int:
    errors: list[str] = []
    seen_dates: set[str] = set()

    for path in sorted(JOURNAL_DIR.glob("*.md")):
        if path.name == "TEMPLATE.md":
            continue

        match = NAME_RE.fullmatch(path.name)
        if not match:
            errors.append(f"Invalid journal filename: {path.relative_to(ROOT)}")
            continue

        date_text = match.group(1)
        try:
            parsed = datetime.strptime(date_text, "%Y%m%d")
        except ValueError:
            errors.append(f"Invalid date in filename: {path.relative_to(ROOT)}")
            continue

        if date_text in seen_dates:
            errors.append(f"Duplicate journal date: {date_text}")
        seen_dates.add(date_text)

        content = path.read_text(encoding="utf-8")
        expected_title = f"# Competitive Programming Journal — {parsed:%Y-%m-%d}"
        if not content.startswith(expected_title):
            errors.append(f"Title/date mismatch: {path.relative_to(ROOT)}")

        positions = []
        for heading in REQUIRED_HEADINGS:
            position = content.find(heading)
            if position < 0:
                errors.append(f"Missing '{heading}' in {path.relative_to(ROOT)}")
            positions.append(position)

        existing_positions = [position for position in positions if position >= 0]
        if existing_positions != sorted(existing_positions):
            errors.append(f"Required headings are out of order: {path.relative_to(ROOT)}")

    if errors:
        print("Journal validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Journal validation passed for {len(seen_dates)} daily file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
