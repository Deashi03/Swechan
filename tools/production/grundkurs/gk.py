"""Etapp 6: builder for the ten-word modules of the Grundkurs in Universitetsord.

    import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from gk import *
    fix('s.eld.1', defSv='…', examples=[{'sv': '…', 'ja': '…'}])        # rewrite a sense (idempotent)
    gk(12, 'material-och-amnen', 'Material och ämnen', '{材料|ざいりょう}と{物質|ぶっしつ}',
       descSv, descJa, 'B1', reading=(title, [paragraphs], [questions]), conv=(scenario, [points]))

The ten words, their order, the subject and the place on the ladder come from units.json (the frozen cut) and are
never written by hand. `ch`/`tf` build the questions exactly as in tools/production/dsl.py.
"""
import collections, datetime, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('SWECHAN_REPO', os.path.abspath(os.path.join(HERE, '..', '..', '..')))
D = os.path.join(REPO, 'src', 'content', 'data')
TODAY = os.environ.get('SWECHAN_DATE', datetime.date.today().isoformat())
UNITS = json.load(open(os.path.join(HERE, 'units.json')))


def ch(i, focus, prompt, opts, ex, exja=None, correct=None):
    """opts[0] is the correct answer; it is moved to position `correct` (default: by question number)."""
    k = correct if correct is not None else (int(i[1:]) * 3 + len(prompt)) % len(opts)
    o = list(opts[1:]); o.insert(k, opts[0])
    q = {"kind": "choice", "id": i, "focus": focus, "promptSv": prompt, "options": o, "correctIndex": k, "explanationSv": ex}
    if exja: q["explanationJa"] = exja
    return q


def tf(i, focus, st, correct, ex, exja=None):
    q = {"kind": "truefalse", "id": i, "focus": focus, "statementSv": st, "correct": correct, "explanationSv": ex}
    if exja: q["explanationJa"] = exja
    return q


# ---------------------------------------------------------------- senses
_index = None


def _sense_file():
    global _index
    if _index is None:
        _index = {}
        for f in glob.glob(os.path.join(D, 'dictionary', '*.json')):
            for e in json.load(open(f))['entries']:
                for s in e['senses']: _index[s['id']] = f
    return _index


def fix(sid, **fields):
    """Rewrite fields of an existing sense in place (idempotent). Field names as in the JSON: defSv, defJa,
    examples, explanation, usageNote, frame … A value None removes the field. Keep the meaning; Swedish and
    Japanese must say the same thing."""
    f = _sense_file().get(sid)
    if not f: sys.exit('okänd betydelse ' + sid)
    d = json.load(open(f), object_pairs_hook=collections.OrderedDict)
    for e in d['entries']:
        for s in e['senses']:
            if s['id'] != sid: continue
            for k, v in fields.items():
                if v is None: s.pop(k, None)
                else: s[k] = v
            with open(f, 'w') as fh: json.dump(d, fh, ensure_ascii=False, indent=1)
            return sid
    sys.exit('okänd betydelse ' + sid)


# ---------------------------------------------------------------- modules
def unit(n):
    return next(u for u in UNITS['units'] if u['n'] == n)


def module_id(n, slug=None):
    u = unit(n)
    return u['moduleId'] or ('m.' + slug if slug else f'm.gk-{n:03d}')


def _order_base():
    """Within a subject the ten-word modules come first on the ladder, in the plan's order."""
    lo = {}
    for f in glob.glob(os.path.join(D, 'modules', '*.json')):
        m = json.load(open(f))
        if any(m['id'] == u['moduleId'] for u in UNITS['units']): continue
        a = m['categoryId'][:7]
        lo[a] = min(lo.get(a, 1e9), m['recommendedOrder'])
    return lo


def _path(mid):
    return os.path.join(D, 'modules', mid[2:] + '.json')


def gk(n, slug, titleSv, titleJa, descSv, descJa, level, reading, conv, tags=None, factSources=None):
    u = unit(n)
    mid = module_id(n, slug)
    if not re.fullmatch(r'[a-z0-9-]+', slug): sys.exit(f'{slug}: bara a–z, 0–9 och bindestreck')
    # the provisional skeleton of a new module is replaced by the real one
    prov = _path(f'm.gk-{n:03d}')
    if not u['moduleId'] and os.path.exists(prov): os.remove(prov)
    al = json.load(open(os.path.join(D, 'moduleAliases.json')))['aliases']
    if mid in al: sys.exit(f'{mid} är en hänvisning till en gammal modul – välj en annan slug')
    if not u['moduleId'] and os.path.exists(_path(mid)):
        other = json.load(open(_path(mid)))
        if [w['senseId'] for w in other['words']] != u['words']: sys.exit(f'{mid} finns redan som en annan modul – välj en annan slug')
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


def _prereq(n):
    """Informational: the previous ten-word module in the same subject (the vocabulary check follows the path)."""
    u = unit(n)
    before = [x for x in UNITS['units'] if x['area'] == u['area'] and x['n'] < n]
    if not before: return []
    p = before[-1]
    if p['moduleId']: return [p['moduleId']]
    # a new module's ID is known once its script has run
    for f in glob.glob(os.path.join(D, 'modules', '*.json')):
        m = json.load(open(f))
        if [w['senseId'] for w in m['words']] == p['words']: return [m['id']]
    return []
