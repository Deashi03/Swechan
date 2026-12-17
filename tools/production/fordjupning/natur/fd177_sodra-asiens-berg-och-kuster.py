import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från höga berg till varma kuster', [
 'Södra Asien består av två stora områden med mycket olika natur. I väster ligger den indiska subkontinenten, med Indien, Pakistan, Bangladesh, Nepal, Bhutan och Sri Lanka. I öster ligger Sydostasien, med länder som Thailand, Vietnam, Malaysia och Indonesien.',
 'Den indiska subkontinenten skiljs från resten av Asien av Himalaya, världens högsta bergskedja. Där är det kallt och torrt, och få djur klarar sig. Ett av dem är snöleoparden, som har tjockt hår och en lång svans som hjälper den att hålla balansen på branta berg. Människor och handel har länge tagit sig över bergen genom bergspass, och många av dem ligger högre än 5 000 meter.',
 'Sydostasien är i stället varmt och fuktigt hela året. Här växer tät regnskog, och på Borneo och Sumatra lever orangutangen, en stor apa med rödbrunt hår. Den bygger ett nytt bo högt uppe i träden varje kväll. När regnskogen huggs ner för att ge plats åt odlingar förlorar orangutangen sitt hem.',
 'Vid kusterna ser landskapet annorlunda ut. Kokospalmer står längs stränderna, och där havet möter land växer mangroveskog. Träden tål salt vatten och står på höga rötter. Mangroveskogen skyddar kusten mot stora vågor och är ett viktigt hem för unga fiskar.',
 'Längs de stora floderna är jorden bördig. Där finns stora risfält, där riset växer i grunt vatten. Eftersom vattnet stiger varje år bor många i pålhus, som står på höga stolpar. Floden är också en väg för handel. På en flytande marknad säljer man frukt, grönsaker och mat direkt från båtar.'],
 [ch('q1', 'detail', 'Vad skiljer den indiska subkontinenten från resten av Asien?', ['Himalaya', 'En stor flod', 'Regnskogen', 'Havet i öster'],
     'Den indiska subkontinenten skiljs från resten av Asien av Himalaya, världens högsta bergskedja.', 'インド{亜大陸|あたいりく}は、{世界|せかい}で{一番|いちばん}{高|たか}い{山脈|さんみゃく}ヒマラヤによってアジアの{他|ほか}の{部分|ぶぶん}から{分|わ}けられています。'),
  tf('q2', 'detail', 'Orangutangen bor i samma bo hela livet.', False,
     'Den bygger ett nytt bo högt uppe i träden varje kväll.', 'オランウータンは{毎晩|まいばん}、{木|き}の{上|うえ}に{新|あたら}しい{寝床|ねどこ}を{作|つく}ります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Vägen går över ett … på 5 000 meters höjd.”', ['bergspass', 'risfält', 'pålhus', 'mangroveskog'],
     'Människor och handel har länge tagit sig över bergen genom bergspass, och många av dem ligger högre än 5 000 meter.', '{山|やま}を{越|こ}える{道|みち}が{通|とお}る{低|ひく}い{場所|ばしょ}は「bergspass（{峠|とうげ}）」です。'),
  ch('q4', 'inference', 'Varför bygger man pålhus längs floderna?', ['Vattnet stiger varje år', 'Det är kallt på marken', 'Det finns inga träd där', 'Man vill se havet'],
     'Eftersom vattnet stiger varje år bor många i pålhus, som står på höga stolpar.', '{毎年|まいとし}{川|かわ}の{水|みず}が{増|ふ}えるので、{高床式|たかゆかしき}の{家|いえ}に{住|す}む{人|ひと}が{多|おお}いです。'),
  tf('q5', 'inference', 'Om mangroveskogen försvinner kan kusten skadas mer av vågor.', True,
     'Mangroveskogen skyddar kusten mot stora vågor och är ett viktigt hem för unga fiskar.', 'マングローブ{林|りん}は{大|おお}きな{波|なみ}から{海岸|かいがん}を{守|まも}っています。')])
conv = ('Ni pratar om natur och liv i södra Asien.',
 ['Vilket land i södra Asien skulle du helst vilja resa till? Varför?', 'Har du varit på en marknad där man säljer från båtar?',
  'Hur ser risfälten ut i Japan, jämfört med texten?', 'Vad kan man göra för att skydda regnskogen och orangutangen?'])
fd(177, 'sodra-asiens-berg-och-kuster', 'Södra Asiens berg och kuster', '{南|みなみ}アジアの{山|やま}と{海岸|かいがん}',
   'Lär dig beskriva naturen i södra Asien, från höga berg till regnskog och kust, och förklara hur människor lever med floderna.',
   '{南|みなみ}アジアと{東南|とうなん}アジアの{自然|しぜん}を、{高|たか}い{山|やま}から{熱帯雨林|ねったいうりん}や{海岸|かいがん}まで{描写|びょうしゃ}し、{人|ひと}びとが{川|かわ}とともにどう{暮|く}らしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'asien'])
