# How we tier

A tier is a ranking of how good a place a business is to start from, for someone with no special advantage. It is a starting point for your own thinking, not a prediction.

## The five questions

Each business gets a score from 1 to 5 on each question. A higher score is always better for the person starting the business.

| Question | Weight | A score of 1 means | A score of 3 means | A score of 5 means |
| --- | --- | --- | --- | --- |
| 1. Does it pay again without you rebuilding it? (repeat) | 3 | Every payment needs a new build or a new sale | Some repeat work, some new selling | Monthly or repeat work that comes back by itself |
| 2. Is the buyer's budget big enough? (budget) | 2 | Buyers with very small budgets | Buyers who can pay a fair price | Buyers with large budgets |
| 3. How fast to the first paid job? (speed) | 2 | Months of selling and setup | A few weeks | Days to a first paid job |
| 4. How little hiring or heavy delivery does each client need? (delivery) | 2 | Every client needs more people or a lot of hands on work | You do the work yourself but it takes real time | You can serve a client mostly alone |
| 5. How low is the legal or trust risk? (risk) | 3 | A legal or trust problem could end the business | Some rules to check and keep to | Low risk with normal care |

Risk and repeat work get the heaviest weight (3) because a business that can be sued, or that has to be rebuilt for every payment, is hard to fix later. Budget, speed and delivery get a weight of 2.

## The arithmetic

1. Multiply each score by its weight and add them up. The lowest possible total is 12 (all ones) and the highest is 60 (all fives).
2. Subtract 12, divide by 48 and multiply by 100. That gives a percent from 0 to 100.
3. Read the tier from the percent:

| Percent | Tier |
| --- | --- |
| 75 or more | S |
| 65 up to 75 | A |
| 55 up to 65 | B |
| 45 up to 55 | C |
| Below 45 | D |

The same maths is in `tools/tiering.py`, and `python3 tools/tier_idea.py 4 3 3 2 4` does it for you.

## Onit's six, with the arithmetic shown

Onit set the six tiers in the Reel first. The scores below were then written from the reasons he gave for each one, and the maths was checked against his tiers. His tiers stay as he decided them. Where a score was a close call (the receptionist's speed, how many hours custom automations take to deliver, whether software building pays again), the lower reading was used because it matches his stated reason. That means the method follows his judgement here; it did not discover it. His call is a judgement, and a different reader could score these differently.

<!-- BEGIN:arithmetic -->
| Business | Repeat (x3) | Budget (x2) | Speed (x2) | Delivery (x2) | Risk (x3) | Weighted sum | Points of 48 | Percent | Tier from the maths | Onit's tier |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI implementation (the AI makeover) | 5 | 5 | 3 | 3 | 4 | 49 | 37 | 77.1 | S | S |
| Software building | 2 | 5 | 3 | 4 | 5 | 45 | 33 | 68.8 | A | A |
| Full AI automation agency | 5 | 3 | 3 | 1 | 4 | 41 | 29 | 60.4 | B | B |
| AI receptionist | 3 | 2 | 4 | 4 | 3 | 38 | 26 | 54.2 | C | C |
| Custom automations (n8n or Make.com) | 1 | 3 | 5 | 3 | 4 | 37 | 25 | 52.1 | C | C |
| AI cold calling | 3 | 3 | 3 | 4 | 1 | 32 | 20 | 41.7 | D | D |
<!-- END:arithmetic -->

## The working tiers

The other businesses on the list were scored with the same five questions and the same cut offs. They are labelled working tier: a starting ranking from the five questions, change the scores with your own numbers. None of them reaches S on these scores. S is kept for the one business Onit ranks there, and a working business only reaches S if your own numbers are very strong on all five questions.

## Change the scores

Change a score in `data/businesses.json`, run `python3 tools/build_readme.py`, and the tables and counts update. Or open the Claude Code skill and tier your own idea (see the README).
