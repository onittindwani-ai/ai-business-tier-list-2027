"""Rank your own list of business ideas from the scorecard sheet.

Usage:
    python3 tools/score_ideas.py templates/scorecard.csv

Fill the columns idea, repeat, budget, speed, delivery, risk (1 to 5 each).
Rows with an empty idea or empty scores are skipped. The percent and tier
columns in the sheet are only for people who open it in a spreadsheet app;
this tool works them out again itself. Nothing is written back.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiering  # noqa: E402


def read_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            name = (row.get("idea") or "").strip()
            raw = [(row.get(k) or "").strip() for k in tiering.KEYS]
            if not name or not all(raw):
                continue
            scores = [int(v) for v in raw]
            rows.append((name, scores))
    return rows


def ranked(rows):
    items = []
    for name, scores in rows:
        items.append((tiering.points(scores), name, scores))
    items.sort(key=lambda t: (-t[0], t[1]))
    return items


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        rows = read_rows(argv[0])
    except (OSError, ValueError) as exc:
        print("Could not read the sheet: %s" % exc)
        return 2
    if not rows:
        print("No filled rows found. Fill in idea and the five scores first.")
        return 1
    for _, name, scores in ranked(rows):
        print("%s  %5.1f  %s" % (tiering.tier(scores), tiering.percent(scores), name))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
