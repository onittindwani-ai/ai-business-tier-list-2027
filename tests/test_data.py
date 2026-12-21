"""Tests for the AI Business Tier List 2027 kit.

Run from the repo folder:
    python3 -m unittest discover -s tests
Standard library only. Nothing here touches the network.
"""
import csv
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_readme  # noqa: E402
import score_ideas  # noqa: E402
import tier_idea  # noqa: E402
import tiering  # noqa: E402

OWNER_TIERS = {
    "ai-cold-calling": "D",
    "ai-receptionist": "C",
    "custom-automations": "C",
    "ai-automation-agency": "B",
    "software-building": "A",
    "ai-implementation": "S",
}
REQUIRED_TEXT = ["name", "what_it_is", "pro", "con", "who_pays", "first_job", "check_before", "risk"]
DASH_CHARS = "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"
TEXT_EXT = (".md", ".json", ".csv", ".py", ".yml", ".txt")


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def load_data():
    return json.loads(read(os.path.join(ROOT, "data", "businesses.json")))


def text_files():
    found = []
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in files:
            path = os.path.join(folder, name)
            if name.endswith(TEXT_EXT) or name in ("LICENSE", ".gitignore"):
                found.append(path)
    return sorted(found)


class DataTest(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.items = self.data["businesses"]

    def test_required_fields_and_ranges(self):
        for b in self.items:
            self.assertIn(b["tier"], "SABCD", b["id"])
            self.assertIn(b["kind"], ("owner", "working"), b["id"])
            for field in REQUIRED_TEXT:
                self.assertTrue(isinstance(b.get(field), str) and b[field].strip(), (b["id"], field))
            self.assertEqual(sorted(b["scores"]), sorted(tiering.KEYS), b["id"])
            for key, value in b["scores"].items():
                self.assertIsInstance(value, int)
                self.assertTrue(1 <= value <= 5, (b["id"], key))

    def test_ids_are_unique(self):
        ids = [b["id"] for b in self.items]
        self.assertEqual(len(ids), len(set(ids)))

    def test_owner_tiers_are_exactly_as_decided(self):
        owner = {b["id"]: b["tier"] for b in self.items if b["kind"] == "owner"}
        self.assertEqual(owner, OWNER_TIERS)

    def test_owner_tiers_match_the_maths(self):
        for b in self.items:
            if b["kind"] == "owner":
                self.assertEqual(tiering.tier(b["scores"]), b["tier"], b["id"])

    def test_at_least_twelve_working_tiers_and_they_match_the_maths(self):
        working = [b for b in self.items if b["kind"] == "working"]
        self.assertGreaterEqual(len(working), 12)
        for b in working:
            self.assertEqual(tiering.tier(b["scores"]), b["tier"], b["id"])

    def test_tiers_are_spread(self):
        tiers = set(b["tier"] for b in self.items if b["kind"] == "working")
        self.assertGreaterEqual(len(tiers), 3)
        self.assertNotIn("S", tiers, "the docs say no working tier reaches S")

    def test_no_cold_emailing_business(self):
        blob = json.dumps(self.items).lower()
        self.assertNotIn("cold email", blob)
        self.assertNotIn("cold emailing", blob)

    def test_scoring_table_in_the_data_matches_the_code(self):
        table = self.data["scoring"]["questions"]
        self.assertEqual([(q["key"], q["weight"]) for q in table], [(k, tiering.WEIGHTS[k]) for k in tiering.KEYS])
        for letter, cutoff in tiering.CUTOFFS:
            self.assertEqual(self.data["scoring"]["cutoffs_percent"][letter], cutoff)


class MathTest(unittest.TestCase):
    def test_extremes(self):
        self.assertEqual(tiering.percent([1] * 5), 0.0)
        self.assertEqual(tiering.percent([5] * 5), 100.0)
        self.assertEqual(tiering.tier([1] * 5), "D")
        self.assertEqual(tiering.tier([5] * 5), "S")

    def test_every_combination_follows_the_cut_offs(self):
        seen = set()
        for combo in itertools.product(range(1, 6), repeat=5):
            p = Fraction(tiering.points(combo) * 100, tiering.SPAN)
            if p >= 75:
                expected = "S"
            elif p >= 65:
                expected = "A"
            elif p >= 55:
                expected = "B"
            elif p >= 45:
                expected = "C"
            else:
                expected = "D"
            self.assertEqual(tiering.tier(combo), expected, combo)
            seen.add(expected)
        self.assertEqual(seen, set("SABCD"))

    def test_bad_scores_are_refused(self):
        for bad in ([1, 2, 3, 4], [0, 1, 1, 1, 1], [1, 1, 1, 1, 6], [1, 1, 1, 1, 2.5], [True, 1, 1, 1, 1]):
            with self.assertRaises(ValueError):
                tiering.tier(bad)

    def test_fix_always_moves_up_at_least_one_tier(self):
        for combo in itertools.product(range(1, 6), repeat=5):
            fix = tiering.fix_to_move_up(combo)
            if tiering.tier(combo) == "S":
                self.assertIsNone(fix)
                continue
            self.assertIsNotNone(fix, combo)
            trial = list(combo)
            for key, old, new in fix["changes"]:
                i = tiering.KEYS.index(key)
                self.assertEqual(trial[i], old)
                self.assertGreater(new, old)
                trial[i] = new
            self.assertLess(tiering.tier_rank(tiering.tier(trial)), tiering.tier_rank(tiering.tier(combo)), combo)
            self.assertEqual(tiering.tier(trial), fix["new_tier"])

    def test_command_line_tool_prints_a_tier(self):
        text = tier_idea.describe([4, 3, 3, 2, 4])
        self.assertIn("Tier: ", text)
        self.assertIn("Weakest question", text)
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "tier_idea.py"), "5", "5", "3", "3", "4"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Tier: S", result.stdout)
        bad = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "tier_idea.py"), "9", "1", "1", "1", "1"],
                             capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)


class DocsTest(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.counts = build_readme.counts(self.data)
        self.readme = read(os.path.join(ROOT, "README.md"))

    def test_readme_counts_equal_data_counts(self):
        m = re.search(r"\*\*(\d+) AI businesses ranked", self.readme)
        self.assertIsNotNone(m)
        self.assertEqual(int(m.group(1)), len(self.data["businesses"]))
        m = re.search(r"made of (\d+) ranked by Onit in the Reel and (\d+) working tiers", self.readme)
        self.assertIsNotNone(m)
        self.assertEqual(int(m.group(1)), self.counts["owner"])
        self.assertEqual(int(m.group(2)), self.counts["working"])
        self.assertIn("%d templates" % self.counts["templates"], self.readme)
        self.assertEqual(self.counts["templates"], 3)
        self.assertEqual(self.counts["skills"], 1)
        rows = [l for l in self.readme.splitlines() if l.startswith("| ") and l.split(" | ")[0] in ("| S", "| A", "| B", "| C", "| D")]
        self.assertEqual(len(rows), len(self.data["businesses"]))

    def test_full_list_has_a_card_per_business_and_the_working_label(self):
        full = read(os.path.join(ROOT, "docs", "FULL-LIST.md"))
        self.assertEqual(len(re.findall(r"^### ", full, re.M)), len(self.data["businesses"]))
        label = self.data["labels"]["working"]
        self.assertEqual(full.lower().count(label.lower()), self.counts["working"])
        self.assertIn(label, self.readme)

    def test_generated_docs_are_up_to_date(self):
        self.assertEqual(build_readme.stale(), [])

    def test_second_run_changes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = os.path.join(tmp, "kit")
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            script = os.path.join(copy, "tools", "build_readme.py")
            first = subprocess.run([sys.executable, script], capture_output=True, text=True)
            second = subprocess.run([sys.executable, script], capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertIn("nothing changed", second.stdout)

    def test_skill_has_frontmatter(self):
        path = os.path.join(ROOT, ".claude", "skills", "tier-my-business", "SKILL.md")
        text = read(path)
        m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), "tier-my-business")
        self.assertGreater(len(m.group(2)), 40)

    def test_templates_are_real(self):
        plan = read(os.path.join(ROOT, "templates", "first-30-days-ai-implementation.md"))
        for week in ("Week 1", "Week 2", "Week 3", "Week 4"):
            self.assertIn(week, plan)
        calls = read(os.path.join(ROOT, "templates", "discovery-call-questions.md"))
        self.assertEqual(len(re.findall(r"^\d+\. ", calls, re.M)), 10)
        with open(os.path.join(ROOT, "templates", "scorecard.csv"), newline="", encoding="utf-8") as handle:
            header = next(csv.reader(handle))
        self.assertEqual(header, ["idea"] + tiering.KEYS + ["percent", "tier"])

    def test_score_ideas_ranks_a_sheet(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sheet.csv")
            with open(path, "w", newline="", encoding="utf-8") as handle:
                handle.write("idea,repeat,budget,speed,delivery,risk,percent,tier\n")
                handle.write("Low one,1,1,1,1,1,,\n")
                handle.write("High one,5,5,5,5,5,,\n")
                handle.write(",,,,,,,\n")
                handle.write("Half filled,3,3,,,,,\n")
            rows = score_ideas.read_rows(path)
            self.assertEqual([r[0] for r in rows], ["Low one", "High one"])
            order = score_ideas.ranked(rows)
            self.assertEqual(order[0][1], "High one")
            self.assertEqual(tiering.tier(order[0][2]), "S")

    def test_the_fcc_source_is_recorded_with_its_date(self):
        sources = read(os.path.join(ROOT, "docs", "SOURCES.md"))
        for needle in ("FCC 24-17", "CG Docket No. 23-362", "February 8, 2024", "2026-12-21", "$500", "$1,500", "primary"):
            self.assertIn(needle, sources)


class HygieneTest(unittest.TestCase):
    def test_no_dash_characters_anywhere(self):
        for path in text_files():
            text = read(path)
            for ch in DASH_CHARS:
                self.assertNotIn(ch, text, "%s has U+%04X" % (os.path.relpath(path, ROOT), ord(ch)))

    def test_no_dashes_in_prose(self):
        """Plain hyphens are for file names, code and ids only, not for words."""
        for path in text_files():
            if not path.endswith(".md"):
                continue
            text = read(path)
            text = re.sub(r"```.*?```", " ", text, flags=re.S)
            text = re.sub(r"`[^`]*`", " ", text)
            text = re.sub(r"https?://\S+", " ", text)
            text = re.sub(r"\S+\.(?:md|py|csv|json|yml)\b", " ", text)
            text = re.sub(r"\S*/\S*", " ", text)
            text = re.sub(r"^---$.*?^---$", " ", text, flags=re.S | re.M)
            text = re.sub(r"^\| ?[-| ]+\|?$", " ", text, flags=re.M)
            for line in text.splitlines():
                self.assertIsNone(re.search(r"[A-Za-z]-\w|\w-[A-Za-z]|\s-\s|\s--+\s", line), "%s: %s" % (os.path.relpath(path, ROOT), line))

    def test_nothing_private_in_the_repo(self):
        bad = ["drive" + ".google", "docs" + ".google", "no" + "tion", "/Us" + "ers/", r"\bsk-"]
        me = os.path.abspath(__file__)
        for path in text_files():
            if os.path.abspath(path) == me:
                continue
            text = read(path)
            for pattern in bad:
                self.assertIsNone(re.search(pattern, text, re.I), "%s matches %s" % (os.path.relpath(path, ROOT), pattern))
            if ".github" not in path:
                self.assertNotIn("@", text, os.path.relpath(path, ROOT))

    def test_only_allowed_links(self):
        repo_home = re.compile(r"^https://github\.com/onittindwani-ai/[a-z0-9-]+$")
        booking = "https://cal.com/team/oryn-ai/audit"
        source_hosts = ("https://docs.fcc.gov/", "https://www.law.cornell.edu/", "https://www.fcc.gov/")
        for path in text_files():
            rel = os.path.relpath(path, ROOT)
            if rel == os.path.join("tests", "test_data.py"):
                continue
            for url in re.findall(r"https?://[^\s)>\]\"']+", read(path)):
                url = url.rstrip(".,;:")
                ok = bool(repo_home.match(url)) or url == booking
                if rel == os.path.join("docs", "SOURCES.md") and url.startswith(source_hosts):
                    ok = True
                self.assertTrue(ok, "%s has link %s" % (rel, url))


if __name__ == "__main__":
    unittest.main()
