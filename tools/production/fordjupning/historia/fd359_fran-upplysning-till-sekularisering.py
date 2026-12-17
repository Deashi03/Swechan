import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sekularisering.1', explanation={
 'sv': 'Sekularisering betyder flera saker. Staten och kyrkan skiljs åt, och skolan, sjukvården och lagarna styrs inte längre av religionen. Dessutom går färre människor i kyrkan, och många ser tron som en privatsak. Sverige räknas ofta som ett av de länder i världen där religionen har minst plats i samhället.',
 'ja': '{世俗化|せぞくか}にはいくつかの{意味|いみ}があります。{国家|こっか}と{教会|きょうかい}が{分|わ}かれ、{学校|がっこう}や{医療|いりょう}、{法律|ほうりつ}が{宗教|しゅうきょう}に{左右|さゆう}されなくなります。また、{教会|きょうかい}に{行|い}く{人|ひと}が{減|へ}り、{多|おお}くの{人|ひと}が{信仰|しんこう}を{個人|こじん}の{問題|もんだい}と{考|かんが}えるようになります。スウェーデンは、{社会|しゃかい}の{中|なか}で{宗教|しゅうきょう}の{占|し}める{場所|ばしょ}が{世界|せかい}でもっとも{小|ちい}さい{国|くに}の{一|ひと}つとよく{言|い}われます。'})
reading = ('Från statskyrka till privatsak', [
 'Redan under renässansen ville humanisterna att människan skulle vara mångsidig och tänka själv. Under upplysningen på 1700-talet gick många tänkare längre. Deras religionskritik handlade framför allt om kyrkans makt och om att den förföljde dem som tänkte annorlunda. En del av dem trodde på deism: Gud hade skapat världen, men sedan gick den av sig själv enligt naturens lagar. Många hade också en stark framstegstro och menade att förnuftet och vetenskapen skulle göra livet bättre för varje generation.',
 'I Sverige var Svenska kyrkan länge en statskyrka. Den som föddes i landet blev automatiskt medlem, och prästen hade hand om skolan. Under 1800- och 1900-talen kom moderniseringen. Människor flyttade till städerna, och staten tog över skolan och vården. Religionen fick mindre plats i samhället. Det kallas sekularisering.',
 'Lagarna ändrades också. Sedan 1908 kan man gifta sig med en borgerlig vigsel i stället för i kyrkan. År 1951 fick Sverige full religionsfrihet: man fick gå ur Svenska kyrkan utan att gå med i ett annat trossamfund. Och år 2000 skildes kyrkan och staten åt.',
 'I dag är allt färre svenskar medlemmar i Svenska kyrkan, och många ser tron som en privatsak. Men det är inte hela sanningen. Många som är konfessionslösa vill ändå ha en kyrklig begravning eller vigsel, och till jul är kyrkorna fulla. Genom invandringen finns det också en stor religiös mångfald, och för många människor i Sverige är religionen mycket viktig.',
 ], [
  ch('q1', 'detail', 'Vad handlade upplysningens religionskritik framför allt om?', ['Kyrkans makt', 'Naturens lagar', 'Skolans lärare', 'Livet i städerna'],
     'Deras religionskritik handlade framför allt om kyrkans makt och om att den förföljde dem som tänkte annorlunda.', '{彼|かれ}らの{宗教批判|しゅうきょうひはん}は、おもに{教会|きょうかい}の{権力|けんりょく}と、{違|ちが}う{考|かんが}えの{人|ひと}を{迫害|はくがい}したことに{向|む}けられていました。'),
  tf('q2', 'usage', 'Enligt deismen styr Gud allt som händer i världen varje dag.', False,
     'En del av dem trodde på deism: Gud hade skapat världen, men sedan gick den av sig själv enligt naturens lagar.', '{理神論|りしんろん}では、{神|かみ}は{世界|せかい}を{造|つく}りましたが、その{後|あと}{世界|せかい}は{自然|しぜん}の{法則|ほうそく}に{従|したが}って{動|うご}くと{考|かんが}えます。'),
  ch('q3', 'detail', 'Vad hände år 2000?', ['Kyrkan och staten skildes åt', 'Borgerlig vigsel blev tillåten', 'Sverige fick religionsfrihet', 'Alla blev medlemmar i kyrkan'],
     'Och år 2000 skildes kyrkan och staten åt.', '2000{年|ねん}に{教会|きょうかい}と{国家|こっか}が{分離|ぶんり}されました。'),
  ch('q4', 'inference', 'Varför hänger modernisering och sekularisering ihop, enligt texten?', ['Staten tog över skolan och vården', 'Kyrkorna blev större', 'Fler blev präster', 'Alla flyttade till landet'],
     'Människor flyttade till städerna, och staten tog över skolan och vården.', '{人々|ひとびと}が{都市|とし}へ{移|うつ}り、{国|くに}が{学校|がっこう}や{医療|いりょう}を{引|ひ}き{継|つ}ぎました。'),
  tf('q5', 'inference', 'Den som är konfessionslös vill aldrig ha något med kyrkan att göra.', False,
     'Många som är konfessionslösa vill ändå ha en kyrklig begravning eller vigsel, och till jul är kyrkorna fulla.', 'どの{宗教団体|しゅうきょうだんたい}にも{属|ぞく}さない{人|ひと}の{多|おお}くも、{教会|きょうかい}での{葬儀|そうぎ}や{結婚式|けっこんしき}を{望|のぞ}みます。'),
 ])
conv = ('Ni pratar om religionens plats i samhället förr och nu.',
 ['Har du en stark framstegstro? Blir världen bättre för varje generation?', 'Varför tror du att många konfessionslösa ändå vill ha en kyrklig vigsel?', 'Hur ser religionens plats i samhället ut i Japan jämfört med Sverige?', 'Vilka fördelar och svårigheter finns det med religiös mångfald?'])
fd(359, 'fran-upplysning-till-sekularisering', 'Från upplysning till sekularisering', '{啓蒙|けいもう}から{世俗化|せぞくか}へ',
   'Lär dig hur upplysningens tänkare såg på kyrkan och Gud och hur Sverige gick från statskyrka till religionsfrihet. Du kan också förklara varför religionen har fått mindre plats i samhället och varför bilden ändå är mer komplicerad än så.',
   '{啓蒙|けいもう}{思想家|しそうか}たちが{教会|きょうかい}と{神|かみ}をどう{見|み}ていたか、スウェーデンが{国教会|こっきょうかい}から{信教|しんきょう}の{自由|じゆう}へどのように{移|うつ}っていったかを{学|まな}びます。また、なぜ{宗教|しゅうきょう}が{社会|しゃかい}の{中|なか}で{小|ちい}さな{場所|ばしょ}しか{占|し}めなくなったのか、それでも{実際|じっさい}はもっと{複雑|ふくざつ}なのはなぜかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'samhälle'])
