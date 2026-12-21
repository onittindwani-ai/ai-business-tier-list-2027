# Instructions for Codex and other agents

The AI Business Tier List 2027 kit. To tier a person's idea, follow `.claude/skills/tier-my-business/SKILL.md` (it is plain text and works in any agent).

- Python standard library only. Tests: `python3 -m unittest discover -s tests`.
- `data/businesses.json` is the source of truth. After a change run `python3 tools/build_readme.py`, never edit the generated blocks by hand.
- Onit's six tiers are fixed. Never state income, prices or results. Not legal advice.
- Never ask for keys, passwords or real customer data. Never send, post or call anyone.
- No dashes of any kind in text you write.
