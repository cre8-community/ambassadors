# CRE8 Ambassadors

[中文說明](README.zh.md)

Everything you need to post about CRE8 in your own voice, with the facts right.

| Skill | What it does | Who needs it |
|---|---|---|
| **cre8-facts** | Gives your AI the current product facts and checks your draft | Everyone |
| **cre8-voice** | Learns from your past posts and builds you a personal CRE8 writing skill | Only if you do not have a writing skill yet |

Prefer to read? Start with the [handbook](skills/cre8-facts/handbook.md) and the [facts](skills/cre8-facts/facts.md).

## Install

Ask your AI agent:

> Install the cre8-facts skill from https://github.com/cre8-community/ambassadors. Read it first and tell me what it does. Once it is installed, help me get started.

Or copy the folder yourself:

```
git clone https://github.com/cre8-community/ambassadors
mkdir -p ~/.claude/skills
cp -R ambassadors/skills/cre8-facts ~/.claude/skills/
cp -R ambassadors/skills/cre8-voice ~/.claude/skills/   # optional
```

**Using ChatGPT or another chat app?** Upload `facts.md` and `handbook.md` (or the `.zh.md` versions) to your project and ask it to use only those for CRE8 claims. The automatic check may not run there.

## Use

First time? Say "**start CRE8**". It asks one question at a time and takes you to your first post. After that, just say:

- "Write a CRE8 post about AI chips" (your own writing skill keeps its style)
- "Check my CRE8 post"
- "Build my CRE8 writing skill"

Your past posts and your personal skill stay on your computer.

## Found something wrong?

Open an issue. Our only websites are cre8.finance and app.cre8.finance.
