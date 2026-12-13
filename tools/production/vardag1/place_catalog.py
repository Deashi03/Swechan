#!/usr/bin/env python3
"""Etapp 7: ger Vardag 1:s nya tiomoduler en plats under Kurser (samma regler som grundkurs/place_catalog.py i etapp 6).

- En ny modul (nytt ID) placeras i sin egen ämnesgrupp (compatibilityPlacements) om gruppen har plats
  (högst 8 moduler). Annars hamnar den i en ny ämnesgrupp i samma område (T07), en per område där det behövs.
- Katalogposter vars modul-ID blev en hänvisning (moduleAliases.json) slås ihop (mergedEntries) med
  tiomodulen som nu lär ut orden och visas inte längre.
- En koppling (links) betyder att modulen är postens lektion, med samma titel. När ett gammalt ID nu bär en
  tiomodul med annan titel blir posten sammanslagen med tiomodulen, och tiomodulen placeras där posten låg.
Idempotent. Kör: python3 tools/production/grundkurs/place_catalog.py
"""
import json, os, collections, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
CAT = 'planning/catalog/swechan-catalog.v2.json'
MAP = 'src/content/data/catalog/publishedMapping.json'
cat = json.load(open(CAT))
mp = json.load(open(MAP))
units = json.load(open('tools/production/vardag1/units.json'))['units']
aliases = json.load(open('src/content/data/moduleAliases.json'))['aliases']
mods = {}
for f in glob.glob('src/content/data/modules/*.json'):
    m = json.load(open(f)); mods[m['id']] = m
by_words = {tuple(w['senseId'] for w in m['words']): mid for mid, m in mods.items()}

NEW_GROUPS = {   # area → titles of new groups T07, T08 (a group holds at most 8 modules)
    'R01-A01': ['Hemma i vardagen'], 'R01-A02': ['Mat i vardagen', 'Måltider med andra'],
    'R01-A03': ['Kläder i vardagen'], 'R01-A04': ['Saker som händer i vardagen'], 'R01-A05': ['Handla i vardagen'],
    'R01-A06': ['På väg i vardagen'], 'R02-A01': ['Kroppen i rörelse'], 'R02-A02': ['Sjuk och frisk i vardagen'],
    'R02-A03': ['Känslor i vardagen'], 'R02-A04': ['Vänner och fester', 'Par och familj i vardagen'],
    'R02-A05': ['Prata, ringa och skriva'], 'R02-A06': ['Livet i vardagen'], 'R03-A03': ['Pengar i vardagen'],
    'R03-A05': ['Staden i vardagen'], 'R05-A02': ['Väder i vardagen'], 'R07-A01': ['Datorn i vardagen'],
    'R08-A04': ['Matcher och spel'], 'R05-A06': ['Europa och Norden', 'Kartor och vägar'], 'R08-A05': ['Spel med vänner'], 'R08-A06': ['Ute i naturen'],
}
SIBLING = {}
REASON_SIB = 'Tiomodul i Vardag 1 (etapp 7) med ett nytt ID; ämnesgruppen {t} var full, så modulen ligger i den närliggande gruppen {g}.'
REASON = 'Tiomodul i Vardag 1 (etapp 7) med ett nytt ID; placerad i sin ämnesgrupp.'
REASON_NEW = 'Tiomodul i Vardag 1 (etapp 7) med ett nytt ID; ämnesgruppen {t} var full, så modulen ligger i {g}.'

# 1. merged entries: links to modules that are now aliases, or whose ID now holds a ten-word module
cat_mod = {m['catalogId']: m for m in cat['modules']}
merged = {e['catalogId']: e for e in mp.get('mergedEntries', [])}
keep = []
for l in mp['links']:
    if l['moduleId'] in aliases:
        merged[l['catalogId']] = {'catalogId': l['catalogId'], 'intoModuleId': aliases[l['moduleId']],
                                  'reason': f"Orden i {l['moduleId']} lärs ut i Vardag 1:s tiomodul {aliases[l['moduleId']]} (etapp 7); den gamla modulen är en hänvisning."}
    elif mods[l['moduleId']]['titleSv'] != cat_mod[l['catalogId']]['titleSv']:
        # the ID now holds a ten-word module with other words and title: no longer the entry's lesson
        merged[l['catalogId']] = {'catalogId': l['catalogId'], 'intoModuleId': l['moduleId'],
                                  'reason': f"ID:t {l['moduleId']} bär nu Vardag 1:s tiomodul \u201d{mods[l['moduleId']]['titleSv']}\u201d (etapp 7), som lär ut en del av orden som posten planerades för."}
        mp['compatibilityPlacements'].append({'moduleId': l['moduleId'], 'catalogCategoryId': cat_mod[l['catalogId']]['catalogCategoryId'],
                                              'overlapsCatalogIds': [l['catalogId']], 'reason': 'Tiomodul i Vardag 1 (etapp 7) som återanvänder ID:t från katalogposten; placerad där posten låg.'})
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
        where, reason = topic, REASON
    elif mid in SIBLING and count[SIBLING[mid]] < 8:
        where = SIBLING[mid]
        reason = REASON_SIB.format(t=f"{topic} ({cats[topic]['titleSv']})", g=f"{where} ({cats[where]['titleSv']})")
    else:
        area = un['area']
        if area not in NEW_GROUPS:
            print(f'SAKNAS ny ämnesgrupp för {area}: {mid} ({mods[mid]["titleSv"]}) från {topic}'); continue
        where = None
        for i, title in enumerate(NEW_GROUPS[area]):
            g = f'{area}-T{7 + i:02d}'
            if g not in cats:
                c = {'catalogCategoryId': g, 'parentCatalogCategoryId': area, 'titleSv': title, 'titleJa': None}
                idx = max(i for i, x in enumerate(cat['categories']) if x['catalogCategoryId'].startswith(area + '-'))
                cat['categories'].insert(idx + 1, c)
                cats[g] = c
            if count[g] < 8: where = g; break
        if where is None: print(f'FULL {area}: {mid}'); continue
        assert count[where] < 8, f'{where} är full'
        reason = REASON_NEW.format(t=f"{topic} ({cats[topic]['titleSv']})", g=f"{where} ({cats[where]['titleSv']})")
    mp['compatibilityPlacements'].append({'moduleId': mid, 'catalogCategoryId': where, 'overlapsCatalogIds': [], 'reason': reason})
    count[where] += 1
    placed.add(mid)

if NEW_GROUPS and 'Etapp 7 (' not in cat['note']:
    cat['note'] += ' Etapp 7 (2026-12-13): nya ämnesgrupper (T07, i två områden även T08) för Vardag 1:s tiomoduler där de ordinarie grupperna var fulla, och områdena R02-A07 Kompissvenska och R02-A08 Småord & sambandsord. Inga befintliga ID:n har ändrats.'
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
