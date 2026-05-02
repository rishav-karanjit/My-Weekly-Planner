#!/usr/bin/env python3
"""
Weekly Planner — create daily and weekly review files from Markdown templates.

Usage:
  python3 planner.py today          Create today's personal + work plan files
  python3 planner.py week-review    Create this week's review file
  python3 planner.py --help         Show this message
"""

import argparse
import os
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path


REPO_ROOT = Path(__file__).parent.resolve()
TEMPLATES_DIR = REPO_ROOT / "templates"
PERSONAL_DIR = REPO_ROOT / "personal"
WORK_DIR = REPO_ROOT / "work"


def get_date_context(today: date) -> dict:
    iso_year, iso_week, _ = today.isocalendar()
    # ISO week starts on Monday (weekday() == 0)
    monday = today - timedelta(days=today.weekday())
    sunday = monday + timedelta(days=6)
    return {
        "{{DATE}}": today.strftime("%Y-%m-%d"),
        "{{WEEKDAY}}": today.strftime("%A"),
        "{{YEAR}}": str(iso_year),
        "{{WEEK}}": f"{iso_week:02d}",
        "{{WEEK_START}}": monday.strftime("%Y-%m-%d"),
        "{{WEEK_END}}": sunday.strftime("%Y-%m-%d"),
    }


def render_template(template_path: Path, tokens: dict) -> str:
    content = template_path.read_text(encoding="utf-8")
    for token, value in tokens.items():
        content = content.replace(token, value)
    return content


def create_file(template_path: Path, destination: Path, tokens: dict) -> bool:
    """Create destination from template. Returns True if created, False if already exists."""
    if destination.exists():
        print(f"  Already exists — skipping: {destination}")
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_template(template_path, tokens), encoding="utf-8")
    print(f"  Created: {destination}")
    return True


def open_in_editor(path: Path) -> None:
    editor = os.environ.get("EDITOR", "")
    if editor:
        subprocess.run([editor, str(path)])
    else:
        print(f"  Path: {path}")
        print("  Tip: set $EDITOR to auto-open files (e.g. export EDITOR=vim)")


def cmd_today() -> None:
    today = date.today()
    tokens = get_date_context(today)
    week_label = f"W{tokens['{{WEEK}}']}"
    year = tokens["{{YEAR}}"]
    weekday = tokens["{{WEEKDAY}}"]
    date_str = tokens["{{DATE}}"]

    print(f"==> Today: {date_str} ({weekday}), {week_label} {year}\n")

    day_subpath = Path(year) / week_label / f"{date_str}-{weekday}.md"

    print("[personal]")
    personal_file = PERSONAL_DIR / day_subpath
    create_file(TEMPLATES_DIR / "daily-personal.md", personal_file, tokens)
    open_in_editor(personal_file)

    print("\n[work]")
    work_file = WORK_DIR / day_subpath
    create_file(TEMPLATES_DIR / "daily-work.md", work_file, tokens)
    open_in_editor(work_file)


def cmd_week_review() -> None:
    today = date.today()
    tokens = get_date_context(today)
    week_label = f"W{tokens['{{WEEK}}']}"
    year = tokens["{{YEAR}}"]

    print(f"==> Week review: {week_label} {year}  ({tokens['{{WEEK_START}}']} → {tokens['{{WEEK_END}}']})\n")

    review_file = PERSONAL_DIR / year / week_label / f"review-{week_label}.md"
    create_file(TEMPLATES_DIR / "weekly-review.md", review_file, tokens)
    open_in_editor(review_file)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Weekly Planner — create daily and weekly review Markdown files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 planner.py today\n"
            "  python3 planner.py week-review\n\n"
            "Files are created under:\n"
            "  personal/YYYY/WNN/YYYY-MM-DD-Weekday.md   (committed to git)\n"
            "  work/YYYY/WNN/YYYY-MM-DD-Weekday.md       (git-ignored)\n"
            "  personal/YYYY/WNN/review-WNN.md           (committed to git)\n\n"
            "Set $EDITOR to auto-open created files:\n"
            "  export EDITOR=vim    # or nano, code, etc."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", metavar="command")
    subparsers.add_parser("today", help="Create today's personal + work plan files")
    subparsers.add_parser("week-review", help="Create this week's review file")

    args = parser.parse_args()

    if args.command == "today":
        cmd_today()
    elif args.command == "week-review":
        cmd_week_review()
    else:
        parser.print_help()
        sys.exit(0)


if __name__ == "__main__":
    main()
