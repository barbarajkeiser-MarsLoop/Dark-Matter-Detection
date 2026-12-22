#!/usr/bin/env bash
# Run from the repo root. Gives the extensionless files real extensions so
# GitHub renders them, and so imports in dark_matter_scanner.py work.
# Uses git mv, so history is kept. Review with `git status` before committing.
set -e
git mv "Magic Gravity Detector"  magic_gravity.py        # scanner imports `magic_gravity`
git mv "Resonance CLI"           resonance_cli.py        # CLI imports `magic_gravity_detector` -> see Known issues
git mv "Unified Theory"          unified_theory_short.md
git mv "BRL Dark Matter Report"  brl_dark_matter_report.md
git mv "Zombie Orbit"            zombie_orbit_pattern.md
git mv "Meta Dark Matter"        meta_dark_matter.md
git mv "Manifesto"               MANIFESTO.md
git mv "Claude Perspective"      claude_perspective.md
git mv "Grok's Perspective"      grok_perspective.md
git mv "Crazyville"              crazy_vile_shadow_check.md
git mv "Flaggers"                flaggers.py
git mv "Conversation Links"      conversation_links.md
mkdir -p images && echo "Now copy the three PNGs from images/ and null_case_degree_preserving.py into the repo."
