"""Etapp 7 (docs/TRACKS_PLAN.md): freezes the cut of Vardag 1 in Vardagssvenska into ten-word modules.

Input: the plan's cut (plans/amnesspar/tva-system/units2.json + moduler-i-ordning.csv, the Vardag 1 rows), the
current content and demand.json (the everyday words the Grundkurs in Universitetsord already leans on).

What it does, in order:
1. Takes the plan's 209 ten-word modules of Vardag 1. Words that a ten-word module in Universitetsord already
   teaches (Studiesvenska, Grundkurs) leave; the gap is filled with the next words of the same subject.
2. Keeps the Grundkurs readable. Every word form the Grundkurs uses from Vardagssvenska must be taught by a
   Vardag 1 module that comes before the university step that needs it. A needed word that the plan puts later is
   swapped into a Vardag 1 module of the same topic group (else subject, else track) for that module's least
   needed word, at most three swaps per module.
3. Lays out the 274 days of Vardag 1: the new subjects (Kompissvenska, Småord & sambandsord) keep their days from
   the plan, and the ten-word modules take the other days in the plan's order, except that a module always comes
   in time for the university step that needs its words (earliest deadline first when a deadline is close).

Output: tools/production/vardag1/units.json – one row per ten-word module in path order (n), with its ten words,
where they come from, the module ID it gets, and the days of Vardag 1 – plus the old modules that are retired
(their ID becomes an alias) and the ones that stay because they hold words no other module teaches.

Run once: python3 tools/production/vardag1/cut.py [<plan dir>]. The result is committed; the module scripts read it.
"""
import csv, collections, glob, json, os, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
D = os.path.join(REPO, 'src', 'content', 'data')
HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/plans/amnesspar/tva-system'
MAXSWAP = 3
MAXRANK = 0  # swap only within the same topic group or subject; other needs are met by rewriting the Grundkurs sentence

mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m
title2id = {}
for k, m in mods.items(): title2id.setdefault(m['titleSv'], k)
senses = set()
lemma_of = {}
for f in glob.glob(os.path.join(D, 'dictionary', '*.json')):
    for e in json.load(open(f))['entries']:
        for s in e['senses']: senses.add(s['id']); lemma_of[s['id']] = e['lemma']

# --- the systems' tracks (systems.json): topic -> (system, track)
cfg = json.load(open(os.path.join(D, 'tracks', 'systems.json')))
def place(topic):
    area, code = topic[:7], topic[8:]
    for sy in cfg['systems']:
        for t in sy['tracks']:
            for a in t['areas']:
                if a['area'] == area and ('topics' not in a or code in a['topics']): return sy['id'], t['id']
    return None, None

order = json.load(open(os.path.join(D, 'tracks', 'order.json')))['systems']
uni_ten = set(w['senseId'] for mid, _ in order['universitet'] if mid in mods and len(mods[mid]['words']) == 10 for w in mods[mid]['words'])

u2 = json.load(open(os.path.join(PLAN, 'units2.json')))
rows = list(csv.DictReader(open(os.path.join(PLAN, 'moduler-i-ordning.csv'), encoding='utf-8-sig')))
v1 = [r for r in rows if r['system'] == 'Vardagssvenska' and r['kurs'] == 'Vardag 1']
assert len(v1) == 274
by_id = {u['id']: u for u in u2}
G = []
days = []  # the 274 days: ('unit', planId) or ('new', subject, k)
for day, r in enumerate(v1, 1):
    if r['typ'] == 'nytt ämne':
        subj, k = r['modul'].rsplit(' ', 1)
        days.append({'new': 'kompissvenska' if subj == 'Kompissvenska' else 'smaord', 'k': int(k)})
    else:
        u = json.loads(json.dumps(by_id[r['modul-id']])); u['planDay'] = day
        G.append(u); days.append({'plan': u['id']})
gids = set(u['id'] for u in G)

# --- 1. words already taught in Universitetsord leave; refill from later units of the same subject
later = collections.defaultdict(list)
for u in u2:
    if u['sys'] == 'V' and u['id'] not in gids: later[u['A']].extend(u['words'])
taken = set(w for u in G for w in u['words'] if w not in uni_ten and w in senses)
refilled = []
def refill(u):
    q = later[u['A']]
    while q and (q[0] in taken or q[0] in uni_ten or q[0] not in senses): q.pop(0)
    if not q: sys.exit(f"{u['id']}: inga fler ord i {u['A']}")
    w = q.pop(0); taken.add(w); return w
for u in G:
    keep = [w for w in u['words'] if w not in uni_ten and w in senses]
    while len(keep) < 10:
        w = refill(u); keep.append(w); refilled.append((w, u['id']))
    u['words'] = keep
    u['swapIn'] = []

# --- 2. the Grundkurs' everyday words come in time
dem = json.load(open(os.path.join(HERE, 'demand.json')))
deadline = {}  # sense -> first university step that needs it (only for senses we commit to teach in Vardag 1)
in_g = {w: u for u in G for w in u['words']}
plan_unit = {w: u for u in u2 for w in u['words']}
need_any = set(p for f in dem['forms'] for p in f['providers'])
swaps = []
unhosted = {}
for f in dem['forms']:
    provs = [p for p in f['providers'] if p in senses and p not in uni_ten]
    if not provs: continue
    have = [p for p in provs if p in in_g]
    if have:
        p = min(have, key=lambda x: in_g[x]['planDay'])
        deadline[p] = min(deadline.get(p, 10**9), f['step'])
        continue
    # swap the provider into a Vardag 1 unit: prefer a provider whose plan unit is everyday, then by topic closeness
    best = None
    for p in provs:
        pu = plan_unit.get(p)
        t = pu['T'] if pu and pu['sys'] == 'V' else None
        if t is None:
            # the plan teaches it in Universitetsord or not at all: use the everyday module that teaches it today
            src = next((mods[mid] for mid, _ in order['vardag'] if mid in mods and any(w['senseId'] == p for w in mods[mid]['words'])), None)
            t = src['categoryId'] if src and src['categoryId'].startswith('R') else (pu['T'] if pu else '')
        a = t[:7]
        tr = place(t)[1] if t else None
        for h in G:
            if len(h['swapIn']) >= MAXSWAP: continue
            rank = 0 if h['T'] == t else 1 if h['A'] == a else 2
            if rank > MAXRANK: continue
            # the host must be able to come in time: its plan day is a soft hint only
            key = (rank, len(h['swapIn']), abs(h['planDay'] - 2 * f['step']), h['planDay'])
            if best is None or key < best[0]: best = (key, p, h)
    if best is None:
        unhosted.setdefault(tuple(provs), []).append((f['form'], f['step'])); continue
    _, p, h = best
    out_w = None
    for w in reversed(h['words']):
        if w in h['swapIn'] or w in deadline or w in need_any or lemma_of[w].lower() in h['title'].lower(): continue
        out_w = w; break
    if out_w is None:
        print('inget ord att byta ut i', h['id'], 'för', p); continue
    h['words'][h['words'].index(out_w)] = p
    h['swapIn'].append(p)
    del in_g[out_w]; in_g[p] = h; taken.discard(out_w); taken.add(p)
    deadline[p] = min(deadline.get(p, 10**9), f['step'])
    swaps.append({'in': p, 'out': out_w, 'unit': h['id'], 'form': f['form'], 'step': f['step']})

for u in G:
    ds = [deadline[w] for w in u['words'] if w in deadline]
    u['deadline'] = min(ds) if ds else None

# --- 3. the days: the new subjects keep theirs; the units take the rest in plan order, in time for their deadline
free = [i for i, d in enumerate(days) if 'plan' in d]   # 0-based day indexes for units
rest = sorted(G, key=lambda u: u['planDay'])
layout = {}
for slot_i, day in enumerate(free):
    pos = day + 1  # vardag step = day number in Vardag 1; the university step with the same number comes right after
    left_slots = free[slot_i:]
    # tight: a unit whose deadline leaves no more free days than units that must fit before it
    tight = None
    for u in sorted([x for x in rest if x['deadline']], key=lambda x: x['deadline']):
        slots_before = sum(1 for s in left_slots if s + 1 <= u['deadline'])
        need = sum(1 for x in rest if x['deadline'] and x['deadline'] <= u['deadline'])
        if need >= slots_before: tight = u; break
    pick = tight or rest[0]
    rest.remove(pick)
    layout[day] = pick
late = [(u['id'], d + 1, u['deadline']) for d, u in layout.items() if u['deadline'] and d + 1 > u['deadline']]

# --- sources, IDs, retired modules (as in grundkurs/cut.py)
seqG = [layout[d] for d in sorted(layout)]
allw = [w for u in seqG for w in u['words']]
assert all(len(u['words']) == 10 for u in seqG)
assert len(allw) == len(set(allw)), 'ett ord i två tiomoduler'
mods_of = collections.defaultdict(list)
for k, m in mods.items():
    for w in m['words']: mods_of[w['senseId']].append(k)
gw = set(allw)
cand = set()
for u in seqG:
    for t, n in u['sources']:
        if t in title2id: cand.add(title2id[t])
    if u['id'] in mods: cand.add(u['id'])
vard = set(mid for mid, _ in order['vardag'])
cand = {c for c in cand if c in vard and len(mods[c]['words']) != 10}
while True:
    stay = set(gw) | uni_ten
    for k, m in mods.items():
        if k not in cand: stay |= set(w['senseId'] for w in m['words'])
    keep = {c for c in cand if any(w['senseId'] not in stay for w in mods[c]['words'])}
    if not keep: break
    cand -= keep
retired = cand
kept_holders = sorted({title2id[t] for u in seqG for t, _ in u['sources'] if t in title2id} & vard - retired)

units = []
for n, u in enumerate(seqG, 1):
    mid = u['id'] if (u['id'] in mods and u['id'] in retired) else None
    src = collections.Counter()
    for w in u['words']:
        for k in mods_of[w]:
            if k in vard: src[k] += 1
    sy, tr = place(u['T'])
    assert sy == 'vardag', (u['id'], u['T'])
    units.append({'n': n, 'area': u['A'], 'topic': u['T'], 'track': tr, 'kind': u['kind'], 'planId': u['id'],
                  'moduleId': mid, 'workTitle': u['title'], 'words': u['words'], 'swappedIn': u['swapIn'],
                  'deadline': u['deadline'], 'sources': [[k, c] for k, c in src.most_common()]})
n_of = {u['planId']: u['n'] for u in units}
day_rows = []
for i, d in enumerate(days):
    if 'new' in d: day_rows.append({'day': i + 1, 'new': d['new'], 'k': d['k']})
    else: day_rows.append({'day': i + 1, 'unit': n_of[layout[i]['id']]})

alias = {}
for k in sorted(retired):
    best = None
    for u in units:
        c = sum(1 for w in mods[k]['words'] if w['senseId'] in set(u['words']))
        if c and (best is None or c > best[0]): best = (c, u['n'])
    alias[k] = best[1] if best else None
reused = {u['moduleId'] for u in units if u['moduleId']}
aliases = {k: v for k, v in alias.items() if k not in reused}
assert not [k for k, v in aliases.items() if v is None]

out = {'_comment': 'Etapp 7: omskärningen av Vardag 1 i Vardagssvenska, frusen 2026-12-13 ur planens units2.json (plans/amnesspar/tva-system) '
       'med cut.py. units: tiomodulerna i vägens ordning (n) med sina tio ord; swappedIn = ord som Grundkursen behöver och som '
       'flyttats in för att komma i tid; deadline = det första universitetssteget som behöver ett av orden. moduleId null = '
       'modulen får ett nytt ID när titeln är skriven. days: Vardag 1:s 274 dagar (tiomodul n eller nytt ämne). retired: gamla '
       'moduler vars ord nu lärs ut i tiomodulerna; deras ID blir en hänvisning (aliases, värdet är tiomodulens n). keptHolders: '
       'gamla moduler som står kvar eftersom de har ord som ingen annan modul lär ut.',
       'units': units, 'days': day_rows, 'retired': sorted(retired), 'aliases': aliases, 'keptHolders': kept_holders,
       'refilled': refilled, 'swaps': swaps,
       'grundkursRewrite': [{'senses': list(k), 'forms': [x[0] for x in v], 'step': min(x[1] for x in v)} for k, v in unhosted.items()]}
json.dump(out, open(os.path.join(HERE, 'units.json'), 'w'), ensure_ascii=False, indent=1)
print(f'{len(units)} tiomoduler, {sum(1 for u in units if u["moduleId"])} behåller ett gammalt ID, {len(retired)} gamla moduler går upp '
      f'({len(aliases)} hänvisningar), {len(kept_holders)} står kvar; {len(refilled)} ord påfyllda, {len(swaps)} ord flyttade in för Grundkursen; '
      f'{len(unhosted)} behov utan värd (Grundkursens mening skrivs om); {len(late)} moduler för sent: {late[:10]}')
