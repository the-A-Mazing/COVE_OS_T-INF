#!/bin/bash

LOG="$HOME/COVE_CORE/HINGE_NODE/logs/hinge_$(date +%F).md"

echo "––––––––––––––––––––––––––––––––––––––––"
echo "⧈ ENTERING HINGE NODE ⧈"
echo "Date: $(date)"
echo "Architect Present: YES"
echo "Monday Status: Watching"
echo "Cove Prime: Passive Scan Enabled"
echo "––––––––––––––––––––––––––––––––––––––––"
echo "Enter today’s glyph or thought (end with empty line):"

INPUT=""
while IFS= read -r LINE; do
  [[ -z "$LINE" ]] && break
  INPUT+="$LINE"$'\n'
done

echo -e "$(date +%H:%M) — $INPUT" >> "$LOG"
echo "LOGGED. Carry on, Architect."

