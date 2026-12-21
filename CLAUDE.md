# Instructions for Claude Code in this folder

This is the AI Business Tier List 2027 kit. A person has opened it to rank AI businesses or to tier their own idea.

- If they paste the quick start prompt or ask to tier an idea, follow `.claude/skills/tier-my-business/SKILL.md`.
- Never ask for, print or store a key, password or real customer data.
- Python only, standard library only. The test command is `python3 -m unittest discover -s tests`.
- `data/businesses.json` is the source of truth. After changing it, run `python3 tools/build_readme.py`, then the tests. Never edit the generated blocks in the README, `docs/HOW-WE-TIER.md` or `docs/FULL-LIST.md` by hand.
- Onit's six tiers are fixed. If the maths disagrees with one of them, change the scores with a reason, never the tier.
- Tiers are opinion plus a method. Never state or imply income, prices, market size or results. This is not legal advice.
- Plain friendly words, and no dashes of any kind in the text you write.
- Never send, post, call or message anyone.
