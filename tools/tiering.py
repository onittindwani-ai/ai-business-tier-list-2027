"""The five question scoring method, in one small file (standard library only).

Each business gets five scores from 1 to 5. Higher is always better for
someone who wants to start that business.

Usage (from the repo folder):
    python3 -c "import sys; sys.path.insert(0, 'tools'); import tiering; print(tiering.tier([3, 3, 3, 4, 1]))"

What it does: turns five scores into a percent from 0 to 100 and a tier from
S to D, using the weights and cut offs written below. docs/HOW-WE-TIER.md
explains the same numbers in plain words.
"""

# (key, the question in plain words, weight)
QUESTIONS = [
    ("repeat", "Does it pay again without you rebuilding it?", 3),
    ("budget", "Is the buyer's budget big enough?", 2),
    ("speed", "How fast can you reach the first paid job?", 2),
    ("delivery", "How little hiring or heavy delivery does each client need?", 2),
    ("risk", "How low is the legal or trust risk?", 3),
]

KEYS = [q[0] for q in QUESTIONS]
WEIGHTS = {q[0]: q[2] for q in QUESTIONS}
MIN_POINTS = sum(WEIGHTS.values())          # every score at 1
MAX_POINTS = 5 * MIN_POINTS                 # every score at 5
SPAN = MAX_POINTS - MIN_POINTS              # 48

# Percent cut offs, highest first. Below the last one is D.
CUTOFFS = [("S", 75), ("A", 65), ("B", 55), ("C", 45)]
ORDER = ["S", "A", "B", "C", "D"]


def as_list(scores):
    """Accept a dict with the five keys or a list of five numbers."""
    if isinstance(scores, dict):
        values = [scores[k] for k in KEYS]
    else:
        values = list(scores)
    if len(values) != len(KEYS):
        raise ValueError("need exactly five scores")
    for v in values:
        if not isinstance(v, int) or isinstance(v, bool) or v < 1 or v > 5:
            raise ValueError("every score must be a whole number from 1 to 5")
    return values


def weighted_sum(scores):
    values = as_list(scores)
    return sum(WEIGHTS[k] * v for k, v in zip(KEYS, values))


def points(scores):
    """Weighted sum minus the minimum, so 0 is the worst and 48 the best."""
    return weighted_sum(scores) - MIN_POINTS


def percent(scores):
    return round(points(scores) * 100 / SPAN, 1)


def tier(scores):
    """Tier letter. Uses whole number maths so a score on a cut off is exact."""
    p100 = points(scores) * 100
    for letter, cutoff in CUTOFFS:
        if p100 >= cutoff * SPAN:
            return letter
    return "D"


def tier_rank(letter):
    return ORDER.index(letter)


def fix_to_move_up(scores):
    """The smallest change that moves the idea up one tier.

    Returns None for an S tier idea. Otherwise a dict:
    {"changes": [(key, from_score, to_score), ...], "new_tier": "B"}
    It prefers one question, and among equal choices the one scored lowest today.
    If one question alone cannot do it, it raises the
    heaviest questions that still have room, one point at a time.
    """
    values = as_list(scores)
    start = tier(values)
    if start == "S":
        return None
    target_rank = tier_rank(start) - 1

    best = None
    for i, key in enumerate(KEYS):
        for new in range(values[i] + 1, 6):
            trial = list(values)
            trial[i] = new
            if tier_rank(tier(trial)) <= target_rank:
                cand = (new - values[i], values[i], -WEIGHTS[key], i, new)
                if best is None or cand < best:
                    best = cand
                break
    if best is not None:
        _, _, _, i, new = best
        trial = list(values)
        trial[i] = new
        return {"changes": [(KEYS[i], values[i], new)], "new_tier": tier(trial)}

    trial = list(values)
    changes = []
    while tier_rank(tier(trial)) > target_rank:
        room = [(-WEIGHTS[KEYS[i]], trial[i], i) for i in range(5) if trial[i] < 5]
        if not room:
            break
        _, _, i = min(room)
        before = trial[i]
        trial[i] += 1
        if changes and changes[-1][0] == KEYS[i]:
            changes[-1] = (KEYS[i], changes[-1][1], trial[i])
        else:
            changes.append((KEYS[i], before, trial[i]))
    return {"changes": changes, "new_tier": tier(trial)}
