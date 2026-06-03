#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_weekly_pipeline.py

顺序运行抓取、卡片生成、聚类分析、周报与最终报告生成。
适用于通过 Windows 计划任务或 cron 定时调用。
"""
import os
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# 首选使用当前 Python 解释器（若在虚拟环境中运行），否则尝试项目内 .venv
PY = sys.executable
if not PY or 'python' not in Path(PY).name.lower():
    candidate = ROOT / '.venv' / 'Scripts' / 'python.exe'
    if candidate.exists():
        PY = str(candidate)

SCRIPTS = [
    'fetch_arxiv.py',
    'generate_cards.py',
    'cluster_analysis.py',
    'weekly_survey_generator.py',
    'final_report_generator.py',
]

ENV = os.environ.copy()
# 如果需要特定 env var（例如 DEEPSEEK_API_KEY），请确保计划任务中已设置

def run_script(script_name):
    script_path = ROOT / script_name
    if not script_path.exists():
        print(f"Skip: {script_name} not found.")
        return True
    cmd = [PY, str(script_path)]
    print(f"Running: {' '.join(cmd)}")
    try:
        res = subprocess.run(cmd, check=True, cwd=str(ROOT), env=ENV)
        print(f"{script_name} finished with returncode {res.returncode}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}: {e}")
        return False


def main():
    all_ok = True
    for s in SCRIPTS:
        ok = run_script(s)
        if not ok:
            all_ok = False
            # 遇到错误时不继续后续脚本，便于日志定位；如需忽略错误可改为 continue
            break
    if all_ok:
        print("Pipeline completed successfully.")
    else:
        print("Pipeline stopped due to error.")

if __name__ == '__main__':
    main()
