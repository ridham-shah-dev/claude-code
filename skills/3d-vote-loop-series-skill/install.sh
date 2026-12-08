#!/usr/bin/env bash
# Installs the 3D Vote Loop Series skill for Claude Code. Run from the repo root: bash install.sh
set -euo pipefail
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/vote-loop-series"
need() { command -v "$1" >/dev/null 2>&1 || { echo "missing: $1 ($2)"; exit 1; }; }
need node "https://nodejs.org"; need npm "comes with Node.js"; need python3 "https://python.org"; need ffmpeg "https://ffmpeg.org"
if [ -e "$DEST" ]; then
  BACKUP="$DEST.backup-$(date +%Y%m%d-%H%M%S)"; echo "existing skill found, moving it to $BACKUP"; mv "$DEST" "$BACKUP"
fi
mkdir -p "$(dirname "$DEST")" && cp -r skill/vote-loop-series "$DEST"
echo "skill -> $DEST"
npm install
python3 -m pip install --user playwright >/dev/null && python3 -m playwright install chromium
bash get_fonts.sh
echo "Done. Open Claude Code in a project folder that has node_modules (npm install three@0.160.0) and ask for a vote-loop series."
