#!/usr/bin/env python3
"""
Omni 7-Pillar AI Orchestration Framework Cross-Platform Installer
Installs omni-7pillars-orchestrator skill into target agent directories.
"""

import os
import sys
import shutil
import argparse

if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

HOME = os.environ.get('USERPROFILE') or os.environ.get('HOME') or os.path.expanduser('~')
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(SCRIPT_DIR)
SKILL_NAME = 'omni-7pillars-orchestrator'

TARGETS = {
    'workspace': os.path.join(os.getcwd(), '.agents', 'skills', SKILL_NAME),
    'global_antigravity': os.path.join(HOME, '.agents', 'skills', SKILL_NAME),
    'claude': os.path.join(HOME, '.claude', 'skills', SKILL_NAME),
    'gemini': os.path.join(HOME, '.gemini', 'skills', SKILL_NAME),
    'cursor': os.path.join(HOME, '.cursor', 'skills', SKILL_NAME),
    'codex': os.path.join(HOME, '.codex', 'skills', SKILL_NAME),
}

def run_installer(targets=None):
    if not os.path.exists(os.path.join(SKILL_ROOT, 'SKILL.md')):
        print(f"❌ Error: Invalid skill directory at {SKILL_ROOT}. SKILL.md missing.")
        sys.exit(1)

    selected = TARGETS if not targets or 'all' in targets else {k: v for k, v in TARGETS.items() if k in targets}
    
    print(f"=== Omni 7-Pillar Framework Installer ===")
    print(f"Source: {SKILL_ROOT}\n")

    installed_count = 0
    for name, path in selected.items():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            shutil.copytree(SKILL_ROOT, path, dirs_exist_ok=True, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            print(f"  ✅ Installed to [{name}]: {path}")
            installed_count += 1
        except Exception as err:
            print(f"  ❌ Failed installing to [{name}]: {err}")

    print(f"\n🎉 Completed! Skill installed to {installed_count} location(s).")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Install Omni 7-Pillar Framework across AI Agents")
    parser.add_argument('--target', '-t', nargs='+', default=['all'], help="Targets: workspace, global_antigravity, claude, gemini, cursor, codex, all")
    args = parser.parse_args()
    run_installer(args.target)
