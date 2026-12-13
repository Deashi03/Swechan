"""Etapp 7: lays out the order of Vardagssvenska in src/content/data/tracks/order.json (Universitetsord is left as
it is; the order is frozen since etapp 6, see docs/TRACKS_PLAN.md).

Vardag 1 comes first, day by day as units.json says: the ten-word modules and the modules of the new subjects
(../kompis/new_subjects.json: day k of Kompissvenska / Småord & sambandsord → module ID; a day whose module does not exist yet
is skipped). Then every other everyday module in the order it had before etapp 7 (order_before.json), without the
retired ones. Idempotent; run after apply_cut.py, rename_new.py and whenever a new-subject module is added.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vd

D = vd.D
U = vd.UNITS
ids = set(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(D, 'modules', '*.json')))
ids = {'m.' + x for x in ids}
mods_words = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f))
    if len(m['words']) == 10: mods_words[tuple(w['senseId'] for w in m['words'])] = m['id']
ns_file = os.path.join(vd.HERE, '..', 'kompis', 'new_subjects.json')
ns = json.load(open(ns_file)) if os.path.exists(ns_file) else {}
seq = []
for d in U['days']:
    if 'unit' in d:
        u = vd.unit(d['unit'])
        mid = u['moduleId'] or mods_words.get(tuple(u['words'])) or vd.PROV.format(u['n'])
        if mid not in ids: sys.exit(f'tiomodul {u["n"]} saknas ({mid}) – kör apply_cut.py')
        seq.append(mid)
    else:
        mid = ns.get(d['new'], {}).get(str(d['k']))
        if mid and mid in ids: seq.append(mid)
placed = set(seq)
retired = set(U['retired']) - {u['moduleId'] for u in U['units'] if u['moduleId']}
before = json.load(open(os.path.join(vd.HERE, 'order_before.json')))['vardag']
rest = []
for mid in before:
    if mid in placed or mid in retired: continue
    if mid not in ids: sys.exit(f'{mid} finns i den gamla ordningen men inte bland modulerna')
    rest.append(mid); placed.add(mid)
# Universitetsord needs some of these modules' words early (urgency.json, from demand2.ts): a module comes no later
# than the first university step that needs it, otherwise in its old order (as before etapp 7, Vardagssvenska's order does not follow the prerequisites).
URG = os.path.join(vd.HERE, 'urgency.json')
urg = json.load(open(URG)) if os.path.exists(URG) and os.environ.get('VD_NO_URGENCY') != '1' else {}
start = len(seq)
key = {mid: min([start + i] + ([urg[mid]['need']] if urg.get(mid, {}).get('need') is not None else [])) for i, mid in enumerate(rest)}
seq += sorted(rest, key=lambda m: (key[m], rest.index(m)))

# the track of each module, from systems.json
cfg = json.load(open(os.path.join(D, 'tracks', 'systems.json')))
mapping = json.load(open(os.path.join(D, 'catalog', 'publishedMapping.json')))
placements = {p['moduleId']: p['catalogCategoryId'] for p in mapping.get('compatibilityPlacements', [])}
def track_of(mid):
    m = json.load(open(vd._path(mid)))
    topic = m['categoryId'] if re.fullmatch(r'R\d\d-A\d\d-T\d\d', m['categoryId']) else placements.get(mid)
    area, code = topic[:7], topic[8:]
    for t in next(s for s in cfg['systems'] if s['id'] == 'vardag')['tracks']:
        for a in t['areas']:
            if a['area'] == area and ('topics' not in a or code in a['topics']): return t['id']
    sys.exit(f'{mid}: {topic} hör inte till Vardagssvenska')
op = os.path.join(D, 'tracks', 'order.json')
o = json.load(open(op))
o['systems']['vardag'] = [[mid, track_of(mid)] for mid in seq]
o['configVersion'] = cfg['version']
rows = lambda k: ',\n'.join('   ' + json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in o['systems'][k])
open(op, 'w').write('{\n "_comment": ' + json.dumps(o['_comment'], ensure_ascii=False) + ',\n "configVersion": ' + str(o['configVersion'])
                    + ',\n "systems": {\n  "vardag": [\n' + rows('vardag') + '\n  ],\n  "universitet": [\n' + rows('universitet') + '\n  ]\n }\n}\n')
print(f'Vardagssvenska: {len(seq)} moduler, varav {sum(1 for x in seq[:len(U["days"])] )} i början; {len(placed - set(before))} nya')
