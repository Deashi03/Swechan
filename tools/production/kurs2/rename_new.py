"""Etapp 10: replaces the provisional IDs m.fo-NNN, m.fd-NNN, m.v2-NNN … (order.json, prerequisites, aliases) with the IDs the
module scripts chose. Run after the scripts; idempotent. Then `npm run content:index`."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k2
D = k2.D
mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = (m, f)
by_words = {tuple(w['senseId'] for w in m['words']): k for k, (m, _) in mods.items() if len(m['words']) == 10}
ren = {}
left = []
for key in k2.COURSES:
    C = k2.Course(key)
    for u in C.UNITS['units']:
        if u['moduleId']: continue
        real = by_words.get(tuple(u['words']))
        prov = C.PROV.format(u['n'])
        if real and real != prov: ren[prov] = real
        elif prov in mods: left.append(prov)
op = os.path.join(D, 'tracks', 'order.json')
s = open(op).read()
s = re.sub(r'"(m\.(?:fo|fd|v2|v3|v4)-\d{3})"', lambda m: json.dumps(ren.get(m.group(1), m.group(1))), s)
open(op, 'w').write(s)
af = os.path.join(D, 'moduleAliases.json'); a = json.load(open(af))
a['aliases'] = {k: ren.get(v, v) for k, v in a['aliases'].items()}
json.dump(a, open(af, 'w'), ensure_ascii=False, indent=1)
for k, (m, f) in mods.items():
    pre = [ren.get(x, x) for x in m['prerequisites']]
    if pre != m['prerequisites']:
        m['prerequisites'] = pre
        with open(f, 'w') as fh: json.dump(m, fh, ensure_ascii=False, indent=1); fh.write('\n')
print(f'{len(ren)} nya ID:n på plats; {len(left)} moduler har ännu sitt provisoriska ID')
