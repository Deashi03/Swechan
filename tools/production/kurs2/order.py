"""Etapp 10: lays out both systems in src/content/data/tracks/order.json with the cut courses in place.

Universitetsord: the first 275 steps (Grundkurs, frozen since etapp 6) as they are, without retired modules, then the
ten-word modules of Fortsättning and Fördjupning in the cut's order (n), then the old university modules that are
left, in the order they had. Vardagssvenska: the first 274 steps (Vardag 1, etapp 7) as they are, then Vardag 2,
Vardag 3 and Vardag 4 (n), then the
rest in the order it had (already sorted by when Universitetsord needs its words, vardag1/order.py + urgency.json),
except that a module that urgency.json (kurs2/demand.ts) says the university path needs earlier comes no later
than that. Idempotent; run after apply_cut.py and rename_new.py. Never recomputes the order with tracks:order.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k2

D = k2.D
ids = {json.load(open(f))['id'] for f in glob.glob(os.path.join(D, 'modules', '*.json'))}
by_words = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f))
    if len(m['words']) == 10: by_words[tuple(w['senseId'] for w in m['words'])] = m['id']
op = os.path.join(D, 'tracks', 'order.json')
o = json.load(open(op))
cfg = json.load(open(os.path.join(D, 'tracks', 'systems.json')))
mapping = json.load(open(os.path.join(D, 'catalog', 'publishedMapping.json')))
placements = {p['moduleId']: p['catalogCategoryId'] for p in mapping.get('compatibilityPlacements', [])}
BEFORE = os.path.join(k2.HERE, 'order_before.json')
if not os.path.exists(BEFORE):
    json.dump({k: [r[0] for r in v] for k, v in o['systems'].items()}, open(BEFORE, 'w'), indent=0)
before = json.load(open(BEFORE))
HEAD = {'universitet': 275, 'vardag': 274}

URG = os.path.join(k2.HERE, 'urgency.json')
urg = json.load(open(URG)) if os.path.exists(URG) else {}


def track_of(sid, mid):
    m = json.load(open(k2._path(mid)))
    topic = m['categoryId'] if re.fullmatch(r'R\d\d-A\d\d-T\d\d', m['categoryId']) else placements.get(mid)
    area, code = topic[:7], topic[8:]
    for t in next(s for s in cfg['systems'] if s['id'] == sid)['tracks']:
        for a in t['areas']:
            if a['area'] == area and ('topics' not in a or code in a['topics']): return t['id']
    sys.exit(f'{mid}: {topic} hör inte till {sid}')


for sid in ('universitet', 'vardag'):
    cs = [k2.Course(k) for k in k2.SYSTEM_COURSES[sid]]
    reused = {u['moduleId'] for C in cs for u in C.UNITS['units'] if u['moduleId']}
    retired = {r for C in cs for r in C.UNITS['retired']} - reused
    head = [x for x in before[sid][:HEAD[sid]] if x not in retired]
    if len(head) != HEAD[sid]: print(f'{sid}: {HEAD[sid] - len(head)} moduler i början har gått upp i en tiomodul')
    seq = list(head)
    for C in cs:
        for u in C.UNITS['units']:
            mid = u['moduleId'] or by_words.get(tuple(u['words'])) or C.PROV.format(u['n'])
            if mid not in ids: sys.exit(f'tiomodul {u["n"]} i {C.title} saknas ({mid}) – kör apply_cut.py')
            seq.append(mid)
    placed = set(seq)
    rest = [x for x in before[sid] if x not in placed and x not in retired]
    for x in rest:
        if x not in ids: sys.exit(f'{x} finns i den gamla ordningen men inte bland modulerna')
    start = len(seq)
    key = {x: min([start + i] + ([start + urg[x]] if sid == 'vardag' and urg.get(x) is not None else [])) for i, x in enumerate(rest)}
    seq += sorted(rest, key=lambda x: (key[x], rest.index(x)))
    o['systems'][sid] = [[x, track_of(sid, x)] for x in seq]
    print(f'{sid}: {len(seq)} moduler ({len(head)} i den första kursen, ' + ', '.join(f'{len(C.UNITS["units"])} i {C.title}' for C in cs) + f', {len(rest)} efter)')
rows = lambda k: ',\n'.join('   ' + json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in o['systems'][k])
open(op, 'w').write('{\n "_comment": ' + json.dumps(o['_comment'], ensure_ascii=False) + ',\n "configVersion": ' + str(o['configVersion'])
                    + ',\n "systems": {\n  "vardag": [\n' + rows('vardag') + '\n  ],\n  "universitet": [\n' + rows('universitet') + '\n  ]\n }\n}\n')
