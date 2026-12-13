"""Shows a ten-word module of the Vardag 1: python3 tools/production/vardag1/show.py <n> [<n> …]

The unit (subject, place, old title, where the words come from) and its ten words with everything the
vocabulary check reads: definition, examples, explanation, usage note, frame and the other senses of the headword.
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vd

entries = {}
sense = {}
for f in glob.glob(os.path.join(vd.D, 'dictionary', '*.json')):
    for e in json.load(open(f))['entries']:
        entries[e['id']] = (e, os.path.basename(f))
        for s in e['senses']: sense[s['id']] = e['id']
mods = {}
for f in glob.glob(os.path.join(vd.D, 'modules', '*.json')):
    m = json.load(open(f)); mods[m['id']] = m
by_words = {tuple(w['senseId'] for w in m['words']): k for k, m in mods.items() if len(m['words']) == 10}

for a in sys.argv[1:]:
    u = vd.unit(int(a))
    mid = u['moduleId'] or by_words.get(tuple(u['words'])) or f'm.vd-{u["n"]:03d}'
    cur = mods.get(mid, {})
    print(f'=== tiomodul {u["n"]} · {u["track"]} · ämne {u["area"]} · ämnesgrupp {u["topic"]} · {u["kind"]} · modul-ID {mid}'
          + ('' if u['moduleId'] else ' (nytt ID väljs med slug i vd())'))
    print(f'arbetstitel: {u["workTitle"]} · nuvarande titel: {cur.get("titleSv")} · ord från: {", ".join(f"{k} ({c})" for k, c in u["sources"])}')
    day = next(d['day'] for d in vd.UNITS['days'] if d.get('unit') == u['n'])
    print(f'dag {day} i Vardag 1' + (f' · inflyttade ord som Grundkursen behöver: {", ".join(u["swappedIn"])}' if u['swappedIn'] else ''))
    same = [m['id'] for m in mods.values() if m['id'] != mid and m['titleSv'] in (u['workTitle'], cur.get('titleSv'))]
    if same: print(f'OBS: titeln används redan av {", ".join(same)} – välj en annan titel')
    for i, sid in enumerate(u['words'], 1):
        e, f = entries[sense[sid]]
        s = next(x for x in e['senses'] if x['id'] == sid)
        print(f'\n{i}. {sid} · {e["lemma"]} ({e["pos"]}, {s.get("level", e["level"])}) · {f} · ja: {s["ja"]}')
        print(f'   defSv: {s["defSv"]}\n   defJa: {s["defJa"]}')
        for k, x in enumerate(s['examples'], 1): print(f'   ex{k}: {x["sv"]} | {x["ja"]}')
        if s.get('explanation'): print(f'   förklaring: {s["explanation"]["sv"]}\n      ja: {s["explanation"]["ja"]}')
        if s.get('usageNote'): print(f'   usageNote: {s["usageNote"]["sv"]}')
        if s.get('frame'): print(f'   frame: {s["frame"]}')
        for o in e['senses']:
            if o['id'] != sid:
                print(f'   annan betydelse {o["id"]}: {o["defSv"]}' + ''.join(f' | ex: {x["sv"]}' for x in o['examples']))
    print()
