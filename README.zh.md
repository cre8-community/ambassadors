# CRE8 大使工具包

[English](README.md)

用你自己的風格聊 CRE8，產品事實交給我們。

| Skill | 做什麼 | 誰需要 |
|---|---|---|
| **cre8-facts** | 提供最新產品事實，並檢查你的貼文 | 每個人 |
| **cre8-voice** | 讀你過去的貼文，幫你做一個專屬的 CRE8 寫作 skill | 還沒有寫作 skill 的人 |

想直接看內容，可以讀[大使手冊](skills/cre8-facts/handbook.zh.md)和[產品事實](skills/cre8-facts/facts.zh.md)。

## 安裝

把這句話貼給你的 AI：

> 幫我安裝 https://github.com/cre8-community/ambassadors 裡的 cre8-facts skill。先讀過內容，跟我說它會做什麼，再安裝。裝好後帶我開始。

也可以自己複製資料夾：

```
git clone https://github.com/cre8-community/ambassadors
mkdir -p ~/.claude/skills
cp -R ambassadors/skills/cre8-facts ~/.claude/skills/
cp -R ambassadors/skills/cre8-voice ~/.claude/skills/   # 選裝
```

**用 ChatGPT 或其他聊天工具？** 把 `facts.zh.md` 和 `handbook.zh.md` 上傳到專案，請它講到 CRE8 時只用這兩份。自動檢查在那裡不一定能跑。

## 怎麼用

第一次用，說「**開始用 CRE8**」，它會一次問一題，帶你完成第一篇貼文。之後可以直接說：

- 「幫我寫一篇 CRE8 的 AI 晶片貼文」（你原本的寫作 skill 會保留自己的風格）
- 「幫我檢查這篇 CRE8 貼文」
- 「幫我做一個寫 CRE8 的 skill」

你過去的貼文和專屬 skill 都留在你自己的電腦。

## 發現內容有錯？

請開 issue 告訴我們。官方網站只有 cre8.finance 和 app.cre8.finance。
