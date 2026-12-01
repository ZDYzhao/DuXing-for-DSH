# DuXing for DSH

「笃行」技能包的 **DeepSeek Harness 插件**（只做适配，不含规则）。

- 技能正文、版本、规则全在 [duxing](https://github.com/ZDYzhao/duxing) 主仓；本仓的 `skills/` 是**生成物**，
  由 `tools/sync_skills.py` 从主仓复制而来，`SKILLS_COMMIT` 记录取的是哪个提交。
- **不要在 `skills/` 里手改**：改主仓，再跑同步。

## 装

```bash
git clone https://github.com/ZDYzhao/duxing.git ../duxing-repo   # 主仓（若还没有）
python3 tools/sync_skills.py ../duxing-repo                      # 同步技能
# 然后在 DSH 里装插件（Plugins → Add plugin 选本目录，或用 plugin_manager）
```

## 结构

```
package.json  index.js  cordis.patch.yml   ← 插件本体：读 skills/*/SKILL.md 的 frontmatter 注册技能
skills/                                    ← 生成物：8 个技能副本（勿手改）
SKILLS_COMMIT                              ← 技能副本来源提交
tools/sync_skills.py                       ← 同步脚本
```

## 与主仓的分工

| 仓 | 管什么 |
|---|---|
| `duxing` | 技能规则本体（SKILL.md、references、docs、测试、发行包） |
| `DuXing-for-DSH`（本仓） | 只负责“让 DSH 一行装好”，不含任何规则 |

这样改规则不会有两份真相；插件仓的副本永远能追溯到某个主仓提交。
