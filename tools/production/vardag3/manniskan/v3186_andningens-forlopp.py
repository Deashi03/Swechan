import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.utandning.1', examples=[{'sv': 'Utandningen ska vara längre än när man andas in.', 'ja': '{吐|は}く{息|いき}は{吸|す}う{息|いき}より{長|なが}くします。'}])
fix('s.hålla-andan.2', defSv='Vänta och vara mycket nervös för hur något ska gå.',
    defJa='どうなるかと、とても{緊張|きんちょう}して{待|ま}つ。')
reading = ('På simhallen', [
 'Varje lördag går Olle till simhallen med sin dotter Elsa, som är ett år. Hon är knubbig och glad och tycker om vattnet. Deras lärare heter Markus. Han är axelbred och har simmat sedan han var liten.',
 'Först gör alla en andningsövning på kanten av bassängen. – Andas in genom näsan och räkna till fyra, säger Markus. Sedan ska ni andas ut långsamt genom munnen. Utandningen ska vara längre. Då blir man lugn.',
 'Sedan går de i vattnet. Markus visar hur barnen kan lära sig att hålla andan. – Blås på ansiktet först, så vet barnet att det ska under vattnet, säger han. Elsa åker snabbt under och kommer upp igen. Hon skrattar.',
 'Efter lektionen vill Olle simma själv. Han simmar fyra längder så fort han kan. När han är klar står han vid kanten och flämtar. På sista längden fick han vatten i munnen och kippade efter andan en stund.',
 '– Du ska inte simma så fort, skrattar Markus. Ta ett djupt andetag och vila lite. Olle sätter sig på bänken med Elsa i famnen och andas lugnt igen.',
 ], [
  ch('q1', 'detail', 'Hur ser läraren Markus ut?', ['Han är axelbred.', 'Han är knubbig.', 'Han är mycket liten.', 'Han har långt hår.'],
     'Han är axelbred och har simmat sedan han var liten.', 'マルクスは{肩幅|かたはば}が{広|ひろ}いです。'),
  tf('q2', 'detail', 'I andningsövningen ska man andas in genom munnen.', False,
     '– Andas in genom näsan och räkna till fyra, säger Markus.', '{鼻|はな}から{息|いき}を{吸|す}います。'),
  ch('q3', 'usage', 'Varför ska utandningen vara längre?', ['Då blir man lugn.', 'Då simmar man fortare.', 'Då kan man hålla andan längre.', 'Då får man inte vatten i munnen.'],
     'Då blir man lugn.', '{吐|は}く{息|いき}を{長|なが}くすると、{落|お}ち{着|つ}くからです。'),
  tf('q4', 'inference', 'Elsa är inte rädd för vattnet.', True,
     'Hon skrattar.', '{水|みず}の{中|なか}に{潜|もぐ}っても{笑|わら}っているので、{怖|こわ}がっていません。'),
  ch('q5', 'detail', 'Varför fick Olle svårt att andas?', ['Han fick vatten i munnen.', 'Han höll andan för länge.', 'Han var sjuk.', 'Han skrattade för mycket.'],
     'På sista längden fick han vatten i munnen och kippade efter andan en stund.', '{最後|さいご}の{往復|おうふく}で{水|みず}が{口|くち}に{入|はい}り、しばらく{息|いき}が{苦|くる}しくなりました。'),
 ])
conv = ('Ni pratar om andning, simning och om att bli lugn.',
 ['Hur länge kan du hålla andan?', 'Gör du någon andningsövning när du är nervös?', 'Kunde du simma när du var liten? Vem lärde dig?', 'Är det vanligt med simskola för små barn i Japan?'])
v3(186, 'andningens-forlopp', 'Andningens förlopp', '{呼吸|こきゅう}のしくみ',
   'Lär dig beskriva hur man andas, till exempel i en andningsövning eller när man har sprungit eller simmat, och säga hur någon ser ut till kroppen.',
   '{呼吸法|こきゅうほう}をするときや、{走|はし}ったり{泳|およ}いだりしたあとの{息|いき}のしかたを{説明|せつめい}し、{人|ひと}の{体|からだ}つきを{言|い}えるようになります。',
   'B1', reading, conv, tags=['kroppen', 'hälsa', 'simning'])
