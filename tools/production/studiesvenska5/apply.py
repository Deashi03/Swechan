"""Etapp 11c, del 1: skriver femordsmodulerna, katalogen, kopplingen, ordningen och exemplen.

  python3 tools/production/studiesvenska5/apply.py          (från repots rot)

Idempotent: läser de ursprungliga tiomodulerna ur git (grenen före delningen, ORIGIN nedan), så att
skriptet kan köras om efter ändringar i texterna (texts*.py) eller exemplen (examples*.py).
Kör sedan `npm run content:index && npm run content:version` och kontrollerna.
"""
import json, os, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plan import SPLIT, sid
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
os.chdir(ROOT)
ORIGIN = '1928da659'  # 1.14 (PR 163) – de 28 tiomodulerna som de var

def git_json(path):
    return json.loads(subprocess.check_output(['git', 'show', f'{ORIGIN}:{path}']))

def dump(path, obj, indent=1):
    with open(path, 'w') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=indent) + '\n')

TEXTS = {}
for f in sorted(glob.glob(os.path.join(HERE, 'texts*.py'))):
    ns = {}
    exec(open(f).read(), ns)
    TEXTS.update(ns['T'])
EXAMPLES = {}
for f in sorted(glob.glob(os.path.join(HERE, 'examples*.py'))):
    ns = {}
    exec(open(f).read(), ns)
    EXAMPLES.update(ns['X'])

def question(q):
    # ('c', id, focus, prompt, [options], correctIndex, explSv, explJa) | ('t', id, focus, statement, bool, explSv, explJa)
    if q[0] == 'c':
        _, i, focus, prompt, opts, ci, es, ej = q
        return {'kind': 'choice', 'id': i, 'focus': focus, 'promptSv': prompt, 'options': opts, 'correctIndex': ci, 'explanationSv': es, 'explanationJa': ej}
    _, i, focus, st, ok, es, ej = q
    return {'kind': 'truefalse', 'id': i, 'focus': focus, 'statementSv': st, 'correct': ok, 'explanationSv': es, 'explanationJa': ej}

olds = list(SPLIT)
# A menu screen shows at most eight choices: each of the four topic groups keeps its first four pairs (eight
# modules), and pairs 5–7 move to a new topic group T05–T08 (six modules).
NEW_GROUPS = {
    'R08-A07-T01': ('R08-A07-T05', 'Ordning och tolkning'),
    'R08-A07-T02': ('R08-A07-T06', 'Sammanhang och villkor'),
    'R08-A07-T03': ('R08-A07-T07', 'Resultat och slutsatser'),
    'R08-A07-T04': ('R08-A07-T08', 'Läsa och lära sig'),
}
def group_of(old):
    g = 'R08-A07-T0%d' % (olds.index(old) // 7 + 1)
    return NEW_GROUPS[g][0] if olds.index(old) % 7 >= 4 else g
chain = []  # module ids in path order
for old in olds:
    chain += [old, SPLIT[old][1][0]]

modules = {}
for k, old in enumerate(olds):
    src = git_json(f'src/content/data/modules/{old[2:]}.json')
    active = {w['senseId']: w['active'] for w in src['words']}
    a_words, (bid, b_words) = SPLIT[old]
    for half, mid, words in (('A', old, a_words), ('B', bid, b_words)):
        m = json.loads(json.dumps(src))
        m['id'] = mid
        m['words'] = [{'senseId': sid(w), 'active': active[sid(w)]} for w in words]
        pos = chain.index(mid)
        m['prerequisites'] = [chain[pos - 1]] if pos else []
        m['recommendedOrder'] = src['recommendedOrder'] + (0.5 if half == 'B' else 0)
        m['practiceRounds'] = 2
        m['categoryId'] = group_of(old)
        t = TEXTS.get(mid)
        if t:
            m['titleSv'], m['titleJa'] = t['title']
            m['descriptionSv'], m['descriptionJa'] = t['desc']
            if 'level' in t: m['level'] = t['level']
            m['reading'] = {'titleSv': t['reading'][0], 'paragraphs': t['reading'][1], 'questions': [question(q) for q in t['questions']]}
            m['conversation'] = {'scenarioSv': t['conv'][0], 'discussionPoints': t['conv'][1]}
        elif half == 'B':
            m['titleSv'] = m['titleSv'] + ' (B)'
        # key order as in the other modules
        order = ['id', 'contentVersion', 'updatedAt', 'titleSv', 'titleJa', 'descriptionSv', 'descriptionJa', 'categoryId', 'tags', 'level', 'prerequisites', 'related', 'recommendedOrder', 'practiceRounds', 'words', 'reading', 'conversation', 'standard']
        m = {key: m[key] for key in order if key in m}
        modules[mid] = m
        dump(f'src/content/data/modules/{mid[2:]}.json', m)

# Catalogue: the 28 entries keep their module (half A) and now plan five words.
cat_path = 'planning/catalog/swechan-catalog.v2.json'
cat = git_json(cat_path)
link = {l['moduleId']: l['catalogId'] for l in git_json('src/content/data/catalog/publishedMapping.json')['links']}
by_cat = {link[o]: o for o in olds}
for e in cat['modules']:
    if e['catalogId'] in by_cat:
        e['targetWordCount'] = 5
        e['catalogCategoryId'] = group_of(by_cat[e['catalogId']])
        e['titleSv'] = modules[by_cat[e['catalogId']]]['titleSv']
cats = []
for c in cat['categories']:
    cats.append(c)
    if c['catalogCategoryId'] in NEW_GROUPS:
        nid, title = NEW_GROUPS[c['catalogCategoryId']]
        cats.append({'catalogCategoryId': nid, 'parentCatalogCategoryId': 'R08-A07', 'titleSv': title, 'titleJa': None})
for c in cats:
    if c['catalogCategoryId'] == 'R08-A07': c['titleSv'] = 'Grundsvenska'  # produktägaren 2026-12-17
cat['categories'] = cats
with open(cat_path, 'w') as f:
    f.write(json.dumps(cat, ensure_ascii=False, separators=(',', ':')))

# Mapping: the new halves are placed in their topic group (no catalogue entry of their own).
map_path = 'src/content/data/catalog/publishedMapping.json'
mp = git_json(map_path)
for old in olds:
    bid = SPLIT[old][1][0]
    mp['compatibilityPlacements'].append({'moduleId': bid, 'catalogCategoryId': modules[old]['categoryId'], 'overlapsCatalogIds': [link[old]],
        'reason': f'Femordsmodul i Studiesvenska (etapp 11c), andra halvan av tiomodulen {old}; placerad i sin ämnesgrupp.'})
dump(map_path, mp, 2)

# Order: Studiesvenska keeps its lead days (first and every third university day); the other modules keep their order.
order_path = 'src/content/data/tracks/order.json'
order = git_json(order_path)
uni = order['systems']['universitet']
lead = set(olds)
rest = [r for r in uni if r[0] not in lead]
sv = [[mid, 'studier'] for mid in chain]
first, every = 1, int(os.environ.get("SV_EVERY", "3"))
out, i, j, slot = [], 0, 0, 1
while i < len(sv) or j < len(rest):
    if i < len(sv) and (slot == first or (slot > first and (slot - first) % every == 0)):
        out.append(sv[i]); i += 1
    else:
        out.append(rest[j]); j += 1
    slot += 1
order['systems']['universitet'] = out
rows = lambda s: ',\n'.join('   ' + json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in order['systems'][s])
with open(order_path, 'w') as f:
    f.write('{\n "_comment": ' + json.dumps(order['_comment'], ensure_ascii=False) + ',\n "configVersion": ' + str(order['configVersion']) + ',\n "systems": {\n  "vardag": [\n' + rows('vardag') + '\n  ],\n  "universitet": [\n' + rows('universitet') + '\n  ]\n }\n}\n')

# Examples: at least three per sense; the new ones come after the existing ones.
# The existing examples are read from git (ORIGIN), so a rerun never keeps an example that was since replaced.
if EXAMPLES:
    for f in glob.glob('src/content/data/dictionary/*.json'):
        d = json.load(open(f))
        orig = {}
        if any(s['id'] in EXAMPLES for e in d['entries'] for s in e['senses']):
            orig = {s['id']: s['examples'] for e in git_json(f)['entries'] for s in e['senses']}
        changed = False
        for e in d['entries']:
            for s in e['senses']:
                if s['id'] in EXAMPLES:
                    s['examples'] = orig[s['id']] + [{'sv': sv_, 'ja': ja} for sv_, ja in EXAMPLES[s['id']]]
                    changed = True
        if changed:
            dump(f, d)
print(f'{len(modules)} moduler, {len(TEXTS)} texter, {len(EXAMPLES)} betydelser med nya exempel.')
