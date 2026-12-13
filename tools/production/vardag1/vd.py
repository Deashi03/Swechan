"""Etapp 7: builder for the ten-word modules of Vardag 1 in Vardagssvenska (same API as grundkurs/gk.py).

    import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from vd import *
    fix('s.eld.1', defSv='…', examples=[{'sv': '…', 'ja': '…'}])        # rewrite a sense (idempotent)
    vd(12, 'vanliga-gronsaker', 'Vanliga grönsaker', '{身近|みぢか}な{野菜|やさい}',
       descSv, descJa, 'A2', reading=(title, [paragraphs], [questions]), conv=(scenario, [points]))

The ten words, their order, the subject and the place on the path come from units.json (the frozen cut) and are
never written by hand. `ch`/`tf`/`fix` are the Grundkurs builder's.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'grundkurs'))
import gk as _gk
from gk import ch, tf, fix, D, TODAY  # noqa: F401 (re-exported for the module scripts)

UNITS = json.load(open(os.path.join(HERE, 'units.json')))
PROV = 'm.vd-{:03d}'


def unit(n):
    return next(u for u in UNITS['units'] if u['n'] == n)


def module_id(n, slug=None):
    u = unit(n)
    return u['moduleId'] or ('m.' + slug if slug else PROV.format(n))


def _path(mid):
    return os.path.join(D, 'modules', mid[2:] + '.json')


def _all_modules():
    import glob
    for f in glob.glob(os.path.join(D, 'modules', '*.json')):
        yield json.load(open(f))


def _id_of_words(words):
    for m in _all_modules():
        if [w['senseId'] for w in m['words']] == words: return m['id']
    return None


def _prereq(n):
    """Informational: the previous ten-word module in the same subject (the vocabulary check follows the path)."""
    u = unit(n)
    before = [x for x in UNITS['units'] if x['area'] == u['area'] and x['n'] < n]
    if not before: return []
    p = before[-1]
    if p['moduleId']: return [p['moduleId']]
    got = _id_of_words(p['words'])
    return [got] if got else []


def vd(n, slug, titleSv, titleJa, descSv, descJa, level, reading, conv, tags=None, factSources=None):
    u = unit(n)
    mid = module_id(n, slug)
    if not re.fullmatch(r'[a-z0-9-]+', slug): sys.exit(f'{slug}: bara a–z, 0–9 och bindestreck')
    prov = _path(PROV.format(n))
    if not u['moduleId'] and os.path.exists(prov): os.remove(prov)
    al = json.load(open(os.path.join(D, 'moduleAliases.json')))['aliases']
    if mid in al: sys.exit(f'{mid} är en hänvisning till en gammal modul – välj en annan slug')
    if not u['moduleId'] and os.path.exists(_path(mid)):
        other = json.load(open(_path(mid)))
        if [w['senseId'] for w in other['words']] != u['words']: sys.exit(f'{mid} finns redan som en annan modul – välj en annan slug')
    for m in _all_modules():
        if m['id'] != mid and m['titleSv'] == titleSv and m.get('words') and [w['senseId'] for w in m['words']] != u['words']:
            sys.exit(f'Titeln "{titleSv}" har redan modulen {m["id"]} – välj en annan titel')
    old = json.load(open(_path(mid))) if os.path.exists(_path(mid)) else {}
    title, paras, qs = reading
    scen, points = conv
    lo = json.load(open(os.path.join(HERE, 'order_base.json')))
    m = {"id": mid, "contentVersion": old.get('contentVersion', 1), "updatedAt": TODAY, "titleSv": titleSv, "titleJa": titleJa,
         "descriptionSv": descSv, "descriptionJa": descJa, "categoryId": u['topic'],
         "tags": tags or old.get('tags') or [], "level": level, "prerequisites": _prereq(n), "related": [],
         "recommendedOrder": lo[u['area']] - 1 + n / 1000,
         "words": [{"senseId": w, "active": True} for w in u['words']],
         "reading": {"titleSv": title, "paragraphs": paras, "questions": qs},
         "conversation": {"scenarioSv": scen, "discussionPoints": points}, "standard": 2}
    if factSources:
        m['reading']['factSources'] = [f if isinstance(f, (str, dict)) else {"text": f[0], "source": f[1], "checked": TODAY, "recheck": f[2] if len(f) > 2 else "årligen"} for f in factSources]
    with open(_path(mid), 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')
    print(f'{mid}: tiomodul {n} ({u["track"]}, {u["topic"]})')
    return mid
