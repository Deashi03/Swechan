"""Etapp 6, step 1: puts the frozen cut (units.json) into the content.

- every ten-word module gets its ten words, its subject and its place on the ladder; the text is a placeholder
  (the old module's) until its script in tools/production/grundkurs/<track>/ has run
- new modules start as m.gk-NNN and are renamed by rename_new.py once the scripts have chosen their IDs
- old modules whose words have all moved are retired: their ID goes into src/content/data/moduleAliases.json
- prerequisites and related links to a retired module point to its ten-word module instead
Idempotent for the skeletons: a module whose script has already run is left alone.
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gk

D = gk.D
U = gk.UNITS
mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m

base_file = os.path.join(gk.HERE, 'order_base.json')
if not os.path.exists(base_file):
    lo = {}
    for m in mods.values():
        a = m['categoryId'][:7]
        lo[a] = min(lo.get(a, 1e9), m['recommendedOrder'])
    json.dump(lo, open(base_file, 'w'), indent=1, sort_keys=True)
lo = json.load(open(base_file))

title_of = {}
for u in U['units']:
    mid = u['moduleId'] or f'm.gk-{u["n"]:03d}'
    title_of[u['n']] = mid
    src = mods.get(u['moduleId']) if u['moduleId'] else None
    if src is None:
        first = u['sources'][0][0] if u['sources'] else None
        src = mods.get(first) or next(iter(mods.values()))
    m = json.loads(json.dumps(src))
    if mid in mods and mods[mid].get('updatedAt') == gk.TODAY and [w['senseId'] for w in mods[mid]['words']] == u['words']:
        continue  # written by its script already
    m.update({'id': mid, 'categoryId': u['topic'], 'recommendedOrder': lo[u['area']] - 1 + u['n'] / 1000,
              'words': [{'senseId': w, 'active': True} for w in u['words']], 'related': []})
    if not u['moduleId']: m['titleSv'] = u['workTitle']
    with open(gk._path(mid), 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')

# chains: the previous ten-word module in the same subject
for u in U['units']:
    mid = title_of[u['n']]
    m = json.load(open(gk._path(mid)))
    before = [x for x in U['units'] if x['area'] == u['area'] and x['n'] < u['n']]
    m['prerequisites'] = [title_of[before[-1]['n']]] if before else []
    with open(gk._path(mid), 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')

aliases = {old: title_of[n] for old, n in U['aliases'].items()}
for old in aliases:
    p = gk._path(old)
    if os.path.exists(p): os.remove(p)
af = os.path.join(D, 'moduleAliases.json')
cur = json.load(open(af)) if os.path.exists(af) else {"_comment": "", "aliases": {}}
cur['_comment'] = ('Gamla modul-ID:n som har gått upp i en annan modul när modulerna skars om till tiomoduler (docs/TRACKS_PLAN.md, etapp 6). '
                   'ID:t tas aldrig bort och återanvänds aldrig: det pekar på modulen som fick flest av dess ord. Sparad progression flyttas med Dexie-version 5.')
cur['aliases'].update(aliases)
json.dump(cur, open(af, 'w'), ensure_ascii=False, indent=1)

# links to retired modules
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f))
    pre = list(dict.fromkeys(aliases.get(x, x) for x in m['prerequisites'] if aliases.get(x, x) != m['id']))
    rel = list(dict.fromkeys(aliases.get(x, x) for x in m['related'] if aliases.get(x, x) != m['id']))
    if pre != m['prerequisites'] or rel != m['related']:
        m['prerequisites'], m['related'] = pre, rel
        with open(f, 'w') as fh: json.dump(m, fh, ensure_ascii=False, indent=1); fh.write('\n')
print(f'{len(U["units"])} tiomoduler som skelett, {len(aliases)} hänvisningar')
