#!/bin/bash
# usage: ka_vis.sh NN 'key1,key2,...' ['groups'] — writes the spec for the module's motifs (kma.<key>) and registers them
cd /home/claude/wt/ka && export SWECHAN_REPO=/home/claude/wt/ka
D=tools/production/kompis/kompis
python3 tools/production/specgen.py kompisA.ts kma /tmp/ka/spec_all.json "${3:-}" '' "${4:-}" >/dev/null
python3 - "$2" "$D/vis_km$1.json" <<'PY'
import json,sys
keys=set(sys.argv[1].split(','))
spec=[e for e in json.load(open('/tmp/ka/spec_all.json')) if e['motif'][4:] in keys]
miss=keys-{e['motif'][4:] for e in spec}
if miss: sys.exit(f'saknas: {miss}')
json.dump(spec,open(sys.argv[2],'w'),ensure_ascii=False,indent=1); print(len(spec),'motiv')
PY
# all of the group's pictures are kept out of picture quizzes (symbols, small talk scenes); verbs that move are animated
python3 - "$D/vis_km$1.json" "${5:-}" <<'PY'
import json,sys
p=sys.argv[1]; anim=set(filter(None,sys.argv[2].split(',')))
d=json.load(open(p))
for e in d:
  e['quiz']=False
  if e['motif'][4:] in anim: e['animated']=True; e['plan']='animation'
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
PY
python3 tools/production/vis.py "$D/vis_km$1.json"
