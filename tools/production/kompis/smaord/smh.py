"""Helpers for the Småord & sambandsord scripts (etapp 7).

    from smh import textwords
    textwords('s.eftersom.1', ...)   # visualPlan: {"kind": "text", "by": "manual"} (idempotent, sorted insert)
"""
import json, os

R = os.environ.get('SWECHAN_REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
P = R + '/src/content/data/images/visualPlan.json'


def textwords(*sids):
    plan = json.load(open(P))
    items = list(plan['plan'].items())
    keys = [k for k, _ in items]
    for sid in sids:
        row = {'kind': 'text', 'by': 'manual'}
        if sid in plan['plan']:
            i = keys.index(sid)
            items[i] = (sid, row)
        else:
            i = next((j for j, k in enumerate(keys) if k > sid), len(keys))
            items.insert(i, (sid, row)); keys.insert(i, sid)
    plan['plan'] = dict(items)
    txt = json.dumps(plan, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"').replace('{"_comment"', '{\n"_comment"', 1)
    open(P, 'w').write(txt + '\n')
