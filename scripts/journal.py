#!/usr/bin/env python3
"""Create or append to a daily competitive-programming journal.

Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

TIMEZONE = ZoneInfo("Europe/Bucharest")
ROOT = Path(__file__).resolve().parents[1]
JOURNAL_DIR = ROOT / "journal"
TEMPLATE_PATH = JOURNAL_DIR / "TEMPLATE.md"
FILENAME_SUFFIX = "competitive-programming.md"


def now_local() -> datetime:
    return datetime.now(TIMEZONE)


def daily_path(moment: datetime | None = None) -> Path:
    moment = moment or now_local()
    return JOURNAL_DIR / f"{moment:%Y%m%d}-{FILENAME_SUFFIX}"


def create_daily_file() -> tuple[Path, bool]:
    path = daily_path()
    if path.exists():
        return path, False

    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(f"Missing template: {TEMPLATE_PATH}")

    moment = now_local()
    content = TEMPLATE_PATH.read_text(encoding="utf-8")
    content = content.replace("YYYY-MM-DD", moment.strftime("%Y-%m-%d"), 1)
    content = content.replace("HH:MM", moment.strftime("%H:%M"), 1)

    JOURNAL_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path, True


def next_session_number(content: str) -> int:
    numbers = [int(value) for value in re.findall(r"^### Session (\d+)\b", content, re.MULTILINE)]
    return max(numbers, default=0) + 1


def prompt_text(label: str, default: str = "Not recorded") -> str:
    value = input(f"{label}: ").strip()
    return value or default


def add_session() -> Path:
    path, _ = create_daily_file()
    content = path.read_text(encoding="utf-8")
    session_number = next_session_number(content)
    moment = now_local()

    print("Enter confirmed session information. Leave blank for 'Not recorded'.")
    focus = prompt_text("Focus")
    duration = prompt_text("Duration")
    mode = prompt_text("Mode")
    problem = prompt_text("Problem ID and title")
    url = prompt_text("Codeforces URL")
    rating = prompt_text("Rating")
    status = prompt_text("Status")
    independent = prompt_text("Independent attempt time")
    hint = prompt_text("Highest AI hint level", "None")
    material = prompt_text("External material used", "None")
    lesson = prompt_text("Main lesson")

    block = f"""

### Session {session_number} — {moment:%H:%M}

**Focus:** {focus}  
**Duration:** {duration}  
**Mode:** {mode}

#### Problem: {problem}

- **URL:** {url}
- **Rating:** {rating}
- **Tags:** Not recorded
- **Status:** {status}
- **Independent attempt:** {independent}
- **Highest AI hint level:** {hint}
- **External material used:** {material}

**Initial reasoning**

Not recorded.

**Tests or counterexamples tried**

Not recorded.

**Key observation**

Not recorded.

**Correctness reasoning**

Not recorded.

**Complexity**

Not recorded.

**Implementation or debugging notes**

Not recorded.

**Lesson retained**

{lesson}
"""

    marker = "\n## Problems summary\n"
    if marker not in content:
        raise ValueError(f"Required heading missing from {path}")

    updated = content.replace(marker, block + marker, 1)
    path.write_text(updated, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("start", help="Create today's journal if it does not exist")
    subparsers.add_parser("add", help="Append an interactive session to today's journal")
    subparsers.add_parser("path", help="Print today's journal path")
    args = parser.parse_args()

    try:
        if args.command == "start":
            path, created = create_daily_file()
            print(f"{'Created' if created else 'Already exists'}: {path.relative_to(ROOT)}")
        elif args.command == "add":
            path = add_session()
            print(f"Updated: {path.relative_to(ROOT)}")
        elif args.command == "path":
            print(daily_path().relative_to(ROOT))
        return 0
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
