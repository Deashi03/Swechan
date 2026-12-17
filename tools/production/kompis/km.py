"""Etapp 7: builder for the modules of Kompissvenska and Småord & sambandsord (the DSL of tools/production/dsl.py).

    import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from km import *
    E = [x('tja', 'interjection', 'A2', s(...), inv='SO'), ...]          # new entries, as in the DSL
    kmod('tja-och-laget', titleJa, descSv, descJa, 'A2', words, reading, conv, E)

The title, catalogue entry, recommendedOrder and the prerequisite (the previous module of the subject) come from
tools/production/kompis/modules.json (catalog.py). `words` are the ten senseIds in the plan's order; a suffix '*'
makes a word passive (recognised, not practised in writing). After writing, the order of Vardagssvenska is laid out
again so that path:check sees the module on its day.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from dsl import *  # noqa: F401,F403
import dsl as _dsl
from addsense import add_sense, set_label, set_sense  # noqa: F401

INFO = json.load(open(os.path.join(HERE, 'modules.json')))
PLAN = {('m.' + m['slug']): m for m in json.load(open(os.path.join(HERE, 'plan.json')))['modules']}


def kmod(slug, titleJa, descSv, descJa, level, words, reading, conv, entries, tags=None, factSources=None, related=None):
    mid = 'm.' + slug
    if mid not in INFO: sys.exit(f'{mid} finns inte i modules.json – använd planens slug')
    i = INFO[mid]
    if len(words) != 10: sys.exit(f'{mid}: {len(words)} ord – en tiomodul har exakt tio')
    plan_old = [w['w'] for w in PLAN[mid]['words'] if w['w'].startswith('s.')]
    missing = [w for w in plan_old if w not in [x.rstrip('*') for x in words]]
    if missing: print(f'OBS {mid}: planens betydelser saknas bland orden: {missing} (förklara i rapporten)')
    prereq = [i['prev']] if i['prev'] else []
    prereq = [_dsl.prev(p) for p in prereq]
    _dsl.TAGS[:] = tags or (['vardag', 'samtal'] if i['subject'] == 'kompissvenska' else ['grammatik', 'samtal'])
    _dsl.module(slug, i['catalogId'], titleJa, descSv, descJa, level, prereq, words, reading, conv, entries, i['order'],
                related=related, factSources=factSources)
    subprocess.run([sys.executable, os.path.join(HERE, '..', 'vardag1', 'order.py')], check=True, stdout=subprocess.DEVNULL)
    return mid
