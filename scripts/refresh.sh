#!/bin/bash
# Weekly refresh: re-index projects, rebuild the map, and save the vault to GitHub.
# Unchanged projects are skipped, so this costs almost nothing.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f "$HOME/.second-brain.env" ] && source "$HOME/.second-brain.env"   # optional: ANTHROPIC_API_KEY=...
/usr/bin/env python3 -m brain index
if [ -n "$(git status --porcelain vault)" ]; then
  git add vault
  git commit -q -m "Refresh vault ($(date +%Y-%m-%d))"
  git push -q || echo "push failed; will try again next week"
fi
