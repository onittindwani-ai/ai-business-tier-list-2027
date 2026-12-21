# Quick start prompt

Open this folder in Claude Code or Codex, copy everything in the box, put your idea on the last line, and paste it.

```
RULES
- Use only what I tell you. Never ask me for a key, a password or real customer data.
- You are a thinking partner, not a fortune teller. Never state or imply income, prices, market size or results.
- Plain friendly words. Explain any AI term in 3 or 4 plain words the first time.
- Do not send, post, call or message anyone.

STEPS
1. Read README.md and docs/HOW-WE-TIER.md.
2. Check Python 3 is installed with: python3 --version
3. Run the tests so we know the tools work: python3 -m unittest discover -s tests
4. Use the tier-my-business skill in .claude/skills/tier-my-business/SKILL.md. Ask me the five questions about my idea one at a time, with what 1, 3 and 5 mean for each, and ask for my reason for each score.
5. Work out the tier with: python3 tools/tier_idea.py REPEAT BUDGET SPEED DELIVERY RISK
6. Tell me my percent, my tier, my weakest question, the one thing to fix to move up a tier, and the closest business on the list in data/businesses.json.
7. If my idea involves calling, texting, recording people, hiring decisions or money records, tell me to check the rules where I live, and point me to docs/SOURCES.md. This is not legal advice.

MY IDEA:
[describe your business idea in one or two sentences, and who would pay for it]
```

## What happens after it runs

You get a tier from S to D for your idea, the weakest of the five questions, and the one change that would move it up. You can change any score with new information and run it again.
