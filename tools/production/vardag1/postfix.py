"""Etapp 7, after the merge: small fixes the quality gate asks for (idempotent).
K5: a hard word whose picture may be confused with a neighbour links to it (synonyms 'related') when the
explanation does not name it. K7/K5: a few short additions. Run: python3 tools/production/vardag1/postfix.py"""
import glob, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from addsense import set_sense

D = 'src/content/data/'
dic = {}
for f in glob.glob(D + 'dictionary/*.json'):
    for e in json.load(open(f))['entries']:
        for s in e['senses']: dic[s['id']] = (e, s)
vis = {}
for i in json.load(open(D + 'images/wordVisuals.json'))['images']: vis.setdefault(i['senseId'], []).append(i)

LINK = ['s.klädkod.1', 's.lämna-återbud.1', 's.ihållande.1', 's.dra-ner-på.1', 's.ta-för-givet.1', 's.ombytlig.1',
        's.slöa.1', 's.episk.2', 's.oslagbar.1', 's.jävla.1']
for sid in LINK:
    e, s = dic[sid]
    text = f"{(s.get('explanation') or {}).get('sv', '')} {(s.get('usageNote') or {}).get('sv', '')}".lower()
    syn = list(s.get('synonyms', []))
    have = {x['senseId'] for x in syn}
    for i in vis.get(sid, []):
        for o in i.get('confusableWith', []):
            if o in dic and o not in have and dic[o][0]['lemma'].lower() not in text:
                syn.append({'senseId': o, 'relation': 'related'}); have.add(o)
    if syn != s.get('synonyms', []): set_sense(sid, synonyms=syn)

# K5: garva.1 is B2+ and needs a usage hint (garva is everyday speech for laughing)
e, s = dic['s.garva.1']
if not (s.get('usageNote') or s.get('collocations') or s.get('register', 'neutral') != 'neutral'):
    set_sense('s.garva.1', register='informal')
# garva.1 is the tanning sense (leather work): a technical register, not slang (that is garva.2)
set_sense('s.garva.1', register='technical')
# K7: a short explanation for the B1 symbol word fan.2, and a shorter one for tredimensionell.1
set_sense('s.fan.2', explanation={
    'sv': 'Fan är ett vanligt fult ord när man är arg. Det är grövre än fasen och tusan, så säg hellre fasen om du är osäker.',
    'ja': '「fan」は{怒|おこ}ったときによく{使|つか}われる{汚|きたな}い{言葉|ことば}です。「fasen」や「tusan」より{強|つよ}いので、{迷|まよ}ったら「fasen」と{言|い}いましょう。'})
e, s = dic['s.tredimensionell.1']
ex = s['explanation']
set_sense('s.tredimensionell.1', explanation={'sv': ex['sv'].replace(' Man säger ofta bara 3D.', ''), 'ja': ex['ja'].replace('よく「3D」とも{言|い}います。', '')})
