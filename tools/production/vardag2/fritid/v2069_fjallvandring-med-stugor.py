import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.fjällvandring.1', defSv='När man vandrar i fjällen, ofta i flera dagar.',
    defJa='{山|やま}を{歩|ある}くこと。{何日|なんにち}も{続|つづ}けることが{多|おお}い。')
fix('s.fjällstation.1', examples=[{'sv': 'Turen börjar vid fjällstationen.', 'ja': '{山歩|やまある}きは{山|やま}の{宿泊施設|しゅくはくしせつ}から{始|はじ}まります。'}],
    explanation={'sv': 'En fjällstation är mycket större än en fjällstuga och har ofta både dusch och restaurang. Många börjar eller slutar sin tur där.',
                 'ja': '「fjällstation」は{山小屋|やまごや}よりずっと{大|おお}きく、シャワーやレストランもあることが{多|おお}いです。そこで{山歩|やまある}きを{始|はじ}めたり{終|お}えたりする{人|ひと}がたくさんいます。'})
fix('s.uppstigning.1', defSv='Den del av turen då man går uppför, mot toppen.',
    defJa='{山歩|やまある}きで、{頂上|ちょうじょう}に{向|む}かって{上|のぼ}っていく{部分|ぶぶん}。')
fix('s.nedstigning.1', defSv='Den del av turen då man går nedför, från toppen.',
    defJa='{山歩|やまある}きで、{頂上|ちょうじょう}から{下|お}りていく{部分|ぶぶん}。')
fix('s.höjdmeter.1', examples=[{'sv': 'Stigen har 600 höjdmeter till toppen.', 'ja': 'その{小道|こみち}は{頂上|ちょうじょう}まで{標高差|ひょうこうさ}が600メートルあります。'}])

reading = ('Tre dagar i fjällen', [
 'Kenji och Johan har planerat sin första fjällvandring i ett halvår. De tar tåget till en fjällstation. Där äter de en stor middag och sover i en riktig säng. Nästa morgon börjar de gå.',
 'Den första dagen går de genom björkskog. Efter några timmar kommer de upp över trädgränsen, och sedan går de på kalfjället. Det blåser, men solen skiner. På kvällen kommer de fram till en fjällstuga. Stugvärden tar emot dem och visar dem stugan. Kenji hänger sina blöta kläder i torkrummet, och Johan hämtar vatten i sjön.',
 'Den andra dagen vill de gå upp på en fjälltopp. Uppstigningen är lång, nästan 700 höjdmeter. Från toppen har de en fantastisk utsikt över dalen. Nedstigningen är brant, och på vägen ner går de över ett snöfält, fast det är juli. Sedan kommer de till ett vadställe och vadar över. Vattnet är mycket kallt.',
 'Den tredje dagen ändras vädret. Molnen ligger lågt, det regnar och blåser kallt, och de ser nästan ingenting. Johan vill fortsätta, men Kenji är osäker. – Fjällvädret kan ändras snabbt, säger han. Vi vänder och går tillbaka till stugan. Det är inget fel att vända.',
 'I stugan berättar stugvärden att polisen letade efter två personer förra veckan. De hade gått vilse i samma väder. – Det är polisen som ansvarar, men de som letar är ofta frivilliga, säger hon. Nästa dag är det sol igen, och Kenji och Johan går vidare.',
 ], [
  ch('q1', 'detail', 'Var sover Kenji och Johan den första natten?', ['På en fjällstation', 'I ett tält', 'I en fjällstuga', 'Hemma hos stugvärden'],
     'De tar tåget till en fjällstation.', '{最初|さいしょ}の{夜|よる}は、{山|やま}の{宿泊施設|しゅくはくしせつ}の{本物|ほんもの}のベッドで{寝|ね}ます。'),
  ch('q2', 'detail', 'Vad gör Kenji med sina blöta kläder?', ['Han hänger dem i torkrummet', 'Han slänger dem', 'Han tvättar dem i sjön', 'Han lånar nya av stugvärden'],
     'Kenji hänger sina blöta kläder i torkrummet, och Johan hämtar vatten i sjön.', 'ケンジは{濡|ぬ}れた{服|ふく}を{乾燥室|かんそうしつ}に{掛|か}けます。'),
  ch('q3', 'usage', 'Vad betyder det att uppstigningen är nästan 700 höjdmeter?', ['De går nästan 700 meter uppåt', 'Turen är 700 meter lång', 'Toppen är 700 meter bort', 'De går i 700 minuter'],
     'Uppstigningen är lång, nästan 700 höjdmeter.', '{登|のぼ}りで{約|やく}700メートル{高|たか}いところまで{上|あ}がるという{意味|いみ}です。'),
  tf('q4', 'detail', 'De går över ett snöfält fast det är sommar.', True,
     'Nedstigningen är brant, och på vägen ner går de över ett snöfält, fast det är juli.', '7{月|がつ}なのに、{下|くだ}りで{雪渓|せっけい}を{渡|わた}ります。'),
  tf('q5', 'inference', 'Johan vill vända när vädret blir sämre.', False,
     'Johan vill fortsätta, men Kenji är osäker.', '{続|つづ}けたいのはヨハンで、{引|ひ}き{返|かえ}そうと{言|い}うのはケンジです。'),
 ])
conv = ('Ni pratar om att vandra i fjäll och berg.',
 ['Har du vandrat i fjällen eller i bergen i Japan?', 'Vill du hellre sova i en fjällstuga eller i ett tält?', 'Vad gör du om vädret blir dåligt på en tur?', 'Vad är viktigast att ta med på en fjällvandring?'])
v2(69, 'fjallvandring-med-stugor', 'Fjällvandring med stugor', '{山小屋|やまごや}に{泊|と}まる{山歩|やまある}き',
   'Lär dig berätta om en vandring i de svenska fjällen, var man sover och vad man gör när vädret blir dåligt.',
   'スウェーデンの{山|やま}を{歩|ある}く{旅|たび}について、どこに{泊|と}まるか、{天気|てんき}が{悪|わる}くなったらどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'friluftsliv', 'fjäll'])
