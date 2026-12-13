"""Etapp 10 (docs/TRACKS_PLAN.md): freezes the cut of the next course in both systems – Fortsättning in
Universitetsord and Vardag 2 in Vardagssvenska – into ten-word modules.

Input: the plan's cut (plans/amnesspar/tva-system/units2.json + moduler-i-ordning.csv, the rows of the two courses)
and the current content. Same method as grundkurs/cut.py and vardag1/cut.py:
1. Takes the plan's 274 ten-word modules of each course, in the plan's order. Words that a ten-word module already
   teaches (Studiesvenska, Grundkurs, Vardag 1, Kompissvenska, Småord & sambandsord) leave, and so do Fortsättning's
   words in Vardag 2; the gap is filled with the next words of the same subject later on the plan's ladder (then the
   subject's old modules, then the same track; words of earlier courses are taught already and are skipped).
2. Old modules whose words are all taught somewhere else afterwards are retired: a unit takes over the ID of its plan
   module when that module is retired, the others become aliases to the unit that took most of their words. Old
   modules with words that no other module teaches stay (keptHolders).

Output: tools/production/fortsattning/units.json and tools/production/vardag2/units.json – one row per ten-word module
in path order (n). Run once: python3 tools/production/kurs2/cut.py [<plan dir>]. The result is committed.
"""
import csv, collections, glob, json, os, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
D = os.path.join(REPO, 'src', 'content', 'data')
PROD = os.path.join(REPO, 'tools', 'production')
PLAN = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/plans/amnesspar/tva-system'
COURSES = [('fortsattning', 'Universitetsord', 'Fortsättning', 'universitet', 'U'),
           ('vardag2', 'Vardagssvenska', 'Vardag 2', 'vardag', 'V')]

mods = {}
for f in glob.glob(os.path.join(D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m
title2id = {}
for k, m in mods.items(): title2id.setdefault(m['titleSv'], k)
senses = set()
for f in glob.glob(os.path.join(D, 'dictionary', '*.json')):
    for e in json.load(open(f))['entries']:
        for s in e['senses']: senses.add(s['id'])
cfg = json.load(open(os.path.join(D, 'tracks', 'systems.json')))
first_module = cfg['order']['first']


def place(topic):
    area, code = topic[:7], topic[8:]
    for sy in cfg['systems']:
        for t in sy['tracks']:
            for a in t['areas']:
                if a['area'] == area and ('topics' not in a or code in a['topics']): return sy['id'], t['id']
    return None, None


order = json.load(open(os.path.join(D, 'tracks', 'order.json')))['systems']
in_order = {sid: set(mid for mid, _ in order[sid]) for sid in order}
ten_mods = {k for k, m in mods.items() if len(m['words']) == 10}
taught = set(w['senseId'] for k in ten_mods for w in mods[k]['words'])

u2 = json.load(open(os.path.join(PLAN, 'units2.json')))
by_id = {u['id']: u for u in u2}
rows = list(csv.DictReader(open(os.path.join(PLAN, 'moduler-i-ordning.csv'), encoding='utf-8-sig')))
mods_of = collections.defaultdict(list)
for k, m in mods.items():
    for w in m['words']: mods_of[w['senseId']].append(k)

results = {}
for key, sysname, kurs, sid, code in COURSES:
    R = [r for r in rows if r['system'] == sysname and r['kurs'] == kurs]
    assert len(R) == 274 and all(r['typ'] != 'nytt ämne' for r in R), (kurs, len(R))
    # the units that follow the course in the plan, in case a track runs out of words (Matematik ends in Fortsättning)
    after = [r['modul-id'] for r in rows[rows.index(R[-1]) + 1:] if r['system'] == sysname and r['typ'] != 'nytt ämne']
    plan_ids = [r['modul-id'] for r in R]
    dropped = []

    def cut(ids):
        G = [json.loads(json.dumps(by_id[i])) for i in ids]
        gids = set(ids)
        later_a = collections.defaultdict(list); later_t = collections.defaultdict(list)
        for u in u2:
            if u['sys'] == code and u['id'] not in gids:
                later_a[u['A']].extend(u['words']); later_t[u['track']].extend(u['words'])
        # third source: the words of the subject's old modules (the plan put some shared words in other subjects)
        old_a = collections.defaultdict(list)
        for k in sorted((k for k in in_order[sid] if k not in ten_mods), key=lambda k: mods[k]['recommendedOrder']):
            old_a[mods[k]['categoryId'][:7]].extend(w['senseId'] for w in mods[k]['words'])
        taken = set(w for u in G for w in u['words'] if w not in taught and w in senses)
        refilled = []

        def take(q):
            while q and (q[0] in taken or q[0] in taught or q[0] not in senses): q.pop(0)
            return q.pop(0) if q else None
        for u in G:
            keep = [w for w in u['words'] if w not in taught and w in senses]
            while len(keep) < 10:
                w = take(later_a[u['A']]) or take(old_a[u['A']]) or take(later_t[u['track']])
                if not w: return u, None
                keep.append(w); taken.add(w); refilled.append((w, u['id']))
            u['words'] = keep
        return G, refilled
    while True:
        G, refilled = cut(plan_ids)
        if refilled is not None: break
        # the track has run out: its last unit in the course leaves (its words go back to the pool), and the next
        # unit of another track in the plan takes the day
        tr = G['track']
        out_id = [i for i in plan_ids if by_id[i]['track'] == tr][-1]
        plan_ids.remove(out_id); dropped.append(out_id)
        nxt = next(i for i in after if i not in plan_ids and by_id[i]['track'] != tr and i not in dropped)
        plan_ids.append(nxt)
        print(f'{kurs}: {tr} har inte ord nog, {out_id} utgår och {nxt} tar platsen')
    allw = [w for u in G for w in u['words']]
    assert all(len(u['words']) == 10 for u in G)
    assert len(allw) == len(set(allw)), 'ett ord i två tiomoduler'
    results[key] = (G, refilled, sid, dropped)
    taught |= set(allw)  # Vardag 2 does not take Fortsättning's words

# old modules that the units replace, per system (retirement needs all ten-word words, both courses)
for key, sysname, kurs, sid, code in COURSES:
    G, refilled, _, dropped = results[key]
    cand = set()
    for u in G:
        for t, n in u['sources']:
            if t in title2id: cand.add(title2id[t])
        if u['id'] in mods: cand.add(u['id'])
    cand = {c for c in cand if c in in_order[sid] and c not in ten_mods and c != first_module}
    while True:
        stay = set(taught)
        for k, m in mods.items():
            if k not in cand: stay |= set(w['senseId'] for w in m['words'])
        keep = {c for c in cand if any(w['senseId'] not in stay for w in mods[c]['words'])}
        if not keep: break
        cand -= keep
    retired = cand
    kept = sorted({title2id[t] for u in G for t, _ in u['sources'] if t in title2id} & in_order[sid] - retired - ten_mods)
    units = []
    for n, u in enumerate(G, 1):
        mid = u['id'] if (u['id'] in mods and u['id'] in retired) else None
        src = collections.Counter()
        for w in u['words']:
            for k in mods_of[w]:
                if k in in_order[sid] and k not in ten_mods: src[k] += 1
        sy, tr = place(u['T'])
        assert sy == sid, (u['id'], u['T'], sy)
        units.append({'n': n, 'area': u['A'], 'topic': u['T'], 'track': tr, 'kind': u['kind'], 'planId': u['id'],
                      'moduleId': mid, 'workTitle': u['title'], 'words': u['words'],
                      'sources': [[k, c] for k, c in src.most_common()]})
    alias = {}
    for k in sorted(retired):
        best = None
        for u in units:
            c = sum(1 for w in mods[k]['words'] if w['senseId'] in set(u['words']))
            if c and (best is None or c > best[0]): best = (c, u['n'])
        alias[k] = best[1] if best else None
    reused = {u['moduleId'] for u in units if u['moduleId']}
    aliases = {k: v for k, v in alias.items() if k not in reused}
    orphan = [k for k, v in aliases.items() if v is None]
    assert not orphan, orphan
    kursname = dict((c[0], c[2]) for c in COURSES)[key]
    out = {'_comment': f'Etapp 10: omskärningen av {kursname}, frusen 2026-12-13 ur planens units2.json (plans/amnesspar/tva-system) '
           'med tools/production/kurs2/cut.py. units: tiomodulerna i vägens ordning (n) med sina tio ord. moduleId null = modulen '
           'får ett nytt ID när titeln är skriven. retired: gamla moduler vars ord nu lärs ut i tiomodulerna; deras ID blir en '
           'hänvisning (aliases, värdet är tiomodulens n). keptHolders: gamla moduler som står kvar eftersom de har ord som '
           'ingen annan modul lär ut. droppedPlanUnits: planens tiomoduler som utgick eftersom spåret inte hade ord nog (nästa tiomodul i planen tog dagen). refilled: ord som fyllde upp en tiomodul när ord redan lärdes ut i en tidigare kurs.',
           'course': key, 'system': sid, 'units': units, 'retired': sorted(retired), 'aliases': aliases,
           'keptHolders': kept, 'refilled': refilled, 'droppedPlanUnits': dropped}
    os.makedirs(os.path.join(PROD, key), exist_ok=True)
    json.dump(out, open(os.path.join(PROD, key, 'units.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{kursname}: {len(units)} tiomoduler, {sum(1 for u in units if u["moduleId"])} behåller ett gammalt ID, '
          f'{len(retired)} gamla moduler går upp ({len(aliases)} hänvisningar), {len(kept)} står kvar, {len(refilled)} ord påfyllda; '
          f'spår: {dict(collections.Counter(u["track"] for u in units))}')
