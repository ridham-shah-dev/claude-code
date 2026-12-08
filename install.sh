#!/usr/bin/env sh
# Install skills from this repo.
#   sh install.sh                 list the skills
#   sh install.sh app-audit       install one skill (or several names)
#   sh install.sh all             install every skill except vote-loop-2d
#   sh install.sh --project NAME  install into ./.claude/skills instead of ~/.claude/skills
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/skills"
if [ "$1" = "--project" ]; then DEST="$PWD/.claude/skills"; shift; fi

list() {
  echo "Skills in this repo:"
  grep -v '^#' "$HERE/skills.txt" | while IFS='|' read -r name src inst note; do
    [ -n "$name" ] && printf '  %-20s -> %s%s\n' "$name" "$inst" "${note:+   ($note)}"
  done
  echo
  echo "Install one:  sh install.sh app-audit"
  echo "Install all:  sh install.sh all"
}

install_one() {
  line="$(grep -v '^#' "$HERE/skills.txt" | grep "^$1|" || true)"
  if [ -z "$line" ]; then echo "Unknown skill: $1"; exit 1; fi
  src="$(echo "$line" | cut -d'|' -f2)"
  inst="$(echo "$line" | cut -d'|' -f3)"
  if [ "$DEST" = "$HERE/$src" ]; then echo "Already in place: $1"; return; fi
  mkdir -p "$DEST"
  rm -rf "$DEST/$inst"
  cp -R "$HERE/$src" "$DEST/$inst"
  echo "Installed $1 -> $DEST/$inst"
}

if [ $# -eq 0 ]; then list; exit 0; fi
if [ "$1" = "all" ]; then
  set -- $(grep -v '^#' "$HERE/skills.txt" | cut -d'|' -f1 | grep -v '^vote-loop-2d$')
  echo "Skipping vote-loop-2d (same install name as vote-loop-3d). Install it alone with: sh install.sh vote-loop-2d"
fi
for n in "$@"; do install_one "$n"; done
echo "Restart your coding session so it picks up the new skills."
