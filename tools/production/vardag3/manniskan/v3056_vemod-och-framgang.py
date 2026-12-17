import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Hem till den gamla staden', [
 'Johan har bott i Tokyo i tio år. Där har han en liten restaurang med svensk mat, och den har blivit en stor framgång. Många japaner står i kö för att äta hans köttbullar.',
 'I oktober åker han hem till den lilla staden där han växte upp. När han går på de gamla gatorna känner han ett stilla vemod. Skolan finns kvar, men den lilla affären där han köpte godis är borta. Han längtar tillbaka till tiden när han var barn.',
 'På kvällen träffar han gamla klasskamrater på en bar. De frågar om livet i Japan, men Johan säger inte så mycket om restaurangen. Han vill inte verka mallig. – Det är jantelagen, skrattar hans vän Per. Här ska ingen tro att den är bättre än andra.',
 'Hemma hos mamma tittar han på gamla foton. – Du var ett barn som gärna satt vid fönstret och drömde sig bort till andra länder, säger mamma. – Och nu bor jag där, säger Johan med vemodig röst.',
 'När han ska åka tillbaka säger mamma: – Du är framgångsrik, Johan. Det är okej att klappa sig själv på axeln ibland. Han ler. På flygplatsen skickar han ett längtansfullt meddelande till sin sambo i Tokyo: ”Snart hemma!”'],
 [ch('q1', 'detail', 'Vad gör Johan i Tokyo?', ['Han har en restaurang med svensk mat', 'Han studerar japanska', 'Han jobbar på en skola', 'Han är där på semester'],
     'Där har han en liten restaurang med svensk mat, och den har blivit en stor framgång.', 'ヨハンは{東京|とうきょう}でスウェーデン{料理|りょうり}の{小|ちい}さなレストランを{開|ひら}いていて、{大成功|だいせいこう}しています。'),
  ch('q2', 'usage', 'Vad menar Per med jantelagen?', ['Ingen ska tro att den är bättre än andra', 'Alla måste betala skatt', 'Man ska äta svensk mat', 'Man ska bo kvar i sin hemstad'],
     'Här ska ingen tro att den är bättre än andra.', '「jantelagen（ヤンテの{掟|おきて}）」は、{自分|じぶん}がほかの{人|ひと}より{優|すぐ}れていると{思|おも}ってはいけない、という{北欧|ほくおう}でよく{知|し}られた{考|かんが}え{方|かた}です。'),
  tf('q3', 'detail', 'Affären där Johan köpte godis finns kvar.', False,
     'Skolan finns kvar, men den lilla affären där han köpte godis är borta.', '{学校|がっこう}は{残|のこ}っていますが、お{菓子|かし}を{買|か}っていた{売店|ばいてん}はもうありません。'),
  tf('q4', 'inference', 'Johan pratar inte gärna om sin framgång med sina gamla klasskamrater.', True,
     'Han vill inte verka mallig.', 'ヨハンは、いばっているように{見|み}られたくないので、レストランのことをあまり{話|はな}しません。'),
  ch('q5', 'inference', 'Var känner sig Johan hemma i slutet av texten?', ['I Tokyo', 'I sin gamla stad', 'Hos mamma', 'På baren'],
     'På flygplatsen skickar han ett längtansfullt meddelande till sin sambo i Tokyo: ”Snart hemma!”', '{東京|とうきょう}のパートナーに「もうすぐ{帰|かえ}るよ」と{送|おく}っているので、{今|いま}は{東京|とうきょう}が{自分|じぶん}の{家|いえ}だと{感|かん}じています。')])
conv = ('Ni pratar om längtan, minnen och att vara stolt.',
 ['Finns det en plats som du längtar tillbaka till?', 'När känner du vemod?', 'Finns det något som liknar jantelagen i Japan?',
  'När klappade du dig själv på axeln senast?'])
v3(56, 'vemod-och-framgang', 'Vemod och framgång', 'もの{悲|がな}しさと{成功|せいこう}',
   'Lär dig prata om längtan och vemod när du minns det gamla, och om att vara stolt över en framgång utan att skryta.',
   '{昔|むかし}を{思|おも}い{出|だ}すときの{懐|なつ}かしさやもの{悲|がな}しさ、そして{自慢|じまん}せずに{成功|せいこう}を{誇|ほこ}りに{思|おも}うことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['känslor', 'längtan', 'stolthet'])
