#!/usr/bin/env python3
"""Clean a set of X posts and print simple counts.

Input: tweets.js from an X archive, or a text file with posts separated by ---
Runs locally. Nothing is uploaded.
"""
import argparse
import json
import re
import statistics
import sys
from collections import Counter
from datetime import datetime

EMOJI = re.compile("[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF\u2600-\u27BF]")
CJK = re.compile("[\u3400-\u9fff]")
URL = re.compile(r"https?://\S+")
# Stock phrases and layouts common in AI drafts. A hint, never proof.
STOCK = [
    r"不(只|僅|仅)?是.{1,25}(而是|更是)", r"在這個.{0,12}時代|在这个.{0,12}时代", r"值得(注意|關注|关注)的是",
    r"總的來說|总的来说|綜上所述|综上所述", r"讓我們(一起)?|让我们(一起)?", r"賦能|赋能|顛覆|颠覆|全新篇章",
    r"\bnot (just|only|merely)\b.{1,60}\b(but|it'?s)\b", r"\b(game[- ]changer|seamless(ly)?|unlock(s|ing)?|delve|landscape|revolutioni[sz]\w+)\b",
    r"\bin (today's|a world)\b", r"\bhere'?s (why|the thing)\b", r"\blet'?s (dive|break)\b",
]


def stock_signs(text):
    """Count stock phrases, plus layouts where most lines start with an emoji or bullet."""
    n = sum(bool(re.search(p, text, re.I)) for p in STOCK)
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    marked = sum(bool(EMOJI.match(x) or re.match(r"[-•*✅]|\d+[.)、]", x)) for x in lines)
    return n + (len(lines) >= 4 and marked / len(lines) > 0.5) + (text.count("—") >= 2)


def load(path):
    """Return (sortable date, text, is_reply), newest first when dates exist."""
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    if not path.endswith((".js", ".json")):
        return [("", p, False) for p in re.split(r"(?m)^---\s*$", raw)]
    posts = []
    for item in json.loads(raw[raw.index("["):]):
        t = item.get("tweet", item)
        try:
            when = datetime.strptime(t.get("created_at", ""), "%a %b %d %H:%M:%S %z %Y").isoformat()
        except ValueError:
            when = ""
        reply = bool(t.get("in_reply_to_status_id_str") or t.get("in_reply_to_status_id"))
        posts.append((when, t.get("full_text") or t.get("text") or "", reply))
    return sorted(posts, reverse=True)


def describe(name, group):
    marks = Counter(e for p in group for e in EMOJI.findall(p))
    n = len(group)
    print(f"## {name}: {n} posts")
    print(f"median length: {statistics.median([len(p) for p in group]):.0f} characters")
    print("median paragraphs: %.0f" % statistics.median([p.count("\n\n") + 1 for p in group]))
    print(f"with emoji: {sum(bool(EMOJI.search(p)) for p in group)}/{n}, most used: "
          f"{' '.join(e for e, _ in marks.most_common(6)) or 'none'}")
    print(f"with a question: {sum('?' in p or '？' in p for p in group)}/{n}")
    print(f"with an exclamation mark: {sum('!' in p or '！' in p for p in group)}/{n}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--max", type=int, default=50)
    a = ap.parse_args()

    kept, dropped = [], Counter()
    for _, text, reply in load(a.path):
        text = text.strip()
        body = URL.sub("", text).strip()
        if text.startswith("RT @"):
            dropped["reposts"] += 1
        elif reply or text.startswith("@"):
            dropped["replies"] += 1
        elif len(body) < (6 if CJK.search(body) else 15):
            dropped["too short"] += 1
        else:
            kept.append(body)
    kept = kept[:a.max]
    if not kept:
        sys.exit("No original posts found.")

    chinese = [p for p in kept if CJK.search(p)]
    other = [p for p in kept if not CJK.search(p)]
    if chinese:
        describe("Chinese", chinese)
    if other:
        describe("Other languages", other)
    flagged = [p for p in kept if stock_signs(p) >= 2]
    print(f"may read like AI: {len(flagged)}/{len(kept)} (a hint, not proof)")
    print("dropped:", dict(dropped))
    print("\n## Posts\n")
    print("\n---\n".join(("[may read like AI]\n" if p in flagged else "") + p for p in kept))


if __name__ == "__main__":
    main()
