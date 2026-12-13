"""Etapp 7: puts the two new subjects of Vardagssvenska into the catalogue and the configuration (idempotent).

- planning/catalog/swechan-catalog.v2.json: Kompissvenska (R02-A07, seven topic groups) and Småord & sambandsord
  (R02-A08, three topic groups) with one ten-word entry (targetWordCount 10) per module in plan.json.
  Catalogue IDs: SWC-MAN-07-TT-NN / SWC-MAN-08-TT-NN (NN = place in the topic group).
- src/content/data/tracks/systems.json: both subjects in the track Samtal & umgänge.
- tools/production/kompis/new_subjects.json: day k of each subject → module ID, for vardag1/order.py.
- tools/production/kompis/modules.json: per module its catalogue ID, recommendedOrder and previous module, for the
  module scripts (kmod() in km.py).
Run: python3 tools/production/kompis/catalog.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CAT = os.path.join(ROOT, 'planning', 'catalog', 'swechan-catalog.v2.json')
SYS = os.path.join(ROOT, 'src', 'content', 'data', 'tracks', 'systems.json')
plan = json.load(open(os.path.join(HERE, 'plan.json')))
AREA = {'kompissvenska': ('R02-A07', 'Kompissvenska', '{友達|ともだち}のスウェーデン{語|ご}', '07'),
        'smaord': ('R02-A08', 'Småord & sambandsord', '{小|ちい}さなことばとつなぎことば', '08')}
BASE = {'kompissvenska': 1160, 'smaord': 1170}  # recommendedOrder: after Kommunikation & samspel (R02-A05, up to 1157)

cat = json.load(open(CAT))
cats = [c for c in cat['categories'] if not c['catalogCategoryId'].startswith(('R02-A07', 'R02-A08'))]
mods = [m for m in cat['modules'] if not m['catalogCategoryId'].startswith(('R02-A07', 'R02-A08'))]
new_cats, new_mods, info, days = [], [], {}, {}
for subj, (area, title, titleJa, code) in AREA.items():
    new_cats.append({'catalogCategoryId': area, 'parentCatalogCategoryId': 'R02', 'titleSv': title, 'titleJa': titleJa})
    for t in [t for t in plan['topics'] if t['subject'] == subj]:
        new_cats.append({'catalogCategoryId': f"{area}-{t['topic']}", 'parentCatalogCategoryId': area, 'titleSv': t['titleSv'], 'titleJa': t['titleJa']})
    ms = sorted([m for m in plan['modules'] if m['subject'] == subj], key=lambda m: m['k'])
    place = {}
    prev = None
    for m in ms:
        place[m['topic']] = place.get(m['topic'], 0) + 1
        assert place[m['topic']] <= 8, (subj, m['topic'])
        cid = f"SWC-MAN-{code}-{m['topic'][1:]}-{place[m['topic']]:02d}"
        new_mods.append({'catalogId': cid, 'catalogCategoryId': f"{area}-{m['topic']}", 'titleSv': m['title'], 'titleJa': None,
                         'status': 'planned', 'targetWordCount': 10})
        mid = 'm.' + m['slug']
        info[mid] = {'subject': subj, 'k': m['k'], 'catalogId': cid, 'order': BASE[subj] + m['k'] / 100, 'prev': prev, 'day': m['day']}
        days.setdefault(subj, {})[str(m['k'])] = mid
        prev = mid
# the new areas come after R02-A06 in the category list
i = max(j for j, c in enumerate(cats) if c['catalogCategoryId'].startswith('R02')) + 1
cat['categories'] = cats[:i] + new_cats + cats[i:]
j = max(k for k, m in enumerate(mods) if m['catalogCategoryId'].startswith('R02')) + 1
cat['modules'] = mods[:j] + new_mods + mods[j:]
note = (' Etapp 7 (2026-12-13): Kompissvenska (R02-A07, sju ämnesgrupper, 47 tiomoduler) och Småord & sambandsord '
        '(R02-A08, tre ämnesgrupper, 18 tiomoduler) i Vardagssvenska. Inga befintliga ID:n har ändrats.')
if 'Etapp 7' not in cat['note']: cat['note'] += note
json.dump(cat, open(CAT, 'w'), ensure_ascii=False, separators=(',', ':'))

cfg = json.load(open(SYS))
samtal = next(t for s in cfg['systems'] if s['id'] == 'vardag' for t in s['tracks'] if t['id'] == 'samtal')
for area in ('R02-A07', 'R02-A08'):
    if not any(a['area'] == area for a in samtal['areas']): samtal['areas'].append({'area': area, 'priority': 3})
cfg['version'] = 3
if 'Version 3' not in cfg['_comment']:
    cfg['_comment'] += ' Version 3 (etapp 7): Kompissvenska (R02-A07) och Småord & sambandsord (R02-A08) i spåret Samtal & umgänge; Vardag 1 ligger först i Vardagssvenska (tools/production/vardag1/order.py).'
json.dump(cfg, open(SYS, 'w'), ensure_ascii=False, indent=1); open(SYS, 'a').write('\n')

json.dump(days, open(os.path.join(HERE, 'new_subjects.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(info, open(os.path.join(HERE, 'modules.json'), 'w'), ensure_ascii=False, indent=1)
print(f'{len(new_cats)} kategorier, {len(new_mods)} katalogposter')
