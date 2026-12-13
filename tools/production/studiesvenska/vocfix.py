"""Small helpers for the strict vocabulary check (Studiesvenska T02): rewrite single examples, the explanation
or the usage note of an existing sense in place. Idempotent; built on addsense.set_sense."""
import json, glob
from dsl import D
from addsense import set_sense

def sense(sid):
    for f in glob.glob(D + 'dictionary/*.json'):
        for e in json.load(open(f))['entries']:
            for s in e['senses']:
                if s['id'] == sid: return s
    raise SystemExit('saknar ' + sid)

def fix(sid, ex=None, expl=None, note=None, **fields):
    """ex={index (1-based): (sv, ja)}; expl/note=(sv, ja); other fields go straight to set_sense."""
    if ex:
        exs = sense(sid)['examples']
        for i, (sv, ja) in ex.items(): exs[i - 1] = {'sv': sv, 'ja': ja}
        fields['examples'] = exs
    if expl: fields['explanation'] = {'sv': expl[0], 'ja': expl[1]}
    if note: fields['usageNote'] = {'sv': note[0], 'ja': note[1]}
    return set_sense(sid, **fields)

def link(sid, *others, relation='related'):
    """Add synonyms links (contract K5: a confusable word that the explanation can no longer name with the
    strict vocabulary is linked instead)."""
    syn = list(sense(sid).get('synonyms', []))
    have = {x['senseId'] for x in syn}
    syn += [{'senseId': o, 'relation': relation} for o in others if o not in have]
    return set_sense(sid, synonyms=syn)
