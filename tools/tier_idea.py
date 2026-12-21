"""Tier one business idea from five scores.

Usage:
    python3 tools/tier_idea.py REPEAT BUDGET SPEED DELIVERY RISK
    python3 tools/tier_idea.py 4 3 3 2 4

Each score is a whole number from 1 to 5 (higher is better for you).
Prints the percent, the tier, the weakest question and the one change that
moves the idea up a tier. Nothing is saved and nothing is sent anywhere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiering  # noqa: E402


def describe(scores):
    values = tiering.as_list(scores)
    lines = []
    lines.append("Percent: %s of 100" % tiering.percent(values))
    lines.append("Tier: %s" % tiering.tier(values))
    weakest = min(range(5), key=lambda i: (values[i], -tiering.WEIGHTS[tiering.KEYS[i]]))
    question = tiering.QUESTIONS[weakest][1]
    lines.append("Weakest question: %s (score %d)" % (question, values[weakest]))
    fix = tiering.fix_to_move_up(values)
    if fix is None:
        lines.append("Already S tier. Nothing to move up to. Check the scores are honest.")
    else:
        parts = []
        for key, old, new in fix["changes"]:
            q = dict((k, text) for k, text, _ in tiering.QUESTIONS)[key]
            parts.append("raise '%s' from %d to %d" % (q, old, new))
        lines.append("To move up to %s: %s." % (fix["new_tier"], "; and ".join(parts)))
    return "\n".join(lines)


def main(argv):
    if len(argv) != 5:
        print(__doc__)
        return 2
    try:
        scores = [int(a) for a in argv]
        print(describe(scores))
    except ValueError as exc:
        print("Problem with the scores: %s" % exc)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
