# -*- coding: utf-8 -*-
"""把 duxing 主仓的技能同步进本插件仓（本仓的 skills/ 是生成物，不要手改）。

用法：
    python3 tools/sync_skills.py <duxing主仓路径>
    python3 tools/sync_skills.py            # 默认取 ../duxing-repo
同步后 SKILLS_COMMIT 会记录来源提交，便于发现漂移。
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), "duxing-repo")
SKILLS = ["duxing-core", "first-try-right", "evidence-first", "info-credibility",
          "deliverable-verify", "mistake-notebook", "skill-router", "self-review"]


def main():
    if not os.path.isdir(os.path.join(MAIN, "skills")):
        print("找不到主仓 skills/：", MAIN)
        return 1
    dst_root = os.path.join(HERE, "skills")
    for n in SKILLS:
        s = os.path.join(MAIN, "skills", n)
        d = os.path.join(dst_root, n)
        if not os.path.isdir(s):
            print("  跳过（主仓没有）:", n)
            continue
        if os.path.isdir(d):
            shutil.rmtree(d)
        shutil.copytree(s, d)
        print("  同步", n)
    head = subprocess.run(["git", "-C", MAIN, "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    open(os.path.join(HERE, "SKILLS_COMMIT"), "w", encoding="utf-8", newline="\n").write(
        head + "\n# 上面是这份 skills/ 副本取自 duxing 主仓的提交；重新同步会刷新它\n")
    print("来源提交:", head[:8])
    return 0


if __name__ == "__main__":
    sys.exit(main())
