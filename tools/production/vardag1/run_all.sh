#!/bin/bash
# Etapp 7: runs every Vardag 1 module script in the cut's order (n), then puts the new IDs in place and lays out the order.
cd "$(dirname "$0")/../../.." || exit 1
for f in $(ls tools/production/vardag1/*/vd[0-9][0-9][0-9]_*.py 2>/dev/null | awk -F/ '{print $NF" "$0}' | sort | cut -d' ' -f2); do
  python3 "$f" >/dev/null || { echo "FEL: $f"; exit 1; }
done
python3 tools/production/vardag1/rename_new.py
python3 tools/production/vardag1/order.py
npm run -s content:index
