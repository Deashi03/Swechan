"""Etapp 10, after the merge: small fixes the quality gate asks for (idempotent).
K5: a word whose picture may be confused with a neighbour links to it (synonyms 'related') where the
explanation cannot name it (the neighbour is not yet known on the path). Run: python3 tools/production/kurs2/postfix.py"""
import glob, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from addsense import set_sense

D = 'src/content/data/'
dic = {}
for f in glob.glob(D + 'dictionary/*.json'):
    for e in json.load(open(f))['entries']:
        for s in e['senses']: dic[s['id']] = s
LINKS = {'s.inhalera.1': 's.puff.1', 's.räddningstjänst.1': 's.utryckning.1',
         's.prognos.1': 's.beräknad-ankomst.1', 's.ta-ställning.1': 's.beslutsam.1'}
for sid, other in LINKS.items():
    syn = list(dic[sid].get('synonyms') or [])
    if other not in {x['senseId'] for x in syn}:
        syn.append({'senseId': other, 'relation': 'related'})
        set_sense(sid, synonyms=syn)

# validator: the Japanese definition must not contain the Swedish word (the usageNote already gives the construction)
JA = {'s.svärma.2': '{恋|こい}をしているときのように、{人|ひと}や{物|もの}をとても{好|す}きになる。',
      's.ställa-om.3': '{新|あたら}しい{生活|せいかつ}や{働|はたら}き{方|かた}に{慣|な}れていく。',
      's.svartna.2': '{急|きゅう}に{何|なに}も{見|み}えなくなり、{倒|たお}れそうになる。'}
for sid, ja in JA.items():
    if dic[sid].get('defJa') != ja: set_sense(sid, defJa=ja)
