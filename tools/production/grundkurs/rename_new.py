"""Etapp 6: replaces the provisional IDs m.gk-NNN (order.json, prerequisites, aliases) with the IDs the module
scripts chose. Run after the scripts; idempotent. Then `npm run content:index`."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gk
D = gk.D
mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = (m, f)
by_words = {tuple(w['senseId'] for w in m['words']): k for k, (m, _) in mods.items() if len(m['words']) == 10}
ren = {}
for u in gk.UNITS['units']:
    if u['moduleId']: continue
    real = by_words.get(tuple(u['words']))
    if real and not real.startswith('m.gk-'): ren[f'm.gk-{u["n"]:03d}'] = real
op = os.path.join(D, 'tracks', 'order.json')
s = open(op).read()
s = re.sub(r'"(m\.gk-\d{3})"', lambda m: json.dumps(ren.get(m.group(1), m.group(1))), s)
open(op, 'w').write(s)
af = os.path.join(D, 'moduleAliases.json'); a = json.load(open(af))
a['aliases'] = {k: ren.get(v, v) for k, v in a['aliases'].items()}
json.dump(a, open(af, 'w'), ensure_ascii=False, indent=1)
for k, (m, f) in mods.items():
    pre = [ren.get(x, x) for x in m['prerequisites']]
    if pre != m['prerequisites']:
        m['prerequisites'] = pre
        with open(f, 'w') as fh: json.dump(m, fh, ensure_ascii=False, indent=1); fh.write('\n')
left = [u['n'] for u in gk.UNITS['units'] if not u['moduleId'] and f'm.gk-{u["n"]:03d}' in mods]
print(f'{len(ren)} nya ID:n på plats; {len(left)} moduler har ännu sitt provisoriska ID')
