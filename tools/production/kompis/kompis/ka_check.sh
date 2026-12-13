#!/bin/bash
# usage: ka_check.sh <slug>  – runs the module script, path:check, audit and validate without bumping other modules
cd /home/claude/wt/ka && export SWECHAN_REPO=/home/claude/wt/ka
f=$(ls tools/production/kompis/kompis/km*_"$1".py)
python3 "$f" | grep -v '^set ' || exit 1
npm run -s path:check -- m.$1 2>&1 | grep -v '^Summa'
npm run -s content:index >/dev/null
node scripts/audit-content.mjs --module m.$1 2>&1 | tail -12
npm run -s module:validate -- m.$1 2>&1 | grep -v VOC | tail -12
git checkout -q -- src/content/data/moduleIndex.json quality/content-hashes.json 2>/dev/null
