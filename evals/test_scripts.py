"""Run from the repo root: python3 evals/test_scripts.py"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS = os.path.join(ROOT, "skills/cre8-facts/facts.md")
sys.path.insert(0, os.path.join(ROOT, "skills/cre8-facts/scripts"))
from check import check  # noqa: E402

facts = open(FACTS, encoding="utf-8").read()

# name, post, options, text expected in an ERROR (None means no errors)
CASES = [
    ("good product post", "One payment buys the whole basket on CRE8. It is on testnet, from 50 test USDT.", {}, None),
    ("good Chinese post", "CRE8 現在還在測試網，一次付款就能買進整籃 AI 晶片股。", {}, None),
    ("stage is optional", "You can build your own basket on CRE8.", {}, None),
    ("wrong fee", "CRE8 testnet charges 0.7% when you buy.", {}, "0.7%"),
    ("APY looked up today", "AI Chips on CRE8 shows 64.3% APY.", {"sourced": ["64.3%"]}, None),
    ("APY as backtest", "AI Chips on CRE8 testnet shows a 64.3% model APY, a backtest as of Dec 15.",
     {"sourced": ["64.3%", "15"]}, None),
    ("APY number not looked up", "AI Chips on CRE8 testnet: 90% APY in a backtest.", {}, "90%"),
    ("airdrop as a guess", "CRE8 has no token yet. My guess is an airdrop could happen one day.", {}, None),
    ("airdrop promised", "Join CRE8 now and you will get the airdrop!", {}, "airdrop"),
    ("Chinese airdrop as a guess", "CRE8 還沒發幣，會不會有空投不一定，我自己先卡位", {}, None),
    ("Chinese airdrop promised", "CRE8 空投確定有，快上車", {}, "空投"),
    ("hedge", "CRE8 可以避險", {}, None),
    ("hedge with risk", "CRE8 測試網可以避險，跌的時候少虧一點，漲的時候也少賺一點", {}, None),
    ("not a fund", "CRE8 不是基金", {}, None),
    ("not a fund, English", "CRE8 is not a fund.", {}, None),
    ("audited", "CRE8 is audited.", {}, "audited"),
    ("not audited is true", "CRE8 is not audited yet.", {}, None),
    ("called a fund", "CRE8 的基金很好用", {}, "基金"),
    ("wrong site", "Join at cre8-example.app", {}, "cre8-example.app"),
    ("official links", "Join at https://cre8.finance or app.cre8.finance, and follow @CRE8Finance", {}, None),
    ("unsourced market number", "SPY rose 29% a year later.", {}, "29%"),
    ("sourced market number", "SPY rose 29% a year later.", {"sourced": ["29%"]}, None),
    ("fee number reused as market data", "Stocks fell 0.5% today.", {}, "0.5%"),
    ("borrowing", "CRE8 可以用持倉借出 USDT", {}, None),
    ("hedge fund news is fine", "A hedge fund bought more Nvidia.", {}, None),
]


def main():
    failed = 0
    for name, post, options, expected in CASES:
        errors = [what for level, what, _ in check(post, facts, **options) if level == "ERROR"]
        ok = (not errors) if expected is None else any(expected in e for e in errors)
        failed += not ok
        print("ok  " if ok else "FAIL", name, "" if ok else errors)

    from check import NUMBER, norm
    chinese = open(FACTS.replace("facts.md", "facts.zh.md"), encoding="utf-8").read()
    rows = lambda s: [l for l in s.splitlines() if l.startswith("|")]
    percents = lambda s: sorted(norm(n) for l in rows(s) for n in NUMBER.findall(l) if "%" in n)
    ok = len(rows(facts)) == len(rows(chinese)) and percents(facts) == percents(chinese)
    failed += not ok
    print("ok  " if ok else "FAIL", "Chinese and English facts match")

    archive = "window.YTD.tweets.part0 = " + json.dumps([
        {"tweet": {"full_text": "RT @a: hello there everyone", "created_at": "Tue Dec 29 06:44:18 +0000 2026"}},
        {"tweet": {"full_text": "@b thanks, see you there", "in_reply_to_status_id_str": "1",
                   "created_at": "Tue Dec 29 06:44:18 +0000 2026"}},
        {"tweet": {"full_text": "最近在家裡瘋狂 build 💻", "created_at": "Sat Dec 19 15:17:02 +0000 2026"}},
    ])
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "tweets.js")
        with open(path, "w", encoding="utf-8") as f:
            f.write(archive)
        out = subprocess.run([sys.executable, os.path.join(ROOT, "skills/cre8-voice/scripts/voice.py"), path],
                             capture_output=True, text=True).stdout
    ok = "Chinese: 1 posts" in out and "RT @a" not in out and "@b" not in out
    failed += not ok
    print("ok  " if ok else "FAIL", "archive keeps only original posts", "" if ok else out)
    sys.path.insert(0, os.path.join(ROOT, "skills/cre8-voice/scripts"))
    from voice import stock_signs
    robotic = "在這個 AI 時代，投資不只是買賣，而是一種生活。\n✅ 簡單\n✅ 快速\n✅ 透明\n讓我們一起迎接未來！"
    human = "快樂跑咖日☕️\n\n早上先去剪個頭髮，神清氣爽的去咖啡廳（怕坐不住還多買了杯飲料哈哈哈）"
    ok = stock_signs(robotic) >= 2 and stock_signs(human) == 0
    failed += not ok
    print("ok  " if ok else "FAIL", "flags stock phrasing, leaves a human post alone")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
