---
name: cre8-voice
description: Build a personal writing skill for someone who posts about CRE8, learned from their own past X posts. Optional companion to cre8-facts. Use when someone says "learn my voice", "build my CRE8 writing skill", 學我的風格, 幫我做一個寫 CRE8 的 skill. Not needed if they already have a writing skill.
---

# CRE8 Voice

Make the person a small writing skill of their own, called `my-cre8-post`. It holds their voice. Product facts stay in `cre8-facts`, so their skill never goes out of date.

Reply in the language the person uses.

## Before you start

If they already have a writing skill and like how it sounds, stop. Tell them `cre8-facts` works with it and there is nothing to build. If they say their posts sound like AI, carry on: this skill can rebuild the voice from the posts they wrote themselves.

If `cre8-facts` is not installed, ask them to install it first.

## How to guide them

Talk like a friend, one short question at a time.

1. **Get the posts.** Ask: "Want me to read your X profile with the browser extension, or would you rather paste a few posts you like?" Recommend the extension, because it is less work for them.
2. **Pick.** Ask which ones they wrote themselves and which sound most like them.
3. **Avoid.** Ask if there are words or topics they would never use.

Skip anything they have already answered. After question 2, show what you noticed in a few lines and ask if it is right before writing anything.

## Steps

1. **Collect posts and find the voice.** Follow `references/voice-guide.md`.
2. **Try it.** Write one short post on an everyday topic. Ask which words they would never say. Fix it until they are happy.
3. **Show the finished skill and ask before saving.** Fill in `references/my-skill-template.md`. Save it to the skills folder their agent uses, for example `~/.claude/skills/my-cre8-post/SKILL.md`. If a file is already there, show what would change first.
4. **Test it once.** Write one CRE8 post with the new skill, then run the `cre8-facts` check on it.

## It is done when

- they say it sounds like them, and
- they change two sentences or fewer in the test post, and
- the `cre8-facts` check reports no errors.

## Limits

- Learn only the voice of the person you are talking to. Do not build a skill that imitates someone else.
- Leave out price calls, promises and hype about returns, even if their old posts have them. Keep the rhythm.
- Their posts and their skill stay on their computer. Do not send them to the CRE8 team.
