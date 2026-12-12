"""Visualiseringsplanen för Studiesvenska T01 (Beskriva och förklara): bara gruppens egna rader, utan att köra om hela visuals:plan."""
import json, os
REPO=os.environ.get('SWECHAN_REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
P=REPO+'/src/content/data/images/visualPlan.json'
TEXT=['s.så-kallad.1','s.det-vill-säga.1','s.samtliga.1','s.dels.1','s.exempelvis.1','s.bland-annat.1','s.främst.1','s.framför-allt.1','s.såsom.1',
      's.relativt.1','s.endast.1','s.enbart.1','s.inledningsvis.1','s.avslutningsvis.1','s.sammanfattningsvis.1','s.ovan-adverb.1','s.nedan.1']
ANIM=['s.innebära.1','s.utgöra.1','s.avse.1','s.omfatta.1']
SYMBOL=['s.innehåll.2','s.aspekt.1','s.övrig.1','s.allmän.1','s.specifik.1','s.generell.1','s.ökad.1','s.omfattande.1','s.utsträckning.1','s.ytterligare.1',
        's.följande.1','s.nuvarande.1','s.förklaring.1','s.forskning.1','s.förhållningssätt.1','s.princip.2','s.grad.4','s.utifrån.2','s.modell.4','s.förutsättning.1']
raw=open(P).read()
d=json.loads(raw)
new={}
for k in TEXT: new[k]={'kind':'text','by':'manual'}
for k in ANIM: new[k]={'kind':'animation','by':'manual'}
for k in SYMBOL: new[k]={'kind':'symbol','by':'manual'}
keys=list(d['plan'])
for k,v in new.items():
    if k not in d['plan']:
        i=next((j for j,x in enumerate(keys) if x.lower()>k.lower()),len(keys)); keys.insert(i,k)
    d['plan'][k]=v
out='{\n"_comment":'+json.dumps(d['_comment'],ensure_ascii=False)+',"plan":{'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(d['plan'][k],ensure_ascii=False,separators=(',',':')) for k in keys)+'}}'
if raw.endswith('\n'): out+='\n'
open(P,'w').write(out)
print('plan:',len(TEXT),'text,',len(ANIM),'animation,',len(SYMBOL),'symbol')
