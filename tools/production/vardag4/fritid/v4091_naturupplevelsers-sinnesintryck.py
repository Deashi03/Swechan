import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.knastra.1', defSv='Låta som när man går på grus eller hård snö, eller som en eld som brinner.',
    defJa='{砂利|じゃり}や{固|かた}い{雪|ゆき}の{上|うえ}を{歩|ある}くときや、{火|ひ}が{燃|も}えているときのような{音|おと}がする。')
reading = ('Mitt bästa naturminne', [
 'Kenji är med i en svenskakurs, och läraren ber alla att berätta om sin bästa naturupplevelse. – Tänk på alla sinnesintryck, säger hon. Vad hörde, såg och kände ni?',
 'Elin börjar. – Jag var i en fjällstuga i juni. Jag vaknade klockan fyra av fågelkvitter. Bakom stugan porlade en liten bäck. Jag satt ute i en timme och bara lyssnade.',
 'Omar berättar om en promenad i oktober. – Löven prasslade under fötterna, och det luktade svamp. Sedan blev det kallt, och på morgonen knastrade frosten när vi gick på gräset. När solen kom fram gnistrade allt som glas.',
 'Saki minns en natt på västkusten. – Det blåste mycket, och havet brusade hela natten. På morgonen var det lugnt, och vattnet skvalpade mot klipporna. Havsluften var salt och frisk. Kenji själv tänker på skogen hemma i Japan. – Det doftade mossa och barr. Barrdoften är min favorit, säger han.',
 'Till sist berättar läraren om en ljum kväll vid en sjö. – Det var helt tyst. I den tystnaden och stillheten kände jag mig så fridfull. Sådana stunder behöver vi. Det är så vi laddar batterierna.'],
 [ch('q1', 'detail', 'Vad väckte Elin klockan fyra?', ['Fågelkvitter', 'Bäcken', 'En älg', 'Regnet'],
     'Jag vaknade klockan fyra av fågelkvitter.', '{鳥|とり}のさえずりで{目|め}が{覚|さ}めました。'),
  ch('q2', 'usage', 'Hur såg det ut när solen kom fram på Omars promenad?', ['Allt gnistrade som glas', 'Löven prasslade', 'Det började regna', 'Frosten knastrade'],
     'När solen kom fram gnistrade allt som glas.', 'すべてがガラスのようにきらきら{輝|かがや}きました。'),
  ch('q3', 'detail', 'Vilken doft tycker Kenji bäst om?', ['Barrdoften', 'Havsluften', 'Doften av svamp', 'Doften av kaffe'],
     'Barrdoften är min favorit, säger han.', '{針葉樹|しんようじゅ}の{香|かお}りがいちばん{好|す}きです。'),
  tf('q4', 'detail', 'Havet var lugnt hela natten när Saki var på västkusten.', False,
     'Det blåste mycket, och havet brusade hela natten.', '{一晩中|ひとばんじゅう}、{海|うみ}がざあざあ{鳴|な}っていました。'),
  tf('q5', 'inference', 'Läraren tycker att stunder i naturen ger oss ny kraft.', True,
     'Det är så vi laddar batterierna.', '{自然|しぜん}の{中|なか}で{英気|えいき}を{養|やしな}うと{考|かんが}えています。')])
conv = ('Ni berättar för varandra om era bästa naturupplevelser.',
 ['Vilken är din bästa naturupplevelse? Vad hörde och såg du?', 'Vilket ljud i naturen tycker du bäst om: en bäck som porlar, löv som prasslar eller havet som brusar?', 'Vilken doft påminner dig om naturen i ditt hemland?', 'Var känner du dig mest fridfull?'])
v4(91, 'naturupplevelsers-sinnesintryck', 'Naturupplevelsers sinnesintryck', '{自然|しぜん}{体験|たいけん}と{五感|ごかん}',
   'Hur man berättar om en naturupplevelse med alla sinnen: hur vatten, löv, snö och hav låter, hur ljuset glänser, hur skogen och havet doftar, hur luften känns och hur tystnad och lugn i naturen gör att man mår bra.',
   '{五感|ごかん}を{使|つか}って{自然|しぜん}{体験|たいけん}を{語|かた}れるようになります。{水|みず}、{葉|は}、{雪|ゆき}、{海|うみ}がどんな{音|おと}を{立|た}てるか、{光|ひかり}がどう{輝|かがや}くか、{森|もり}や{海|うみ}がどんな{香|かお}りか、{空気|くうき}がどう{感|かん}じられるか、そして{自然|しぜん}の{静|しず}けさと{落|お}ち{着|つ}きがなぜ{心|こころ}を{元気|げんき}にするのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'friluftsliv', 'sinnen'])
