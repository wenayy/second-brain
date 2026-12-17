#!/bin/bash
# One-step scan of the projects on this Mac.
#
#   bash scripts/mac-scan.sh            # scan the folders listed in brain.config.json
#   bash scripts/mac-scan.sh ~/Work     # or scan the folders you name
#
# It pulls the latest brain, indexes your projects (secrets and personal
# folders are skipped), shows what changed, then commits and pushes the vault.
set -uo pipefail
cd "$(dirname "$0")/.."

git pull -q --rebase || echo "Could not pull the latest brain; scanning anyway."

echo "Scanning projects..."
if ! python3 -m brain index --no-ai "$@"; then
  echo "The scan failed. Copy the error above and send it to me."
  exit 1
fi

if [ -z "$(git status --porcelain vault)" ]; then
  echo "Nothing new. If you expected projects, check the folders in brain.config.json"
  echo "or name them: bash scripts/mac-scan.sh ~/your/folder"
  exit 0
fi

git add vault
git commit -q -m "Index local projects ($(date +%Y-%m-%d))"
if git push -q; then
  echo "Done. The new cards are saved to GitHub."
else
  echo "Saved locally, but the push to GitHub failed."
  echo "Sign in once with:  gh auth login   then run:  git push"
fi
