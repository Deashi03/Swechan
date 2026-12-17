"""Etapp 7, step 1: puts the frozen cut of Vardag 1 (units.json) into the content.

- every ten-word module gets its ten words and its subject; the text is a placeholder (the main source module's)
  until its script in tools/production/vardag1/<track>/ has run
- new modules start as m.vd-NNN and are renamed by rename_new.py once the scripts have chosen their IDs
- old modules whose words have all moved are retired: their ID goes into src/content/data/moduleAliases.json
- prerequisites and related links to a retired module point to its ten-word module instead
- the order of Vardagssvenska is laid out by order.py
Idempotent for the skeletons: a module whose script has already run is left alone.
"""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vd

D = vd.D
U = vd.UNITS
mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m

base_file = os.path.join(vd.HERE, 'order_base.json')
if not os.path.exists(base_file):
    lo = {}
    for m in mods.values():
        a = m['categoryId'][:7]
        lo[a] = min(lo.get(a, 1e9), m['recommendedOrder'])
    json.dump(lo, open(base_file, 'w'), indent=1, sort_keys=True)
lo = json.load(open(base_file))

id_of = {}
for u in U['units']:
    real = vd._id_of_words(u['words']) if not u['moduleId'] else None
    mid = u['moduleId'] or real or vd.PROV.format(u['n'])
    id_of[u['n']] = mid
    if mid in mods and mods[mid].get('updatedAt') == vd.TODAY and [w['senseId'] for w in mods[mid]['words']] == u['words']:
        continue  # written by its script already
    if real: continue
    src = mods.get(u['moduleId']) if u['moduleId'] else None
    if src is None:
        first = u['sources'][0][0] if u['sources'] else None
        src = mods.get(first) or next(iter(mods.values()))
    m = json.loads(json.dumps(src))
    m.update({'id': mid, 'categoryId': u['topic'], 'recommendedOrder': lo[u['area']] - 1 + u['n'] / 1000,
              'words': [{'senseId': w, 'active': True} for w in u['words']], 'related': [], 'prerequisites': []})
    if not u['moduleId']: m['titleSv'] = u['workTitle'] + ' (utkast)'
    with open(vd._path(mid), 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')

aliases = {old: id_of[n] for old, n in U['aliases'].items()}
for old in aliases:
    p = vd._path(old)
    if os.path.exists(p): os.remove(p)
af = os.path.join(D, 'moduleAliases.json')
cur = json.load(open(af))
cur['aliases'].update(aliases)
json.dump(cur, open(af, 'w'), ensure_ascii=False, indent=1)

for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f))
    pre = list(dict.fromkeys(aliases.get(x, x) for x in m['prerequisites'] if aliases.get(x, x) != m['id']))
    rel = list(dict.fromkeys(aliases.get(x, x) for x in m['related'] if aliases.get(x, x) != m['id']))
    if pre != m['prerequisites'] or rel != m['related']:
        m['prerequisites'], m['related'] = pre, rel
        with open(f, 'w') as fh: json.dump(m, fh, ensure_ascii=False, indent=1); fh.write('\n')
print(f'{len(U["units"])} tiomoduler som skelett, {len(aliases)} hänvisningar')
subprocess.run([sys.executable, os.path.join(vd.HERE, 'order.py')], check=True)
