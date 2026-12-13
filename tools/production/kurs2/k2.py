"""Etapp 10: builder for the ten-word modules of Fortsättning and Fördjupning (Universitetsord) and Vardag 2–4
(Vardagssvenska).
Same API as grundkurs/gk.py and vardag1/vd.py; the course-specific modules fortsattning/fo.py and vardag2/v2.py
fordjupning/fd.py, vardag3/v3.py and vardag4/v4.py re-export it:

    import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from fo import *                      # or: from v2 import *
    fix('s.eld.1', defSv='…', examples=[{'sv': '…', 'ja': '…'}])        # rewrite a sense (idempotent)
    fo(12, 'material-och-amnen', 'Material och ämnen', '{材料|ざいりょう}と{物質|ぶっしつ}',
       descSv, descJa, 'B1', reading=(title, [paragraphs], [questions]), conv=(scenario, [points]))

The ten words, their order, the subject and the place on the path come from <course>/units.json (the frozen cut,
tools/production/kurs2/cut.py for Fortsättning and Vardag 2, kurs3/cut.py for the rest) and are never written by hand. `ch`/`tf`/`fix` are the Grundkurs builder's.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROD, 'grundkurs'))
from gk import ch, tf, fix, D, TODAY  # noqa: F401,E402

ORDER_BASE = json.load(open(os.path.join(HERE, 'order_base.json')))
# key: (prefix, title, offset in recommendedOrder after the subject's base; the first courses use base - 1 + n/1000)
COURSES = {'fortsattning': ('fo', 'Fortsättning', -0.5), 'vardag2': ('v2', 'Vardag 2', -0.5),
           'fordjupning': ('fd', 'Fördjupning', -0.4), 'vardag3': ('v3', 'Vardag 3', -0.4), 'vardag4': ('v4', 'Vardag 4', -0.3)}
SYSTEM_COURSES = {'universitet': ['fortsattning', 'fordjupning'], 'vardag': ['vardag2', 'vardag3', 'vardag4']}


def _path(mid):
    return os.path.join(D, 'modules', mid[2:] + '.json')


def _all_modules():
    for f in glob.glob(os.path.join(D, 'modules', '*.json')):
        yield json.load(open(f))


def _id_of_words(words):
    for m in _all_modules():
        if [w['senseId'] for w in m['words']] == words: return m['id']
    return None


class Course:
    def __init__(self, key):
        self.key = key
        self.prefix, self.title, self.offset = COURSES[key]
        self.dir = os.path.join(PROD, key)
        self.UNITS = json.load(open(os.path.join(self.dir, 'units.json')))
        self.PROV = 'm.' + self.prefix + '-{:03d}'

    def unit(self, n):
        return next(u for u in self.UNITS['units'] if u['n'] == n)

    def module_id(self, n, slug=None):
        u = self.unit(n)
        return u['moduleId'] or ('m.' + slug if slug else self.PROV.format(n))

    def current_id(self, u):
        return u['moduleId'] or _id_of_words(u['words']) or self.PROV.format(u['n'])

    def order(self, n):
        """recommendedOrder: after the subject's earlier ten-word modules (Grundkurs, Vardag 1: base - 1 + n/1000)."""
        return ORDER_BASE[self.unit(n)['area']] + self.offset + n / 10000

    def _prereq(self, n):
        """Informational: the previous ten-word module in the same subject (the vocabulary check follows the path)."""
        u = self.unit(n)
        before = [x for x in self.UNITS['units'] if x['area'] == u['area'] and x['n'] < n]
        if not before: return []
        p = before[-1]
        if p['moduleId']: return [p['moduleId']]
        got = _id_of_words(p['words'])
        return [got] if got else []

    def build(self, n, slug, titleSv, titleJa, descSv, descJa, level, reading, conv, tags=None, factSources=None):
        u = self.unit(n)
        mid = self.module_id(n, slug)
        if not re.fullmatch(r'[a-z0-9-]+', slug): sys.exit(f'{slug}: bara a–z, 0–9 och bindestreck')
        prov = _path(self.PROV.format(n))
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
        m = {"id": mid, "contentVersion": old.get('contentVersion', 1), "updatedAt": TODAY, "titleSv": titleSv, "titleJa": titleJa,
             "descriptionSv": descSv, "descriptionJa": descJa, "categoryId": u['topic'],
             "tags": tags or old.get('tags') or [], "level": level, "prerequisites": self._prereq(n), "related": [],
             "recommendedOrder": self.order(n),
             "words": [{"senseId": w, "active": True} for w in u['words']],
             "reading": {"titleSv": title, "paragraphs": paras, "questions": qs},
             "conversation": {"scenarioSv": scen, "discussionPoints": points}, "standard": 2}
        if factSources:
            m['reading']['factSources'] = [f if isinstance(f, (str, dict)) else {"text": f[0], "source": f[1], "checked": TODAY, "recheck": f[2] if len(f) > 2 else "årligen"} for f in factSources]
        with open(_path(mid), 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')
        print(f'{mid}: tiomodul {n} i {self.title} ({u["track"]}, {u["topic"]})')
        return mid
