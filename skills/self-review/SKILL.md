---
name: self-review
description: "Self-Review (v2.0) — an optional enhancement skill, disabled by default; enable explicitly with user data authorization. Builds a structured personal archive so the AI can evaluate you objectively, correct cognitive biases, and track growth. Never solicits personal data; does nothing unless the user asks and explicitly enables it."
---

# Self Review · Optional Enhancement · Full Edition

> Version: v2.0 @ 2026-12-14 (English edition of the v2.0 ruleset; content identical)
> Nature: **optional plugin**. Unless the user asks for it, this skill never takes part in a task.

Consolidate user-authorized personal data into a structured archive — the foundation of an AI assistant that "understands the user".

## Iron rules (priority above every process)

1. **Without user authorization, do not touch a single byte**. Do not proactively ask for files, chat logs, or any personal data; if the user does not raise it, this skill might as well not exist
2. **Option A builds only an empty template**; options B/C process only the materials the user names, and anything unnamed is never read
3. **No scraping, no identity guessing** (account numbers/phone numbers/ID numbers, etc.); sensitive information appearing in the materials stays as-is in the local archive, **never sent outside, never quoted in conversation, never written into long-term memory**
4. All archives are stored on disk in the **local directory the user designates**, and the user can delete them at any time; a delete request is executed immediately and confirmed
5. **The archive never enters a git repository**: never create the archive directory inside any git repository; if the user insists on creating it inside one, first write the archive path into that repository's .gitignore and confirm it takes effect, then continue

## Three authorization options (this card must appear at startup)

```
🧭 Self-Review · Data Authorization
A. Create only an empty archive template; I fill it in myself (zero data contact)
B. I dictate/paste my experiences and you organize them (minimal contact)
C. Authorize you to read materials I designate (confirm per category: documents / chat logs / other)
(If C: ask one more time for each category — what path, which parts)
```

## Privacy classification (classify before writing into the archive)

| Level | Content | Handling |
|---|---|---|
| P0 public | already-public works, public statements | archive normally |
| P1 personal | experience, knowledge, decisions, emotion records | archive, local only |
| P2 sensitive | financial details, health, family relationships | confirm separately once before archiving; redact when quoting in conversation |
| P3 high-risk | ID numbers, account passwords, other people's privacy | **do not archive**; remind the user to keep it themselves |

## Archive structure (create it on initialization)

```
self-review/
├── project-info.md          # 交接段+规则（复用 first-try-right 的 templates/project 规范）
├── INDEX.md             # 档案索引
├── profile/
│   ├── 个人信息.md       # 基本信息、身份资料
│   ├── 社会关系.md       # 家庭、朋友、同事
│   ├── 经历时间线.md     # 大事记，按时间倒序
│   ├── 知识库.md         # 会什么、学过什么
│   ├── 财务与情绪.md     # 财务记录、情绪记录
│   └── 认知与决策.md     # 思维模式、做过的关键决策、价值观
└── reviews/
    ├── YYYY-MM-DD-复盘.md  # 每次复盘一份
    └── 认知纠偏.md         # AI 观察到的认知偏差+证据（持续更新）
```

## Review process (when the user initiates '复盘一下我' (review me))

1. **Read the archive**: read INDEX.md first, then read the profile files as needed (never read the whole archive)
2. **Objective evaluation**: based on archive evidence, point out 1-3 **evidence-backed** patterns (strengths or deviations); every item must cite its archive source; intuition without evidence must not be stated
3. **Correction write-in**: append new findings to `reviews/认知纠偏.md`, entry template:

```
### YYYY-MM-DD · 一句话观察
- 观察：<模式描述>
- 证据：<档案出处，文件+段>
- 建议：<可执行的调整>
- 状态：待用户裁决 / 认同 / 不认同（降权，不再主动引用）
```

4. **User adjudication**: correction content is only the AI's observation, and the user may mark it '不认同' (do not agree); marked entries are down-weighted and no longer cited proactively
5. **Review archive**: write this review's conclusions into `reviews/YYYY-MM-DD-复盘.md`, template:

```
# 复盘 YYYY-MM-DD
## 本次依据档案：<读过的文件清单>
## 肯定的模式（带证据）
## 待改进的模式（带证据）
## 用户裁决记录
## 下一步建议（≤3 条，可执行）
```

## Growth tracking (optional)

With user authorization, new events/new data can be added to the archive periodically (each addition is still confirmed batch by batch). The archive grows thicker over time and the evaluation grows more accurate over time — this is the only right path to "the more it is used, the better it understands you": **rely on accumulation, not on guessing**.

## Division of labor with other skills

- **first-try-right**: when building the archive, follow its four-level confirmation flow (goal → path → refinement → requirement card)
- **evidence-first**: evaluation/correction must carry archive evidence; a typical application scenario of its hard rules
- **mistake-notebook**: pitfalls hit by this skill (e.g. misreading an unauthorized file) are recorded immediately to prevent recurrence of the same pit
- **Long-term memory**: archive content **does not go into** long-term memory (privacy + quota, two reasons); record only the one fact "the archive library is located at a certain path", and only with the user's consent
