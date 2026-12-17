"""Etapp 6 (docs/TRACKS_PLAN.md): freezes the cut of the Grundkurs in Universitetsord into ten-word modules.

Input: the plan's cut (plans/amnesspar/tva-system/units2.json + moduler-i-ordning.csv, Grundkurs rows) and the
current content. Output: tools/production/grundkurs/units.json – one row per ten-word module with its ten words,
the old modules the words come from, the module ID it gets and the catalogue entry it takes over – plus the old
modules that are retired (their ID becomes an alias) and the ones that stay because they hold words no other
module teaches.

Run once: python3 tools/production/grundkurs/cut.py <plan dir>. The result is committed; the module scripts read it.
"""
import csv, collections, glob, json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
D = os.path.join(REPO, 'src', 'content', 'data')
PLAN = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/plans/amnesspar/tva-system'

mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m
title2id = {m['titleSv']: k for k, m in mods.items()}
senses = set()
for f in glob.glob(os.path.join(D, 'dictionary', '*.json')):
    for e in json.load(open(f))['entries']:
        for s in e['senses']: senses.add(s['id'])

u2 = json.load(open(os.path.join(PLAN, 'units2.json')))
rows = list(csv.DictReader(open(os.path.join(PLAN, 'moduler-i-ordning.csv'), encoding='utf-8-sig')))
gk_ids = [r['modul-id'] for r in rows if r['system'] == 'Universitetsord' and r['kurs'] == 'Grundkurs' and r['typ'] != 'nytt ämne']
by_id = {u['id']: u for u in u2}
G = [json.loads(json.dumps(by_id[i])) for i in gk_ids]
gset = set(gk_ids)

# Words Studiesvenska (1.8) already teaches leave the cut; the gap is filled with the next words of the same subject.
sv = set(w['senseId'] for m in mods.values() if m['categoryId'].startswith('R08-A07') for w in m['words'])
later = collections.defaultdict(list)  # area -> words of the units after the Grundkurs, in ladder order
for u in u2:
    if u['sys'] == 'U' and u['id'] not in gset:
        later[u['A']].extend(u['words'])
taken = set(w for u in G for w in u['words'] if w not in sv)
moved = []
for u in G:
    keep = [w for w in u['words'] if w not in sv]
    while len(keep) < 10:
        q = later[u['A']]
        while q and (q[0] in taken or q[0] in sv or q[0] not in senses): q.pop(0)
        if not q: sys.exit(f"{u['id']}: inga fler ord i {u['A']}")
        w = q.pop(0); keep.append(w); taken.add(w); moved.append((w, u['id']))
    u['words'] = keep
assert all(len(u['words']) == 10 for u in G)
allw = [w for u in G for w in u['words']]
assert len(allw) == len(set(allw)), 'ett ord i två tiomoduler'
missing = [w for w in allw if w not in senses]
assert not missing, missing

# Which old modules the words come from (every module that lists the word), and the main source of each unit.
mods_of = collections.defaultdict(list)
for k, m in mods.items():
    for w in m['words']: mods_of[w['senseId']].append(k)
gw = set(allw)

# Old modules that the ten-word modules replace: the plan's sources plus modules whose ID a unit reuses.
cand = set()
for u in G:
    for t, n in u['sources']:
        if t in title2id: cand.add(title2id[t])
    if u['id'] in mods: cand.add(u['id'])
cand = {c for c in cand if not mods[c]['categoryId'].startswith('R08-A07')}
# An old module can be retired only if every word in it is still taught somewhere: in a ten-word module or in a module that stays.
while True:
    stay_words = set(gw) | sv
    for k, m in mods.items():
        if k not in cand: stay_words |= set(w['senseId'] for w in m['words'])
    keep = {c for c in cand if any(w['senseId'] not in stay_words for w in mods[c]['words'])}
    if not keep: break
    cand -= keep
retired = cand
kept_holders = sorted({title2id[t] for u in G for t, _ in u['sources'] if t in title2id} - retired - set(k for k in mods if mods[k]['categoryId'].startswith('R08-A07')))

# Module IDs: a unit keeps the old ID when that module is retired (its content is replaced); otherwise it gets a new ID later.
units = []
for n, u in enumerate(G, 1):
    mid = u['id'] if (u['id'] in mods and u['id'] in retired) else None
    src = collections.Counter()
    for w in u['words']:
        for k in mods_of[w]:
            if k in retired or k in kept_holders: src[k] += 1
    units.append({'n': n, 'area': u['A'], 'topic': u['T'], 'track': u['track'], 'kind': u['kind'], 'planId': u['id'],
                  'moduleId': mid, 'workTitle': u['title'], 'words': u['words'], 'sources': [[k, c] for k, c in src.most_common()]})

# Retired modules point to the unit that took most of their words (ties: the earliest unit).
alias = {}
for k in sorted(retired):
    best = None
    for u in units:
        c = sum(1 for w in mods[k]['words'] if w['senseId'] in set(u['words']))
        if c and (best is None or c > best[0]): best = (c, u['n'])
    alias[k] = best[1] if best else None
reused = {u['moduleId'] for u in units if u['moduleId']}
aliases = {k: v for k, v in alias.items() if k not in reused}
orphan_alias = [k for k, v in aliases.items() if v is None]
assert not orphan_alias, orphan_alias

out = {'_comment': 'Etapp 6: omskärningen av Grundkursen i Universitetsord, frusen ' + '2026-12-12 ur planens units2.json (plans/amnesspar/tva-system). '
       'units: tiomodulerna i planens ordning (n), med sina tio ord. moduleId null = modulen får ett nytt ID när titeln är skriven. '
       'retired: gamla moduler vars ord nu lärs ut i tiomodulerna; deras ID blir en hänvisning (aliases, värdet är tiomodulens n). '
       'keptHolders: gamla moduler som står kvar eftersom de har ord som ingen annan modul lär ut.',
       'units': units, 'retired': sorted(retired), 'aliases': aliases, 'keptHolders': kept_holders,
       'movedForStudiesvenska': moved}
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'units.json'), 'w'), ensure_ascii=False, indent=1)
print(f'{len(units)} tiomoduler, {sum(1 for u in units if u["moduleId"])} behåller ett gammalt ID, {len(retired)} gamla moduler går upp i tiomodulerna '
      f'({len(aliases)} blir hänvisningar), {len(kept_holders)} står kvar, {len(moved)} ord flyttade in efter Studiesvenska')
