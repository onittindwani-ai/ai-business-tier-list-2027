"""Build the generated parts of the docs from data/businesses.json.

Usage:
    python3 tools/build_readme.py          write the generated parts
    python3 tools/build_readme.py --check  change nothing, exit 1 if a file is stale

It fills the blocks between <!-- BEGIN:name --> and <!-- END:name --> in
README.md and docs/HOW-WE-TIER.md, and writes docs/FULL-LIST.md in full.
Running it twice in a row changes nothing the second time. Standard library only.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import tiering  # noqa: E402

TIER_ORDER = tiering.ORDER


def load(root=ROOT):
    with open(os.path.join(root, "data", "businesses.json"), encoding="utf-8") as handle:
        return json.load(handle)


def counts(data, root=ROOT):
    items = data["businesses"]
    owner = [b for b in items if b["kind"] == "owner"]
    working = [b for b in items if b["kind"] == "working"]
    by_tier = dict((t, 0) for t in TIER_ORDER)
    for b in items:
        by_tier[b["tier"]] += 1
    tdir = os.path.join(root, "templates")
    templates = sorted(f for f in os.listdir(tdir) if not f.startswith(".")) if os.path.isdir(tdir) else []
    skills_dir = os.path.join(root, ".claude", "skills")
    skills = sorted(d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d))) if os.path.isdir(skills_dir) else []
    return {
        "total": len(items),
        "owner": len(owner),
        "working": len(working),
        "by_tier": by_tier,
        "templates": len(templates),
        "skills": len(skills),
        "questions": len(tiering.QUESTIONS),
    }


def sort_key(b):
    return (TIER_ORDER.index(b["tier"]), 0 if b["kind"] == "owner" else 1, -tiering.points(b["scores"]), b["name"])


def counts_block(c):
    tiers = ", ".join("%d in %s" % (c["by_tier"][t], t) for t in TIER_ORDER if c["by_tier"][t])
    return (
        "**%d AI businesses ranked from S to D** (%s), made of %d ranked by Onit in the Reel "
        "and %d working tiers from the same logic.\n\n"
        "You also get %d Claude Code skill that tiers your own idea, %d templates "
        "(a 30 day plan, a 10 question call list and a scorecard sheet), and a %d question scoring "
        "method with the arithmetic shown."
        % (c["total"], tiers, c["owner"], c["working"], c["skills"], c["templates"], c["questions"])
    )


def table_block(data):
    rows = ["| Tier | Business | The good part | The catch | Kind |", "| --- | --- | --- | --- | --- |"]
    for b in sorted(data["businesses"], key=sort_key):
        kind = "Onit's tier" if b["kind"] == "owner" else "Working tier"
        rows.append("| %s | %s | %s | %s | %s |" % (b["tier"], b["name"], b["pro"], b["con"], kind))
    return "\n".join(rows)


def arithmetic_block(data):
    head = ["| Business | Repeat (x3) | Budget (x2) | Speed (x2) | Delivery (x2) | Risk (x3) | Weighted sum | Points of 48 | Percent | Tier from the maths | Onit's tier |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for b in sorted([x for x in data["businesses"] if x["kind"] == "owner"], key=sort_key):
        s = b["scores"]
        vals = [s[k] for k in tiering.KEYS]
        head.append(
            "| %s | %d | %d | %d | %d | %d | %d | %d | %s | %s | %s |"
            % (b["name"], vals[0], vals[1], vals[2], vals[3], vals[4],
               tiering.weighted_sum(vals), tiering.points(vals), tiering.percent(vals),
               tiering.tier(vals), b["tier"])
        )
    return "\n".join(head)


def full_list(data):
    out = ["# The full list, one card per business", "",
           "This file is generated from data/businesses.json by tools/build_readme.py. "
           "Do not edit it by hand; edit the data and run the script.", ""]
    for t in TIER_ORDER:
        group = sorted([b for b in data["businesses"] if b["tier"] == t], key=sort_key)
        if not group:
            continue
        out.append("## %s tier" % t)
        out.append("")
        for b in group:
            s = [b["scores"][k] for k in tiering.KEYS]
            if b["kind"] == "owner":
                label = "Onit's tier from the Reel."
            else:
                label = ("Working tier: a starting ranking from the five questions, "
                         "change the scores with your own numbers.")
            out.append("### %s (%s tier)" % (b["name"], b["tier"]))
            out.append("")
            out.append("*%s*" % label)
            out.append("")
            out.append("What it is: %s" % b["what_it_is"])
            out.append("")
            out.append("- The good part: %s" % b["pro"])
            out.append("- The catch: %s" % b["con"])
            out.append("- Who pays: %s" % b["who_pays"])
            out.append("- The first job you could sell: %s" % b["first_job"])
            out.append("- What to check before you start: %s" % b["check_before"])
            out.append("- The one honest risk: %s" % b["risk"])
            out.append("- Scores (repeat, budget, speed, delivery, risk): %s, which is %s percent" % (", ".join(str(v) for v in s), tiering.percent(s)))
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def replace_block(text, name, new):
    pattern = re.compile(r"(<!-- BEGIN:%s -->\n).*?(\n<!-- END:%s -->)" % (re.escape(name), re.escape(name)), re.DOTALL)
    if not pattern.search(text):
        raise SystemExit("marker %s not found" % name)
    return pattern.sub(lambda m: m.group(1) + new + m.group(2), text, count=1)


def plan(root=ROOT):
    """Return {path: new_text} for every generated file."""
    data = load(root)
    c = counts(data, root)
    result = {}
    readme_path = os.path.join(root, "README.md")
    with open(readme_path, encoding="utf-8") as handle:
        readme = handle.read()
    readme = replace_block(readme, "counts", counts_block(c))
    readme = replace_block(readme, "table", table_block(data))
    result[readme_path] = readme
    how_path = os.path.join(root, "docs", "HOW-WE-TIER.md")
    with open(how_path, encoding="utf-8") as handle:
        how = handle.read()
    how = replace_block(how, "arithmetic", arithmetic_block(data))
    result[how_path] = how
    result[os.path.join(root, "docs", "FULL-LIST.md")] = full_list(data)
    return result


def stale(root=ROOT):
    changed = []
    for path, text in plan(root).items():
        current = None
        if os.path.exists(path):
            with open(path, encoding="utf-8") as handle:
                current = handle.read()
        if current != text:
            changed.append(path)
    return changed


def main(argv):
    check = "--check" in argv
    if check:
        changed = stale()
        for path in changed:
            print("stale: %s" % os.path.relpath(path, ROOT))
        print("OK, nothing to change" if not changed else "run tools/build_readme.py")
        return 1 if changed else 0
    changed = stale()
    for path, text in plan().items():
        if path in changed:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
    for path in changed:
        print("updated: %s" % os.path.relpath(path, ROOT))
    if not changed:
        print("nothing changed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
