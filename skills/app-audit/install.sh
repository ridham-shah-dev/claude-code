#!/usr/bin/env sh
# Install the app-audit skill for Claude Code.
#   ./install.sh            -> for you, in every project (~/.claude/skills)
#   ./install.sh --project  -> only for the project in the current folder (./.claude/skills)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/.claude/skills/app-audit"
if [ "$1" = "--project" ]; then DEST="$PWD/.claude/skills"; else DEST="$HOME/.claude/skills"; fi
if [ "$HERE/.claude/skills" = "$DEST" ]; then echo "Already in place: $DEST/app-audit"; exit 0; fi
mkdir -p "$DEST"
rm -rf "$DEST/app-audit"
cp -R "$SRC" "$DEST/app-audit"
echo "Installed: $DEST/app-audit"
echo "Optional, for the click test:  pip install playwright && python3 -m playwright install chromium"
echo "Then open your project in Claude Code and type:  /app-audit"
