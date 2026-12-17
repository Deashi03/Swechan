#!/usr/bin/env python3
"""Etapp 7 (Vardag 1, samma som grundkurs/rewire_prereqs.py i etapp 6): förkunskaper som pekade på en omskuren modul pekar nu på modulerna som lär ut dess ord.

En äldre modul M med förkunskapen P byggde sina texter på P:s ord. När P:s ID har återanvänts för en
tiomodul (eller blivit en hänvisning) lär P ut andra ord. Skriptet ersätter då P med de moduler som i dag
lär ut P:s gamla ord (tiomoduler, Studiesvenska eller en kvarstående modul), och P:s gamla förkunskaper, utan dubbletter.
Gamla ord läses ur indexet före omskärningen (git: ac4ea3fe, etapp 6, eller --old <fil>).
Idempotent: listan räknas alltid fram ur förkunskaperna före omskärningen.
Normalt ersätts P bara med modulerna som lär ut P:s egna gamla ord; tools/production/vardag1/minimize_prereqs.ts
lägger sedan till de få moduler som texterna behöver ur P:s gamla förkunskapskedja (--full tar med hela kedjan).
Kör: python3 tools/production/vardag1/rewire_prereqs.py [--old moduleIndex.json] [--full | --bare]
     npx vite-node tools/production/vardag1/minimize_prereqs.ts
"""
import json, os, subprocess, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
u = json.load(open('tools/production/vardag1/units.json'))
changed_ids = set(u['retired']) | set(u['aliases'])
if '--old' in sys.argv:
    old = json.load(open(sys.argv[sys.argv.index('--old') + 1]))
else:
    old = json.loads(subprocess.check_output(['git', 'show', 'ac4ea3fe:src/content/data/moduleIndex.json']))
old_words = {m['id']: [w['senseId'] for w in m['words']] for m in old['modules']}

files = {}
for f in glob.glob('src/content/data/modules/*.json'):
    m = json.load(open(f))
    files[m['id']] = (f, m)
# who teaches a sense now (first module by recommendedOrder)
holder = {}
for mid, (f, m) in sorted(files.items(), key=lambda kv: kv[1][1].get('recommendedOrder', 1e9)):
    for w in m['words']:
        holder.setdefault(w['senseId'], mid)

FULL = '--full' in sys.argv
BARE = '--bare' in sys.argv  # drop the retired prerequisite; minimize_prereqs.ts adds what the texts need
old_pre = {m['id']: m.get('prerequisites', []) for m in old['modules']}
memo = {}
def replacement(p, seen=()):
    """Modules that now teach what the old P taught, including what P's old prerequisites taught."""
    if p in memo:
        return memo[p]
    out = []
    for q in (old_pre.get(p, []) if FULL else []):
        if q in seen:
            continue
        for r in (replacement(q, seen + (p,)) if q in changed_ids else [q]):
            if r not in out:
                out.append(r)
    for s in old_words.get(p, []):
        h = holder.get(s)
        if h and h not in out:
            out.append(h)
    memo[p] = out
    return out

n_mod = 0
for mid, (f, m) in files.items():
    if len(m['words']) == 10:
        continue  # ten-word modules were built for the new path
    pre = m.get('prerequisites', [])
    new = []
    for p in old_pre.get(mid, pre):  # from the list before the cut, so a second run gives the same result
        if p in changed_ids:
            for h in ([] if BARE else replacement(p)):
                if h != mid and h not in new:
                    new.append(h)
        elif p not in new:
            new.append(p)
    if new != pre:
        m['prerequisites'] = new
        raw = open(f).read()
        json.dump(m, open(f, 'w'), ensure_ascii=False, indent=1)
        if raw.endswith('\n'):
            open(f, 'a').write('\n')
        n_mod += 1
# preference for minimize_prereqs.ts: holders of every word in the module's old prerequisite closure
def old_closure(mid, seen):
    stack = [mid]
    while stack:
        for q in old_pre.get(stack.pop(), []):
            if q not in seen:
                seen.add(q); stack.append(q)
    return seen
pref = {}
for mid, (f, m) in files.items():
    if len(m['words']) != 10 and mid in old_pre:
        hs = []
        for q in sorted(old_closure(mid, set())):
            # the old module itself where it still teaches the sense (it was already before M, so no new
            # dependency appears); otherwise the module that teaches the sense now (a ten-word module)
            now = set(w['senseId'] for w in files[q][1]['words']) if q in files else set()
            for s in old_words.get(q, []):
                h = q if (s in now and q not in changed_ids) else holder.get(s)
                if h and h != mid and h not in hs: hs.append(h)
        pref[mid] = hs
json.dump(pref, open('tools/production/vardag1/prereq_pref.json', 'w'))
print(f'{n_mod} äldre moduler har fått förkunskaperna omdirigerade till modulerna som lär ut orden.')
