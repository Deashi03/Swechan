"""accept.py for matching sheets (art:blind --match): a medium answer that picked the right picture is accepted
unless the reviewer says another picture fits too.
usage: accept_match.py <blind-dir>  → prints comma list of senseIds"""
import glob, json, re, sys
d = sys.argv[1]; key = json.load(open(d + '/key.json'))
lem = {}
for f in glob.glob('src/content/data/dictionary/*.json'):
    for e in json.load(open(f))['entries']:
        for s in e['senses']: lem[s['id']] = e['lemma']
acc = []
for f in glob.glob(d + '/answers_*.json'):
    for m, items in json.load(open(f)).items():
        k = key.get(m)
        if not k or k.get('method') != 'match': continue
        for sid, n in k['words'].items():
            r = items.get(lem.get(sid, ''), {})
            if r.get('conf') == 'medium' and r.get('pick') == n and not re.search(r'equal|lika|same|interchang|also|could|overlap|fits|swap|vague|generic|unclear', r.get('problem', ''), re.I):
                acc.append(sid)
print(','.join(acc))
