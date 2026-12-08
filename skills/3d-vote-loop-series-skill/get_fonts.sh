#!/usr/bin/env bash
# Downloads the Anton caption font (SIL Open Font License) from the Google Fonts repository
# into every episode folder that needs it. Run once from the repo root: bash get_fonts.sh
set -euo pipefail
BASE=https://raw.githubusercontent.com/google/fonts/main/ofl/anton
for dir in examples/floor-zero-part1/fonts "$@"; do
  mkdir -p "$dir"
  curl -fsSL "$BASE/Anton-Regular.ttf" -o "$dir/Anton-Regular.ttf"
  curl -fsSL "$BASE/OFL.txt" -o "$dir/OFL.txt"
  echo "Anton -> $dir"
done
