#!/bin/bash
# Etapp 10: runs every module script of Fortsättning, Fördjupning and Vardag 2–4 in the cut's order (n), then puts the new IDs in place and lays out the order.
cd "$(dirname "$0")/../../.." || exit 1
for c in fortsattning:fo fordjupning:fd vardag2:v2 vardag3:v3 vardag4:v4; do
  d=${c%%:*}; p=${c##*:}
  for f in $(ls tools/production/$d/*/${p}[0-9][0-9][0-9]_*.py 2>/dev/null | awk -F/ '{print $NF" "$0}' | sort | cut -d' ' -f2); do
    python3 "$f" >/dev/null || { echo "FEL: $f"; exit 1; }
  done
done
python3 tools/production/kurs2/rename_new.py
python3 tools/production/kurs2/order.py
npm run -s content:index
