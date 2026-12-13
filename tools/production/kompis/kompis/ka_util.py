"""Helpers for group A of Kompissvenska (T01–T03): register visualisation plan rows for the group's words."""
import json, os
from dsl import REPO
P = REPO + '/src/content/data/images/visualPlan.json'


def vplan(text=(), anim=(), symbol=(), image=()):
    """Set plan rows (kind text/animation/symbol/image, by manual) without running the whole visuals:plan."""
    raw = open(P).read()
    d = json.loads(raw)
    new = {}
    for kind, ids in (('text', text), ('animation', anim), ('symbol', symbol), ('scene', image)):
        for k in ids: new[k] = {'kind': kind, 'by': 'manual'}
    keys = list(d['plan'])
    for k, v in new.items():
        if k not in d['plan']:
            i = next((j for j, x in enumerate(keys) if x.lower() > k.lower()), len(keys)); keys.insert(i, k)
        d['plan'][k] = v
    out = '{\n"_comment":' + json.dumps(d['_comment'], ensure_ascii=False) + ',"plan":{' + ',\n'.join(
        json.dumps(k, ensure_ascii=False) + ':' + json.dumps(d['plan'][k], ensure_ascii=False, separators=(',', ':')) for k in keys) + '}}'
    if raw.endswith('\n'): out += '\n'
    open(P, 'w').write(out)


def rekey(e, key):
    """Give an entry made with a()/n()/v() its own key (homograph with another part of speech)."""
    old = e['id'][2:]
    e['id'] = 'e.' + key
    for sn in e['senses']: sn['id'] = sn['id'].replace(f's.{old}.', f's.{key}.', 1)
    inv = e.get('senseInventory') or {}
    if inv.get('coreSense'): inv['coreSense'] = inv['coreSense'].replace(f's.{old}.', f's.{key}.', 1)
    return e
