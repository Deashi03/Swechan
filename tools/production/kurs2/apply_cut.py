"""Etapp 10, step 1: puts the frozen cut of the courses after the first (fortsattning/, fordjupning/, vardag2/,
vardag3/, vardag4/units.json) into the content (same as vardag1/apply_cut.py).

- every ten-word module gets its ten words and its subject; the text is a placeholder (the main source module's)
  until its script in tools/production/<course>/<track>/ has run
- new modules start as m.fo-NNN / m.v2-NNN and are renamed by rename_new.py once the scripts have chosen their IDs
- old modules whose words have all moved are retired: their ID goes into src/content/data/moduleAliases.json
- prerequisites and related links to a retired module point to its ten-word module instead
- the order of both systems is laid out by order.py
Idempotent for the skeletons: a module whose script has already run is left alone.
"""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k2

D = k2.D
mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m
pending = {}
ids_of = {}
for key in k2.COURSES:
    C = k2.Course(key)
    id_of = {}
    for u in C.UNITS['units']:
        real = k2._id_of_words(u['words']) if not u['moduleId'] else None
        mid = u['moduleId'] or real or C.PROV.format(u['n'])
        id_of[u['n']] = mid
        cur = mods.get(mid)
        if cur and [w['senseId'] for w in cur['words']] == u['words']:
            continue  # the skeleton is in place, or its script has run already
        if real: continue
        src = mods.get(u['moduleId']) if u['moduleId'] else None
        if src is None:
            first = u['sources'][0][0] if u['sources'] else None
            src = mods.get(first) or next(iter(mods.values()))
        m = json.loads(json.dumps(src))
        m.update({'id': mid, 'categoryId': u['topic'], 'recommendedOrder': C.order(u['n']),
                  'words': [{'senseId': w, 'active': True} for w in u['words']], 'related': [], 'prerequisites': []})
        if not u['moduleId']: m['titleSv'] = u['workTitle'] + ' (utkast)'
        with open(k2._path(mid), 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')
    ids_of[key] = id_of
    pending.update({old: (key, v) for old, v in C.UNITS['aliases'].items()})

def target(key, v):
    # an alias value is the unit n in its own course, '<course>:<n>' in another course, or a module ID
    if isinstance(v, int): return ids_of[key][v]
    if ':' in v: c, n = v.split(':'); return ids_of[c][int(n)]
    return v
aliases = {old: target(k, v) for old, (k, v) in pending.items()}

for old in aliases:
    p = k2._path(old)
    if os.path.exists(p): os.remove(p)
af = os.path.join(D, 'moduleAliases.json')
cur = json.load(open(af))
# an alias that pointed to a module that is now retired points on to its ten-word module
cur['aliases'] = {k: aliases.get(v, v) for k, v in cur['aliases'].items()}
cur['aliases'].update(aliases)
json.dump(cur, open(af, 'w'), ensure_ascii=False, indent=1)

for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f))
    pre = list(dict.fromkeys(aliases.get(x, x) for x in m['prerequisites'] if aliases.get(x, x) != m['id']))
    rel = list(dict.fromkeys(aliases.get(x, x) for x in m['related'] if aliases.get(x, x) != m['id']))
    if pre != m['prerequisites'] or rel != m['related']:
        m['prerequisites'], m['related'] = pre, rel
        with open(f, 'w') as fh: json.dump(m, fh, ensure_ascii=False, indent=1); fh.write('\n')
print(f'{sum(len(k2.Course(k).UNITS["units"]) for k in k2.COURSES)} tiomoduler som skelett, {len(aliases)} nya hänvisningar')
subprocess.run([sys.executable, os.path.join(k2.HERE, 'order.py')], check=True)
