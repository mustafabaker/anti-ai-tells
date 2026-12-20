#!/usr/bin/env python3
"""Deterministic tell counter for anti-ai-tells repository claims.

The term list is explicit and finite. It reproduces the published folio
summary (control mean 6.67 tells per rep, skill mean 0) and the BEFORE/AFTER
counts used in README and COMPARISON.md.

Run from anywhere:
    python3 tests/tell_counter.py            # print markdown table
    python3 tests/tell_counter.py --check    # exit non-zero if expectations drift
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# From SKILL.md pre-output self-check step 1.
SELF_CHECK_TERMS = [
    "not just", "not only", "rather than", "serves as", "stands as", "boasts",
    "features a", "highlighting", "ensuring", "reflecting", "fostering",
    "additionally", "delve", "tapestry", "underscore", "crucial", "pivotal",
    "showcase",
]

# Era vocabulary illustrated in tests/BEFORE.md and tests/folio/SUMMARY.md.
ERA_TERMS = [
    "seamlessly", "effortlessly", "intelligently", "elegant", "empower",
    "beautifully", "second brain", "distraction-free", "in a flash",
    "web of knowledge", "knowledge graph", "kept in flow", "in an instant",
    "finally connected",
]

# Arabic tells listed in references/arabic.md section 1b.
ARABIC_TERMS = [
    "من قبل", "قام بـ", "قامت بـ", "الخاص بك", "بالإضافة إلى ذلك",
    "علاوة على ذلك", "في الختام", "في النهاية", "سواء كنت", "شبكة مترابطة",
    "شبكة معرفية",
]

EN_PATTERNS = []
for term in SELF_CHECK_TERMS + ERA_TERMS:
    if term in {"empower", "elegant"}:
        EN_PATTERNS.append((term, re.compile(r"\b" + term + r"\w*")))
    else:
        EN_PATTERNS.append((term, re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)")))

BOLD_RE = re.compile(r"\*\*[^*\n]+\*\*")


def counters(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    lower = raw.lower()
    en_hits = {term: len(pat.findall(lower)) for term, pat in EN_PATTERNS}
    en_hits = {k: v for k, v in en_hits.items() if v}
    ar_hits = {term: raw.count(term) for term in ARABIC_TERMS if raw.count(term)}
    em_dash = raw.count("\u2014")
    bold = len(BOLD_RE.findall(raw))
    return {
        "banned_en": sum(en_hits.values()),
        "en_hits": en_hits,
        "em_dash": em_dash,
        "bold_labels": bold,
        "arabic_tells": sum(ar_hits.values()),
        "ar_hits": ar_hits,
        "total": sum(en_hits.values()) + em_dash + bold + sum(ar_hits.values()),
    }


FOLIO = [
    "tests/folio/control-R1.txt", "tests/folio/control-R2.txt", "tests/folio/control-R3.txt",
    "tests/folio/skill-R1.txt", "tests/folio/skill-R2.txt", "tests/folio/skill-R3.txt",
]
PAIR = ["tests/BEFORE.md", "tests/AFTER.md"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail on drift from published numbers")
    args = parser.parse_args()

    rows = {p: counters(ROOT / p) for p in PAIR + FOLIO}
    control = [rows[p] for p in FOLIO[:3]]
    skill = [rows[p] for p in FOLIO[3:]]

    mean = lambda xs, k: sum(x[k] for x in xs) / len(xs)
    print("| File | EN terms | Em dash | Bold labels | Arabic tells | Total |")
    print("|---|---:|---:|---:|---:|---:|")
    for p, c in rows.items():
        print(f"| `{p}` | {c['banned_en']} | {c['em_dash']} | {c['bold_labels']} | {c['arabic_tells']} | {c['total']} |")
    print()
    print(f"Control mean total: {mean(control, 'total'):.2f} "
          f"({', '.join(str(c['total']) for c in control)})")
    print(f"Skill mean total: {mean(skill, 'total'):.2f} "
          f"({', '.join(str(c['total']) for c in skill)})")
    print(f"Control means: EN {mean(control, 'banned_en'):.2f}, "
          f"em dash {mean(control, 'em_dash'):.2f}, bold {mean(control, 'bold_labels'):.2f}, "
          f"Arabic {mean(control, 'arabic_tells'):.2f}")

    if args.check:
        expected = {
            "before_positive": rows["tests/BEFORE.md"]["total"] > 0,
            "after_zero": rows["tests/AFTER.md"]["total"] == 0,
            "skill_zero": all(c["total"] == 0 for c in skill),
            "control_totals": [c["total"] for c in control] == [9, 8, 3],
            "control_mean_6.67": round(mean(control, "total"), 2) == 6.67,
            "control_en_mean_3": round(mean(control, "banned_en"), 2) == 3.0,
            "control_emdash_mean_1.67": round(mean(control, "em_dash"), 2) == 1.67,
            "control_bold_mean_1": round(mean(control, "bold_labels"), 2) == 1.0,
            "control_arabic_mean_1": round(mean(control, "arabic_tells"), 2) == 1.0,
        }
        failed = [name for name, ok in expected.items() if not ok]
        if failed:
            print("CHECK FAILED:", ", ".join(failed), file=sys.stderr)
            return 1
        print("CHECK OK: published counts reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
