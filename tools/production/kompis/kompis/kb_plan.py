"""Visual plan rows for Kompissvenska group B (T04/T05): only this group's rows, without re-running visuals:plan.
vplan(text=[...], scene=[...], symbol=[...], animation=[...]) – idempotent; an existing row keeps its other fields."""
import json, os
REPO = os.environ.get('SWECHAN_REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')))
P = REPO + '/src/content/data/images/visualPlan.json'


def vplan(text=(), scene=(), symbol=(), animation=()):
    raw = open(P).read()
    d = json.loads(raw)
    new = {}
    for kind, ids in (('text', text), ('scene', scene), ('symbol', symbol), ('animation', animation)):
        for k in ids:
            row = dict(d['plan'].get(k, {}))
            row['kind'] = kind; row['by'] = 'manual'
            if kind == 'text': row.pop('waiver', None)
            new[k] = row
    keys = list(d['plan'])
    for k, v in new.items():
        if k not in d['plan']:
            i = next((j for j, x in enumerate(keys) if x.lower() > k.lower()), len(keys)); keys.insert(i, k)
        d['plan'][k] = v
    out = '{\n"_comment":' + json.dumps(d['_comment'], ensure_ascii=False) + ',"plan":{' + ',\n'.join(
        json.dumps(k, ensure_ascii=False) + ':' + json.dumps(d['plan'][k], ensure_ascii=False, separators=(',', ':')) for k in keys) + '}}'
    if raw.endswith('\n'): out += '\n'
    open(P, 'w').write(out)


def vis(rows):
    """Register the pictures of kompisB.ts (motif prefix kmb) with tools/production/vis.py.
    rows: (key, group, flags) with key = sense key ('kille' → s.kille.1, 'garva.2' → s.garva.2) and flags a string
    of q (quiz), s (symbol), a (animated); or a dict with extra fields (waiver, confusableWith)."""
    import re, subprocess, sys, tempfile
    spec = []
    for r in rows:
        key, group, flags = r[:3]
        extra = r[3] if len(r) > 3 else {}
        sid = f's.{key}' if re.search(r'\.\d+$', key) else f's.{key}.1'
        e = {'senseId': sid, 'motif': 'kmb.' + key, 'group': 'kmb-' + group, 'quiz': 'q' in flags and 's' not in flags,
             'plan': 'symbol' if 's' in flags else 'scene'}
        if 's' in flags: e['symbol'] = True
        if 'a' in flags: e['animated'] = True
        e.update(extra)
        spec.append(e)
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(spec, f, ensure_ascii=False); f.close()
    subprocess.run([sys.executable, os.path.join(REPO, 'tools/production/vis.py'), f.name], check=True)
