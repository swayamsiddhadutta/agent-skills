#!/bin/bash
# Link every skill in this repo into Claude Code and Codex. Safe to run again.
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"

for target in "$HOME/.claude/skills" "$HOME/.codex/skills"; do
  # Skip a tool that is not installed.
  [ -d "$(dirname "$target")" ] || continue
  mkdir -p "$target"
  for skill in "$repo"/skills/*/; do
    skill="${skill%/}"
    link="$target/$(basename "$skill")"
    if [ -L "$link" ] && [ "$(readlink "$link")" = "$skill" ]; then
      echo "ok       $link"
    elif [ -e "$link" ] || [ -L "$link" ]; then
      echo "SKIPPED  $link already exists and is not ours"
    else
      ln -s "$skill" "$link"
      echo "linked   $link"
    fi
  done
done

git -C "$repo" config core.hooksPath .githooks
