import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.karies.1', usageNote={
 'sv': 'Karies gör inte alltid ont i början. Senare kan det göra ont när man äter något kallt eller sött, och till sist får man tandvärk.',
 'ja': '{虫歯|むしば}は、{初|はじ}めのうちはいつも{痛|いた}むわけではありません。そのうち{冷|つめ}たいものや{甘|あま}いものを{食|た}べると{痛|いた}むようになり、{最後|さいご}にはひどい{歯痛|しつう}になります。'},
 synonyms=[{'senseId': 's.ilning.1', 'relation': 'related'}])
fix('s.salpetersyra.1', defSv='En stark syra som man använder i fabriker, till exempel för att göra näring till växter.',
 defJa='{工場|こうじょう}で、たとえば{植物|しょくぶつ}のための{肥料|ひりょう}を{作|つく}るのに{使|つか}われる{強酸|きょうさん}。',
 examples=[{'sv': 'Salpetersyra är farlig att andas in.', 'ja': '{硝酸|しょうさん}を{吸|す}い{込|こ}むのは{危険|きけん}です。'},
  {'sv': 'Salpetersyra används för att tillverka näring till växterna på åkrarna.', 'ja': '{硝酸|しょうさん}は、{畑|はたけ}の{作物|さくもつ}のための{肥料|ひりょう}を{作|つく}るのに{使|つか}われます。'}],
 explanation={'sv': 'Salpetersyra är en av de tre vanligaste starka syrorna, tillsammans med saltsyra och svavelsyra. Den används mest i fabriker för att göra näring till växter. Koncentrerad salpetersyra kan ge gula fläckar på huden.',
  'ja': '{硝酸|しょうさん}は、{塩酸|えんさん}や{硫酸|りゅうさん}と{並|なら}んで、もっともよく{使|つか}われる{三|みっ}つの{強酸|きょうさん}の{一|ひと}つです。おもに{工場|こうじょう}で{植物|しょくぶつ}のための{肥料|ひりょう}を{作|つく}るのに{使|つか}われます。{濃|こ}い{硝酸|しょうさん}が{皮膚|ひふ}につくと、{黄色|きいろ}いしみができることがあります。'})
reading = ('Alla syror är inte lika farliga', [
 'Alla syror är inte lika farliga. Skillnaden har att göra med vad som händer när syran kommer i vatten. Då lämnar syramolekylerna en vätejon till en vattenmolekyl. Det kallas protolys. Vattenmolekylen som tar emot vätejonen blir en oxoniumjon, H₃O⁺. Ju fler oxoniumjoner det finns, desto surare är lösningen.',
 'I en stark syra lämnar nästan alla molekyler ifrån sig sin vätejon. De tre vanligaste starka syrorna är saltsyra, svavelsyra och salpetersyra. Saltsyra finns i magsyran. Svavelsyra finns i bilbatterier, och salpetersyra används i fabriker för att göra näring till växter.',
 'I en svag syra behåller de flesta molekylerna sin vätejon. Citronsyra och syran i vinäger är svaga syror. Kolsyra är också svag. Den bildas när koldioxid löser sig i vatten, till exempel i mineralvatten.',
 'En stark syra är inte samma sak som en koncentrerad syra. Stark och svag säger hur stor del av molekylerna som lämnar ifrån sig en vätejon. Koncentrerad säger hur mycket syra det finns i vattnet. En svag syra kan alltså vara farlig om den är mycket koncentrerad, och en stark syra kan vara ganska ofarlig om det finns mycket lite av den i vattnet.',
 'Syror spelar också roll för tänderna. Fosforsyra är starkare än citronsyra men svagare än saltsyra, och den finns i vissa läskedrycker. Syran i läsk tar sönder tandens yta. Bakterier i munnen gör dessutom syra av socker. Det kan leda till karies, alltså hål i tänderna.'],
 [ch('q1', 'usage', 'Vad kallas det när en syra lämnar en vätejon till en vattenmolekyl?', ['Protolys', 'Oxoniumjon', 'Karies', 'Kolsyra'],
     'Det kallas protolys.', '{酸|さん}が{水分子|みずぶんし}に{水素|すいそ}イオンを{渡|わた}すことを「protolys（{電離|でんり}）」と{言|い}います。'),
  ch('q2', 'detail', 'Var finns svavelsyra?', ['I bilbatterier', 'I magsyran', 'I mineralvatten', 'I vinäger'],
     'Svavelsyra finns i bilbatterier, och salpetersyra används i fabriker för att göra näring till växter.', '{硫酸|りゅうさん}は{車|くるま}のバッテリーに{入|はい}っています。'),
  tf('q3', 'detail', 'Kolsyra är en stark syra.', False,
     'Kolsyra är också svag.', '{炭酸|たんさん}は{弱酸|じゃくさん}です。'),
  tf('q4', 'inference', 'Även en svag syra kan vara farlig.', True,
     'En svag syra kan alltså vara farlig om den är mycket koncentrerad, och en stark syra kan vara ganska ofarlig om det finns mycket lite av den i vattnet.', '{弱酸|じゃくさん}でも、とても{濃|こ}ければ{危険|きけん}なことがあります。'),
  ch('q5', 'inference', 'Varför kan socker ge hål i tänderna?', ['Bakterier gör syra av socker', 'Socker är en stark syra', 'Socker innehåller fosforsyra', 'Socker blir till kolsyra'],
     'Bakterier i munnen gör dessutom syra av socker.', '{口|くち}の{中|なか}の{細菌|さいきん}が{砂糖|さとう}から{酸|さん}を{作|つく}り、それが{虫歯|むしば}の{原因|げんいん}になります。')])
conv = ('Ni pratar om syror i maten, i kroppen och i samhället.',
 ['Vilka svaga syror äter eller dricker du ofta?', 'Hur skyddar du dina tänder mot karies?',
  'Föredrar du vatten med eller utan kolsyra?', 'Var i samhället tror du att man använder starka syror?'])
fd(37, 'starka-och-svaga-syror', 'Starka och svaga syror', '{強酸|きょうさん}と{弱酸|じゃくさん}',
   'Lär dig förklara vad som skiljer en stark syra från en svag, vad som händer när en syra kommer i vatten och var man möter olika syror.',
   '{強酸|きょうさん}と{弱酸|じゃくさん}の{違|ちが}い、{酸|さん}が{水|みず}に{入|はい}ったときに{起|お}こること、そしていろいろな{酸|さん}にどこで{出会|であ}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'syror och baser'])
