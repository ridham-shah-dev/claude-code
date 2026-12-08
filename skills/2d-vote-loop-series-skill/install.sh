#!/usr/bin/env bash
# Install the skill for Claude Code (personal skills folder) and its Python tools.
# usage: ./install.sh            copy the skill to ~/.claude/skills/vote-loop-series
#        ./install.sh --deps     also install playwright + chromium, numpy, pillow (user install)
set -e
here="$(cd "$(dirname "$0")" && pwd)"
dest="$HOME/.claude/skills/vote-loop-series"
if [ -e "$dest" ]; then
  mv "$dest" "$dest.bak.$(date +%s)"
  echo "existing skill moved to $dest.bak.*"
fi
mkdir -p "$HOME/.claude/skills"
cp -r "$here/skills/vote-loop-series" "$dest"
echo "installed: $dest"
if [ "$1" = "--deps" ]; then
  python3 -m pip install --user playwright numpy pillow
  python3 -m playwright install chromium
fi
command -v ffmpeg >/dev/null || echo "note: ffmpeg is not on your PATH; install it before rendering"
echo "restart Claude Code, then ask: \"Use the vote-loop-series skill. Make Episode 1 of ...\""
