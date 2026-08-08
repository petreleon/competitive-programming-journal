#!/usr/bin/env bash
set -euo pipefail

OWNER="${GITHUB_OWNER:-petreleon}"
REPO="${GITHUB_REPO:-competitive-programming-journal}"
DESCRIPTION="AI-assisted Codeforces learning journal with one Markdown file per training day"

if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI is required: https://cli.github.com/" >&2
  exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
  echo "Authenticate first with: gh auth login" >&2
  exit 1
fi

cd "$(dirname "${BASH_SOURCE[0]}")/.."

if [[ ! -d .git ]]; then
  git init -b main
  git add .
  git commit -m "Create AI-assisted competitive programming journal"
fi

if gh repo view "$OWNER/$REPO" >/dev/null 2>&1; then
  echo "Repository $OWNER/$REPO already exists."
  if ! git remote get-url origin >/dev/null 2>&1; then
    git remote add origin "git@github.com:$OWNER/$REPO.git"
  fi
  git push -u origin main
else
  gh repo create "$OWNER/$REPO" \
    --public \
    --description "$DESCRIPTION" \
    --source . \
    --remote origin \
    --push
fi

echo "Published: https://github.com/$OWNER/$REPO"
