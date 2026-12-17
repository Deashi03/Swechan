#!/usr/bin/env python3
"""Etapp 10: ger de nya tiomodulerna i Fortsättning, Fördjupning och Vardag 2–4 en plats under Kurser (samma regler som grundkurs/place_catalog.py i etapp 6).

- En ny modul (nytt ID) placeras i sin egen ämnesgrupp (compatibilityPlacements) om gruppen har plats
  (högst 8 moduler). Annars hamnar den i en ny ämnesgrupp i samma område (T07), en per område där det behövs.
- Katalogposter vars modul-ID blev en hänvisning (moduleAliases.json) slås ihop (mergedEntries) med
  tiomodulen som nu lär ut orden och visas inte längre.
- En koppling (links) betyder att modulen är postens lektion, med samma titel. När ett gammalt ID nu bär en
  tiomodul med annan titel blir posten sammanslagen med tiomodulen, och tiomodulen placeras där posten låg.
Idempotent. Kör: python3 tools/production/kurs2/place_catalog.py
"""
import json, os, collections, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
CAT = 'planning/catalog/swechan-catalog.v2.json'
MAP = 'src/content/data/catalog/publishedMapping.json'
cat = json.load(open(CAT))
mp = json.load(open(MAP))
COURSE_NAME = {'fortsattning': 'Fortsättning', 'vardag2': 'Vardag 2', 'fordjupning': 'Fördjupning', 'vardag3': 'Vardag 3', 'vardag4': 'Vardag 4'}
units = []
for c in COURSE_NAME:
    for u in json.load(open(f'tools/production/{c}/units.json'))['units']:
        u = dict(u); u['course'] = c; units.append(u)
aliases = json.load(open('src/content/data/moduleAliases.json'))['aliases']
mods = {}
for f in glob.glob('src/content/data/modules/*.json'):
    m = json.load(open(f)); mods[m['id']] = m
by_words = {tuple(w['senseId'] for w in m['words']): mid for mid, m in mods.items()}

NEW_GROUPS = json.load(open('tools/production/kurs2/new_groups.json')) if os.path.exists('tools/production/kurs2/new_groups.json') else {}
SIBLING = {}
REASON_SIB = 'Tiomodul i {c} (etapp 10) med ett nytt ID; ämnesgruppen {t} var full, så modulen ligger i den närliggande gruppen {g}.'
REASON = 'Tiomodul i {c} (etapp 10) med ett nytt ID; placerad i sin ämnesgrupp.'
REASON_NEW = 'Tiomodul i {c} (etapp 10) med ett nytt ID; ämnesgruppen {t} var full, så modulen ligger i {g}.'

# 1. merged entries: links to modules that are now aliases, or whose ID now holds a ten-word module
cat_mod = {m['catalogId']: m for m in cat['modules']}
merged = {e['catalogId']: e for e in mp.get('mergedEntries', [])}
keep = []
for l in mp['links']:
    if l['moduleId'] in aliases:
        merged[l['catalogId']] = {'catalogId': l['catalogId'], 'intoModuleId': aliases[l['moduleId']],
                                  'reason': f"Orden i {l['moduleId']} lärs ut i en tiomodul ({aliases[l['moduleId']]}) i etapp 10; den gamla modulen är en hänvisning."}
    elif mods[l['moduleId']]['titleSv'] != cat_mod[l['catalogId']]['titleSv']:
        # the ID now holds a ten-word module with other words and title: no longer the entry's lesson
        merged[l['catalogId']] = {'catalogId': l['catalogId'], 'intoModuleId': l['moduleId'],
                                  'reason': f"ID:t {l['moduleId']} bär nu en tiomodul i etapp 10, \u201d{mods[l['moduleId']]['titleSv']}\u201d,, som lär ut en del av orden som posten planerades för."}
        mp['compatibilityPlacements'].append({'moduleId': l['moduleId'], 'catalogCategoryId': cat_mod[l['catalogId']]['catalogCategoryId'],
                                              'overlapsCatalogIds': [l['catalogId']], 'reason': 'Tiomodul i etapp 10 som återanvänder ID:t från katalogposten; placerad där posten låg.'})
    else:
        keep.append(l)
mp['links'] = keep
mp['mergedEntries'] = sorted(merged.values(), key=lambda e: e['catalogId'])

# 2. placements for new modules
placed = {p['moduleId'] for p in mp['compatibilityPlacements']} | {l['moduleId'] for l in mp['links']}
count = collections.Counter(m['catalogCategoryId'] for m in cat['modules'] if m['catalogId'] not in merged)
for p in mp['compatibilityPlacements']:
    count[p['catalogCategoryId']] += 1
cats = {c['catalogCategoryId']: c for c in cat['categories']}
for un in units:
    mid = by_words.get(tuple(un['words']))
    if not mid or mid in placed:
        continue
    topic = un['topic']
    if count[topic] < 8:
        where, reason = topic, REASON.format(c=COURSE_NAME[un['course']])
    elif mid in SIBLING and count[SIBLING[mid]] < 8:
        where = SIBLING[mid]
        reason = REASON_SIB.format(c=COURSE_NAME[un['course']], t=f"{topic} ({cats[topic]['titleSv']})", g=f"{where} ({cats[where]['titleSv']})")
    else:
        area = un['area']
        groups = sorted((k for k in cats if cats[k].get('parentCatalogCategoryId') == area), key=lambda k: -int(k.split('-T')[1]))
        roomy = [k for k in groups if int(k.split('-T')[1]) >= 7 and count[k] < 8]
        if not roomy and len(groups) >= 8:  # no room for a new group in the menu: the emptiest group in the area
            roomy = sorted((k for k in groups if count[k] < 8), key=lambda k: count[k])[:1]
        if roomy:
            where = roomy[0]
            reason = REASON_NEW.format(c=COURSE_NAME[un['course']], t=f"{topic} ({cats[topic]['titleSv']})", g=f"{where} ({cats[where]['titleSv']})")
            mp['compatibilityPlacements'].append({'moduleId': mid, 'catalogCategoryId': where, 'overlapsCatalogIds': [], 'reason': reason})
            count[where] += 1; placed.add(mid); continue
        if area not in NEW_GROUPS:
            print(f'SAKNAS ny ämnesgrupp för {area}: {mid} ({mods[mid]["titleSv"]}) från {topic}'); continue
        where = None
        first = max(int(k.split('-T')[1]) for k in groups) + 1 if groups else 7
        for i, title in enumerate(NEW_GROUPS[area]):
            g = f'{area}-T{max(first, 7) + i:02d}'
            if max(first, 7) + i > 8: print(f'MENYN FULL {area}: {mid}'); break
            if g not in cats:
                c = {'catalogCategoryId': g, 'parentCatalogCategoryId': area, 'titleSv': title, 'titleJa': None}
                idx = max(i for i, x in enumerate(cat['categories']) if x['catalogCategoryId'].startswith(area + '-'))
                cat['categories'].insert(idx + 1, c)
                cats[g] = c
            if count[g] < 8: where = g; break
        if where is None: print(f'FULL {area}: {mid}'); continue
        assert count[where] < 8, f'{where} är full'
        reason = REASON_NEW.format(c=COURSE_NAME[un['course']], t=f"{topic} ({cats[topic]['titleSv']})", g=f"{where} ({cats[where]['titleSv']})")
    mp['compatibilityPlacements'].append({'moduleId': mid, 'catalogCategoryId': where, 'overlapsCatalogIds': [], 'reason': reason})
    count[where] += 1
    placed.add(mid)

if NEW_GROUPS and 'Etapp 10 (' not in cat['note']:
    cat['note'] += ' Etapp 10 (2026-12-17): nya ämnesgrupper för tiomodulerna i Fortsättning, Fördjupning och Vardag 2–4 där de ordinarie grupperna var fulla. Inga befintliga ID:n har ändrats.'
for path, data in ((CAT, cat), (MAP, mp)):
    raw = open(path).read()
    if raw.startswith('{"'):
        out = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    else:
        out = json.dumps(data, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2)
    open(path, 'w').write(out + ('\n' if raw.endswith('\n') else ''))
print(f"{len(placed)} placerade moduler; {len(mp['mergedEntries'])} sammanslagna poster")
for t in sorted({p['catalogCategoryId'] for p in mp['compatibilityPlacements']}):
    if count[t] > 8: print('FULL', t)
