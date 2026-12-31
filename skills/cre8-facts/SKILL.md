---
name: cre8-facts
description: Official CRE8 product facts and a fact check for posts. Use before writing anything about CRE8 (cre8.finance), and to check a finished draft that mentions CRE8, bStock portfolios on CRE8, its fees, testnet, waitlist or token. Works alongside any other writing skill. Triggers include "write about CRE8", "check my CRE8 post", 寫 CRE8, 幫我檢查 CRE8 這篇.
---

# CRE8 Facts

This skill supplies facts and checks them. It does not decide how anyone writes. The people using it are independent creators, not the CRE8 team, so never write as if they speak for CRE8. If the person has their own writing skill, that skill keeps control of voice, structure and format.

Reply in the language the person uses. Never post for them.

## 1. Load the facts

Fetch the current versions:

- https://raw.githubusercontent.com/cre8-community/ambassadors/main/skills/cre8-facts/facts.md
- https://raw.githubusercontent.com/cre8-community/ambassadors/main/skills/cre8-facts/handbook.md

For Chinese posts, read `handbook.zh.md` and `facts.zh.md` from the same place for wording. facts.md wins if they differ, and the check always uses facts.md.

If that fails, use `facts.md` and `handbook.md` in this folder and mention the "Last checked" date. If facts.md has an "Under review" note, do not write about the topics it names.

For a portfolio's APY, read today's figure and its as-of date from https://cre8.finance/llms.txt. If you cannot read it, leave the figure out.

For bStock market data, use https://cre8.finance/data/bstock and give its date.

What is open to users changes. Do not say a feature is live, or that real money can be used, unless facts.md says so today.

A product claim that is not in facts.md does not go in the post. Say it is missing. Do not fill the gap from memory or another website.

## 2. First use only: ask one question

"Do you already have a skill or prompt you write posts with?"

- **Yes:** use it. Give it the facts that matter for this post and the handbook's "Say this, not that" table, let it write, then run step 3.
- **No:** offer the `cre8-voice` skill, which builds one from their past posts. It is optional. If they say no, write plainly and move on.

Do not ask again once they have answered.

## 3. Check the draft

Save the draft to a file and run:

```
python3 scripts/check.py draft.txt --facts facts.md --sourced "29%,$32B"
```

- `--sourced` lists market and APY numbers that have a source and a date.
- Fix every ERROR. For each REVIEW, read the sentence and decide.

The script cannot judge meaning, so also get a fresh read. If you can start a subagent, give it only the draft, facts.md and the "Say this, not that" table, and ask which claims are wrong, unsupported or misleading. Otherwise, match each product claim to its row in facts.md yourself.

Without Python, go through "Say this, not that" line by line, and tell the person the automatic check did not run.

## 4. Report

List only factual errors and handbook limits. Quote the words and give the smallest fix that keeps their style. If nothing is wrong, say so in one line.

Below the post, list market numbers with source and date. Images are the person's choice; the handbook has the limits.

If the draft reads like AI, for example stock phrases, no opinion and no personal detail, say so once in one line. Ask for one real detail or opinion to add, and offer `cre8-voice`. Do not rewrite it unless they ask.

## When two things conflict

Facts > handbook limits > the person's voice > a catchier line.
