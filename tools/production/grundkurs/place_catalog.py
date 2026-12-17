#!/usr/bin/env python3
"""Etapp 6: ger Grundkursens nya tiomoduler en plats under Kurser.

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
units = json.load(open('tools/production/grundkurs/units.json'))['units']
aliases = json.load(open('src/content/data/moduleAliases.json'))['aliases']
mods = {}
for f in glob.glob('src/content/data/modules/*.json'):
    m = json.load(open(f)); mods[m['id']] = m
by_words = {tuple(w['senseId'] for w in m['words']): mid for mid, m in mods.items()}

NEW_GROUPS = {
    'R03-A01': 'Demokrati i praktiken',
    'R03-A04': 'Studier i praktiken',
    'R04-A01': 'Vardagsliv genom historien',
    'R06-A01': 'Mer om tal och former',
    'R06-A03': 'Krafter, vågor och ljud',
    'R05-A06': 'Europa och Norden',
}
# own group full: a sibling group in the same area where the subject fits (chosen by hand)
SIBLING = {
    'm.material-varme-och-blandningar': 'R06-A04-T06',      # Laboratoriekemi
    'm.molekyler-och-kemiska-reaktioner': 'R06-A04-T03',    # Kemiska reaktioner
    'm.alkalimetaller-och-halogener': 'R06-A04-T04',        # Syror, baser & lösningar (alkali)
    'm.svarstid-och-fordrojning': 'R07-A01-T03',            # Internet & webben
    'm.energi-i-kroppens-celler': 'R06-A05-T05',            # Människans fysiologi
    'm.fel-undantag-och-felsokning': 'R07-A02-T03',         # Mjukvaruarkitektur
    'm.att-fylla-i-ett-formular': 'R07-A02-T04',            # Data & algoritmer
    'm.lonsamhet-och-bokslut': 'R03-A03-T05',               # Marknadsekonomi
    'm.bolagets-agare-och-ledning': 'R03-A03-T06',          # Banker & investeringar
    'm.elektromagneter-i-vardagen': 'R07-A03-T02',          # Elektroniska apparater
    'm.transistorer-och-kopplingsscheman': 'R07-A03-T06',   # Styrning & automation
    'm.idiom-i-vardagen': 'R08-A01-T03',                    # Berättande & texttyper
    'm.flera-sprak-i-samma-familj': 'R08-A01-T06',          # Svenska språkhistorien
    'm.hogtider-genom-aret': 'R04-A03-T05',                 # Judendom & andra traditioner (högtider i flera traditioner)
    'm.lag-praxis-och-doktrin': 'R03-A02-T04',              # Domstolar & rättegång
}
REASON_SIB = 'Tiomodul i Grundkursen (etapp 6) med ett nytt ID; ämnesgruppen {t} var full, så modulen ligger i den närliggande gruppen {g}.'
REASON = 'Tiomodul i Grundkursen (etapp 6) med ett nytt ID; placerad i sin ämnesgrupp.'
REASON_NEW = 'Tiomodul i Grundkursen (etapp 6) med ett nytt ID; ämnesgruppen {t} var full, så modulen ligger i {g}.'

# 1. merged entries: links to modules that are now aliases, or whose ID now holds a ten-word module
cat_mod = {m['catalogId']: m for m in cat['modules']}
merged = {e['catalogId']: e for e in mp.get('mergedEntries', [])}
keep = []
for l in mp['links']:
    if l['moduleId'] in aliases:
        merged[l['catalogId']] = {'catalogId': l['catalogId'], 'intoModuleId': aliases[l['moduleId']],
                                  'reason': f"Orden i {l['moduleId']} lärs ut i Grundkursens tiomodul {aliases[l['moduleId']]} (etapp 6); den gamla modulen är en hänvisning."}
    elif mods[l['moduleId']]['titleSv'] != cat_mod[l['catalogId']]['titleSv']:
        # the ID now holds a ten-word module with other words and title: no longer the entry's lesson
        merged[l['catalogId']] = {'catalogId': l['catalogId'], 'intoModuleId': l['moduleId'],
                                  'reason': f"ID:t {l['moduleId']} bär nu Grundkursens tiomodul \u201d{mods[l['moduleId']]['titleSv']}\u201d (etapp 6), som lär ut en del av orden som posten planerades för."}
        mp['compatibilityPlacements'].append({'moduleId': l['moduleId'], 'catalogCategoryId': cat_mod[l['catalogId']]['catalogCategoryId'],
                                              'overlapsCatalogIds': [l['catalogId']], 'reason': 'Tiomodul i Grundkursen (etapp 6) som återanvänder ID:t från katalogposten; placerad där posten låg.'})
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
        where = f'{area}-T07'
        if where not in cats:
            if area not in NEW_GROUPS:
                print(f'SAKNAS ny ämnesgrupp för {area}: {mid} ({mods[mid]["titleSv"]}) från {topic}'); continue
            c = {'catalogCategoryId': where, 'parentCatalogCategoryId': area, 'titleSv': NEW_GROUPS[area], 'titleJa': None}
            idx = max(i for i, x in enumerate(cat['categories']) if x['catalogCategoryId'].startswith(area + '-'))
            cat['categories'].insert(idx + 1, c)
            cats[where] = c
        assert count[where] < 8, f'{where} är full'
        reason = REASON_NEW.format(t=f"{topic} ({cats[topic]['titleSv']})", g=f"{where} ({cats[where]['titleSv']})")
    mp['compatibilityPlacements'].append({'moduleId': mid, 'catalogCategoryId': where, 'overlapsCatalogIds': [], 'reason': reason})
    count[where] += 1
    placed.add(mid)

if 'etapp 6' not in cat['note']:
    cat['note'] += (' Etapp 6 (2026-12-13): sex nya ämnesgrupper (T07 i R03-A01, R03-A04, R04-A01, R05-A06, R06-A01, R06-A03) för Grundkursens '
                    'tiomoduler där de ordinarie grupperna var fulla. Inga befintliga ID:n har ändrats.')
for path, data in ((CAT, cat), (MAP, mp)):
    raw = open(path).read()
    if raw.startswith('{"'):
        out = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    else:
        out = json.dumps(data, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2)
    open(path, 'w').write(out + ('\n' if raw.endswith('\n') else ''))
new = [c for c in cat['categories'] if c['catalogCategoryId'].endswith('-T07') and c['parentCatalogCategoryId'] in NEW_GROUPS]
print(f"{len(placed)} placerade moduler; {len(mp['mergedEntries'])} sammanslagna poster; nya ämnesgrupper: {[c['catalogCategoryId'] for c in new]}")
for t in sorted({p['catalogCategoryId'] for p in mp['compatibilityPlacements']}):
    if count[t] > 8: print('FULL', t)
