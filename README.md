# AI Business Tier List 2027

<!-- BEGIN:counts -->
**20 AI businesses ranked from S to D** (1 in S, 3 in A, 5 in B, 8 in C, 3 in D), made of 6 ranked by Onit in the Reel and 14 working tiers from the same logic.

You also get 1 Claude Code skill that tiers your own idea, 3 templates (a 30 day plan, a 10 question call list and a scorecard sheet), and a 5 question scoring method with the arithmetic shown.
<!-- END:counts -->

Every business has the good part first, then the catch, because the catch is what decides whether you should start it. Nothing here is a promise of income, and nothing here is legal advice.

Words used in this repo, in plain English: an AI agent is software that does a job for you. Claude Code and Codex are AI coding assistants: you type what you want in plain words and they write and run the files for you. A tier is a rank from S (best place to start) to D (hardest place to start).

## 60 second quick start

1. Open this folder in Claude Code or Codex.
2. Paste the prompt from `QUICK-START-PROMPT.md` and add your own idea at the end. It sets the folder up, asks you five questions about your idea and tiers it.
3. No AI assistant? Run this in a terminal (it needs only Python 3.9 or newer and nothing else installed): `python3 tools/tier_idea.py 4 3 3 2 4`. The five numbers are your scores from 1 to 5 for the five questions in `docs/HOW-WE-TIER.md`.

## The full ranked list

Onit's tiers for the first six come from the Reel and are fixed. Rows marked Working tier are a working tier: a starting ranking from the five questions, change the scores with your own numbers.

<!-- BEGIN:table -->
| Tier | Business | The good part | The catch | Kind |
| --- | --- | --- | --- | --- |
| S | AI implementation (the AI makeover) | It is what Onit's team does now for 8 figure companies (8 figure means yearly revenue in the tens of millions of dollars). They have the budget and the repeat work. | Trust comes one job at a time, which makes the next job easier to sell. | Onit's tier |
| A | Software building | Companies overpaying for software that does not fit will pay for something made for them, and AI coding tools like Claude Code or Codex (assistants that write software from plain instructions) make building very fast. | Every project starts from zero. | Onit's tier |
| A | AI workshops and team training | You teach it yourself, so there is little to build or hire for, and a company can book a new team. | A workshop is a one time event, so the income stops unless you turn it into a repeat program. | Working tier |
| A | AI back office document processing | The paperwork keeps arriving every month, and companies already pay people to do it by hand. | Setup means connecting to private company systems, and mistakes in money or legal documents are costly. | Working tier |
| B | Full AI automation agency | It sells those automations monthly, so the income repeats. | You need to hire developers, sell and deliver for every client. | Onit's tier |
| B | AI appointment reminders and no show recovery | Missed appointments cost a business money, and the fix is easy to understand. | Each business is small, so you need many, and you must check the texting rules before you send anything (start with docs/SOURCES.md). | Working tier |
| B | AI content repurposing for businesses | A company that already makes content needs posts every week, so a monthly plan fits. | Marketing budgets are often small and many people sell this, so it is hard to charge well. | Working tier |
| B | AI proposal and quote writing for contractors | Contractors often dislike writing quotes, and sending one fast is easy to see the value of. | Contractors are busy and often have small budgets, and prices change job by job, so a person must check every number. | Working tier |
| B | AI customer support agents | Support never stops, so a company keeps paying for it every month. | A wrong answer goes straight to a customer, so you need a careful handoff to a person and regular checking. | Working tier |
| C | AI receptionist | It answers a shop's phone, and owners get the value instantly. | Small shops mean low budget clients. | Onit's tier |
| C | Custom automations (n8n or Make.com) | They are quick to build, and a company can see the result fast. | You sell hours, so when the build ends the income ends. | Onit's tier |
| C | AI ad creative | Ads need fresh versions all the time, and testing more versions is something marketers already want. | Ad platforms and customers react badly to fake looking or misleading ads, and results depend on the client's offer, not on your files. | Working tier |
| C | AI chatbots on a company website | It is quick to set up, and the company can watch it work on their own site. | Many tools do this for free or very cheaply, so companies pay little and leave easily. | Working tier |
| C | AI review requests and reputation replies | It is easy to explain and quick to set up, and local businesses care about their reviews. | Local businesses spend little, and replies must sound like the owner or customers notice. | Working tier |
| C | AI bookkeeping prep | The work comes back every month and never stops. | Money records must be right, and accountants often want to do this part themselves, so trust is slow to win. | Working tier |
| C | AI voice agents for lead qualification | A fast answer to a new enquiry helps a company keep people who just asked. | It has to connect to the company's sales tools and process, so setup is slower, and you must check the call rules. | Working tier |
| C | Lead databases and enrichment | Companies always need leads, and a list is simple to explain and quick to deliver. | You must check where each contact comes from and how you are allowed to use it, and most clients want a one time list. | Working tier |
| D | AI cold calling | An AI phones strangers for clients, and you only set it up once. | The FCC treats AI voices like robocalls, and people can sue for up to $1,500 a call. | Onit's tier |
| D | AI SEO content | Good content can keep working in search over time, and companies understand why they want visitors. | Results take a long time, search engines can change how they treat pages, and you cannot promise a ranking. | Working tier |
| D | AI hiring screens | Companies that hire a lot spend hours reading applications, so saving that time is easy to explain. | Decisions about who gets a job affect real people, and one unfair result can hurt a person and the company, so you must check the rules where you and your client are. | Working tier |
<!-- END:table -->

The same list with more detail for each business (who pays, the first job you could sell, what to check before you start, and the one honest risk) is in `docs/FULL-LIST.md`.

## How the tiers work

Each business gets five scores from 1 to 5 on five questions: does it pay again without you rebuilding it, is the buyer's budget big enough, how fast is the first paid job, how little hiring or heavy delivery does each client need, and how low is the legal or trust risk. The scores are weighted and turned into a percent, and the percent gives the tier. The weights, the cut offs and the arithmetic for Onit's six are in `docs/HOW-WE-TIER.md`.

## Tier your own idea with the skill

The folder holds a Claude Code skill called `tier-my-business` in `.claude/skills/tier-my-business/`. Open the folder in Claude Code and say: tier my business idea. It asks you the five questions one at a time, scores them with the same tool as above, tiers the idea, and tells you the one thing to fix to move up a tier. For a spreadsheet version, fill in `templates/scorecard.csv` and run `python3 tools/score_ideas.py templates/scorecard.csv`.

## What is inside

| Path | What it is |
| --- | --- |
| `data/businesses.json` | The single source of truth: every business, its tier, reasons and scores |
| `docs/FULL-LIST.md` | One card per business, generated from the data |
| `docs/HOW-WE-TIER.md` | The five questions, the weights, the cut offs and the arithmetic |
| `docs/HONEST-LIMITS.md` | What this list is and is not |
| `docs/SOURCES.md` | The one hard fact (FCC and phone call rules) with the pages it comes from and the date checked |
| `.claude/skills/tier-my-business/` | The Claude Code skill |
| `QUICK-START-PROMPT.md` | The paste in prompt for Claude Code or Codex |
| `templates/` | A 30 day plan for an AI implementation business, a 10 question discovery call list, and a scorecard sheet |
| `tools/` | Small Python scripts: scoring, tier one idea, rank a sheet, rebuild the docs |
| `tests/` | Tests that check the data, the maths and that no count in the docs has drifted |

Run the tests with `python3 -m unittest discover -s tests`. If you change the data, run `python3 tools/build_readme.py` first so the tables and counts update.

## Honest limits

- The tiers are opinion plus a scoring method. They are not predictions, and no number here says what you will earn.
- You change the scores with your own numbers. A different buyer, country or skill set can move a business up or down.
- This is not legal advice. Before any calling or texting business, check the FCC rules and your state rules (see `docs/SOURCES.md`). Before any hiring, money or health related business, check the rules where you and your client are.
- Onit's team sells AI implementation, the business ranked S. Read that rank knowing that.
- This kit is independent. It is not made or endorsed by any AI company, tool or phone carrier named in it.

## Who made this

Made by Onit Tindwani at Sendora AI LLC, which runs the brand Oryn AI (private AI installs for business owners). The team has built 55+ AI deployments across 11 industries. That is the team's track record, not Oryn alone, and no client names are shared here. If you want help putting AI to work inside your own company, you can book a call: https://cal.com/team/oryn-ai/audit

## Licence

MIT, copyright Onit Tindwani. See `LICENSE`. Version history is in `CHANGELOG.md`.
