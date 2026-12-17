import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Maria möblerar om', [
 'Maria har bott i sin tvåa i tre år. Hennes kompis Elin ska bo hos henne i två månader och behöver ett eget hörn. Därför bestämmer Maria sig för att ommöblera vardagsrummet.',
 'Först flyttar hon soffan närmare väggen, så att det blir mer golvyta mitt i rummet. Sedan ställer hon en hög bokhylla mitt i rummet. Den blir en rumsavdelare, och bakom den får Elin sin säng.',
 'Elin vill kunna sova när solen går upp tidigt på sommaren. Maria sätter upp en rullgardin vid fönstret på Elins sida. Hon lägger också en mjuk matta på golvet bredvid sängen.',
 'Till sist tar Maria bort en del prydnadssaker från hyllorna. – Jag har alldeles för många, säger hon och skrattar. I stället ställer hon tre stora krukväxter vid fönstret. Nu känns rummet både grönare och lugnare.',
 'På kvällen kommer Elin med sina väskor. – Vad fint du har möblerat! säger hon. Maria visar henne lägenheten. – Badrummet ligger här, och vid hallen har vi en liten gästtoalett. Den är gammal, så man måste trycka länge på knappen när man spolar.'],
 [ch('q1', 'detail', 'Varför ommöblerar Maria vardagsrummet?', ['Elin ska bo hos henne och behöver ett eget hörn.', 'Hon har köpt en ny soffa.', 'Hon ska sälja lägenheten.', 'Rummet är för mörkt.'],
     'Hennes kompis Elin ska bo hos henne i två månader och behöver ett eget hörn.', '{友達|ともだち}のエリンが2か{月|げつ}{住|す}むので、{自分|じぶん}だけのスペースが{必要|ひつよう}だからです。'),
  ch('q2', 'usage', 'Vad använder Maria som rumsavdelare?', ['En hög bokhylla', 'Soffan', 'En rullgardin', 'En matta'],
     'Den blir en rumsavdelare, och bakom den får Elin sin säng.', '{高|たか}い{本棚|ほんだな}を{間仕切|まじき}りにして、{部屋|へや}を2つに{分|わ}けます。'),
  ch('q3', 'inference', 'Varför sätter Maria upp en rullgardin?', ['Så att solen inte väcker Elin på morgonen.', 'Så att rummet blir varmare.', 'Så att krukväxterna får mer sol.', 'Så att grannarna inte ser in i köket.'],
     'Elin vill kunna sova när solen går upp tidigt på sommaren.', '{夏|なつ}は{日|ひ}の{出|で}が{早|はや}いので、エリンが{眠|ねむ}れるようにロールスクリーンをつけます。'),
  tf('q4', 'detail', 'Maria köper fler prydnadssaker till hyllorna.', False,
     'Till sist tar Maria bort en del prydnadssaker från hyllorna.', 'マリアは{棚|たな}から{置|お}き{物|もの}をいくつか{片付|かたづ}けます。'),
  tf('q5', 'inference', 'Det är lite svårt att spola på gästtoaletten.', True,
     'Den är gammal, så man måste trycka länge på knappen när man spolar.', '{古|ふる}いので、{水|みず}を{流|なが}すときはボタンを{長|なが}く{押|お}さなければなりません。')])
conv = ('Ni pratar om hur man möblerar ett hem.',
 ['Hur har du möblerat ditt rum eller din lägenhet?', 'Brukar du ommöblera ibland? Varför?', 'Har du många prydnadssaker eller krukväxter hemma?', 'Hur gör man ett litet rum större, tycker du?'])
v3(172, 'att-moblera-ett-rum', 'Att möblera ett rum', '{部屋|へや}の{家具|かぐ}の{配置|はいち}',
   'Lär dig berätta hur du ställer möbler och saker i ett rum, föreslå ändringar och visa en gäst runt i ditt hem.',
   '{部屋|へや}に{家具|かぐ}や{物|もの}をどう{置|お}くかを{話|はな}し、{変更|へんこう}を{提案|ていあん}して、お{客|きゃく}さんに{家|いえ}の{中|なか}を{案内|あんない}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'inredning'])
