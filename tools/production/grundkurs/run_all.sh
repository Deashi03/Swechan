#!/bin/bash
# Etapp 6: runs every Grundkurs module script in the cut's order (n), then puts the new IDs in place.
cd "$(dirname "$0")/../../.." || exit 1
for f in $(ls tools/production/grundkurs/*/gk[0-9][0-9][0-9]_*.py | awk -F/ '{print $NF" "$0}' | sort | cut -d' ' -f2); do
  python3 "$f" >/dev/null || { echo "FEL: $f"; exit 1; }
done
python3 tools/production/grundkurs/rename_new.py
npm run -s content:index
