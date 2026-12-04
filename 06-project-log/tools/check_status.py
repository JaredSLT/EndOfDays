#!/usr/bin/env python3
"""Home and both volume indexes must name every chapter and show its readiness.json rating.

Prints status-matches-json and exits 0 only when that holds. A chapter's own row
(the line whose link text starts with the chapter name) must carry that chapter's rating.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ROWS = json.load(open(os.path.join(ROOT, "06-project-log/tools/readiness.json"), encoding="utf-8"))
FILES = (
    "Home.md",
    "01-prep-volume/_index.md",
    "02-crisis-volume/_index.md",
)


def name_ok(text, ch):
    return re.search(rf"(?<!\w){re.escape(ch)}(?!\d)", text) is not None


def own_lines(text, ch):
    pat = re.compile(rf"\[{re.escape(ch)} —")
    return [ln for ln in text.splitlines() if pat.search(ln)]


def main():
    bad = []
    texts = {rel: open(os.path.join(ROOT, rel), encoding="utf-8").read() for rel in FILES}
    for rel, text in texts.items():
        for row in ROWS:
            ch, rating = row["ch"], row["rating"]
            if not name_ok(text, ch):
                bad.append(f"{rel}: missing chapter name {ch}")
                continue
            if rating not in text:
                bad.append(f"{rel}: missing rating {rating} for {ch}")
            own = rel == "Home.md" or (ch.startswith("Prep") and rel.startswith("01-")) or (
                ch.startswith("Crisis") and rel.startswith("02-")
            )
            if not own:
                continue
            lines = own_lines(text, ch)
            if len(lines) != 1 or rating not in lines[0]:
                bad.append(f"{rel}: {ch} row does not show {rating}")
    if bad:
        print("\n".join(bad), file=sys.stderr)
        return 1
    print("status-matches-json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
