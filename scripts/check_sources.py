#!/usr/bin/env python3
"""Validate the anti-ai-tells bibliography structure.

Offline by default. With --links, probe URLs in docs/SOURCES.md and report
status; blocked (403/405/429) is reported but not treated as dead.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "docs" / "SOURCES.md"
POINTER = ROOT / "references" / "sources.md"
EXPECTED_TIERS = {"W": 19, "A": 12, "P": 7, "B": 11, "C": 2, "E": 2}


def tier_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    current = None
    buf: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^## ([WAPBCDE])\.", line)
        if m:
            if current:
                sections[current] = "\n".join(buf)
            current = m.group(1)
            buf = []
        elif line.startswith("## ") and current:
            sections[current] = "\n".join(buf)
            current = None
            buf = []
        elif current:
            buf.append(line)
    if current:
        sections[current] = "\n".join(buf)
    return sections


def table_lines(section: str) -> list[str]:
    lines = []
    for line in section.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        if re.match(r"^\|\s*[-:]+", s) or s.startswith("| Source") or s.startswith("| Article"):
            continue
        lines.append(s)
    return lines


def count_rows(section: str) -> int:
    rows = table_lines(section)
    rows += [line for line in section.splitlines()
             if line.startswith("- ") and ("http" in line or line.startswith("- `"))]
    return len(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail on structural drift")
    parser.add_argument("--links", action="store_true", help="probe URLs in docs/SOURCES.md")
    args = parser.parse_args()

    text = SOURCES.read_text(encoding="utf-8")
    secs = tier_sections(text)
    counts = {k: count_rows(v) for k, v in secs.items()}
    print("Tier counts in docs/SOURCES.md:", counts)
    for k, expected in EXPECTED_TIERS.items():
        print(f"  expected {k}={expected}, got {counts.get(k)}")

    problems: list[str] = []
    if args.check:
        for k, expected in EXPECTED_TIERS.items():
            if counts.get(k) != expected:
                problems.append(f"tier {k}: expected {expected}, got {counts.get(k)}")
        if POINTER.read_text(encoding="utf-8").count("\n") > 15:
            problems.append("references/sources.md is more than 15 lines")
        if "ENISA" in text or "تجعيدات" in text:
            problems.append("known attribution/typo still present in docs/SOURCES.md")
        for k in ("A", "P", "B", "W", "C"):
            for line in table_lines(secs.get(k, "")):
                if not re.search(r"https?://", line):
                    problems.append(f"row without URL in tier {k}: {line[:80]}")

    if args.links:
        urls = sorted(set(re.findall(r"https?://[^\s)|\]`]+", text)))
        print(f"\nProbing {len(urls)} URLs...")
        for url in urls:
            r = subprocess.run(
                ["curl", "-sIL", "--max-time", "20", "-A", "Mozilla/5.0 (checks)",
                 "-o", "/dev/null", "-w", "%{http_code}", url],
                capture_output=True, text=True,
            )
            code = r.stdout.strip() or "000"
            print(f"  {code} {url}")
            if code in {"404", "000"}:
                problems.append(f"dead link ({code}): {url}")

    if problems:
        print("\nPROBLEMS:", file=sys.stderr)
        for p in problems:
            print(" -", p, file=sys.stderr)
        if args.check or args.links:
            return 1
    else:
        print("\nOK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
