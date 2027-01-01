#!/usr/bin/env python3
"""Check a draft post against the CRE8 facts file.

ERROR must be fixed. REVIEW needs someone to read the sentence.
Exit code is 1 if there is any ERROR.
"""
import argparse
import re
import sys

# Every post.
ALWAYS = [
    (r"\bguaranteed?\b|保證獲利|保证获利|穩賺|稳赚|保本", "No promises about results."),
    (r"\brisk[- ]free\b|零風險|零风险|無風險|无风险", "Name the risk instead."),
    (r"\bpassive income\b|被動收入|被动收入", "Describe what the feature does."),
    (r"\bbeat(s|ing)? the market\b|打敗大盤|跑贏大盤|跑赢大盘", "Describe what the feature does."),
    (r"\bcre8(?!\.finance\b)[\w-]*\.(app|com|io|xyz|org|net|fi|co|site|finance)\b", "Not our website. Use cre8.finance."),
]
# Posts that mention CRE8.
CRE8_ERROR = [
    (r"\$CRE8\b", "CRE8 has no token, so there is no ticker."),
    (r"\bCRE8\b(?:(?!\bnot\b|n't).){0,20}\b(funds?|ETFs?)\b|CRE8(?:(?!不是|並非|并非|沒有|没有).){0,12}基金", "Users hold each asset directly; nothing is wrapped into shares. Say portfolio."),
    (r"\bAI (trades|picks|invests)\b|AI ?(幫你|帮你|替你)", "The automation follows fixed rules."),
]
CRE8_REVIEW = [
    (r"\bfunds?\b|基金", "If this describes CRE8, say portfolio."),
    (r"\bsafe(st|r|ly)?\b|\bsecure\b|安全", "Do not call CRE8 safe. Explain how it works."),
    (r"\bfirst\b|\bonly\b|第一|唯一", "Fine for the hackathon award, not as a claim about CRE8."),
    (r"\breal (shares?|stocks?)\b|真股票|真實股票|真实股票", "A bStock is not a share."),
    (r"\bmainnet\b|主網|主网|\blaunch(es|ing)?\b", "Check facts.md for what is public."),
    (r"\bairdrops?\b|空投|發幣|发币", "Opinion is fine. It must not sound confirmed."),
    (r"\b(we|our)\b|我們|我们", "Creators do not speak for CRE8. Check who \"we\" is."),
    (r"\bmy (portfolio|basket) (is )?(up|made|gained)\b|我賺|我赚", "Check facts.md. No profit claims from test money."),
]
AUDITED = r"\baudited\b|已審計|已审计|通過審計|通过审计"
NOT_YET = r"\bnot\b|n't|\bnever\b|\buntil\b|未|沒|没|尚"
AIRDROP = r"\bairdrops?\b|\btoken (launch|drop)|\bTGE\b|空投|發幣|发币"
CERTAIN = (r"\bconfirmed\b|\bguarantee|\bdefinitely\b|\bwill (get|receive|be|have|launch|drop)\b|\b(is|are) coming\b"
           r"|確定|确定|一定|保證|保证|必發|必发|穩拿|稳拿|即將|即将")
DENIED = r"\bno\b|\bnot\b|n't|\bif\b|\bmaybe\b|guess|沒有|没有|不一定|不保證|不保证|不確定|不确定|猜|如果"
NUMBER = re.compile(
    r"(?<![\w.])\$?\d[\d,]*(?:\.\d+)?(?:\s?(?:%|[KMBT]\b|billion|million|trillion|萬|億|万|亿|兆))?", re.I)


def norm(n):
    return re.sub(r"[\s,$]", "", n).lower()


def small_count(n):
    """Plain small numbers such as "3 stocks" are not worth flagging."""
    return n.isdigit() and int(n) <= 12


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def check(text, facts, sourced=()):
    found = []
    about = re.search(r"cre8", text, re.I)

    def scan(rules, level):
        for pattern, fix in rules:
            for m in re.finditer(pattern, text, re.I):
                found.append((level, m.group(0), fix))

    scan(ALWAYS, "ERROR")
    if about:
        scan(CRE8_ERROR, "ERROR")
        scan(CRE8_REVIEW, "REVIEW")
        for m in re.finditer(AUDITED, text, re.I):
            if not re.search(NOT_YET, text[max(0, m.start() - 25):m.start()], re.I):
                found.append(("ERROR", m.group(0), "CRE8 is not audited yet."))
        for sentence in re.split(r"[.!?\n。！？]", text):
            if (re.search(AIRDROP, sentence, re.I) and re.search(CERTAIN, sentence, re.I)
                    and not re.search(DENIED, sentence, re.I)):
                found.append(("ERROR", sentence.strip(), "Sounds like a promised token or airdrop. Make it a guess or remove it."))

    known = {norm(n) for n in NUMBER.findall(facts)}
    allowed = {norm(n) for n in sourced if n.strip()}
    for n in NUMBER.findall(re.sub(r"https?://\S+", "", text)):
        k = norm(n)
        if k in allowed or small_count(k) or re.fullmatch(r"(19|20)\d\d", k):
            continue
        if about and k in known:
            continue
        found.append(("ERROR", n.strip(), "Not in facts.md. Add a source and date, or remove it."))

    if re.search(r"under review", facts, re.I):
        found.append(("REVIEW", "facts.md", "Part of it is under review. Read the note at the top."))
    return list(dict.fromkeys(found))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--facts", required=True)
    ap.add_argument("--sourced", default="", help="numbers with a source and date, comma separated")
    a = ap.parse_args()
    found = check(read(a.draft), read(a.facts), a.sourced.split(","))
    for level, what, fix in found:
        print(f"{level:6}  {what!r}: {fix}")
    errors = sum(level == "ERROR" for level, _, _ in found)
    print(f"\n{errors} error(s). Meaning and tone still need a reader.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
