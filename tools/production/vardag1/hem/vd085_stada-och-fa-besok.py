import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Gäster på fredag', [
 'Kenji har bjudit hem sina vänner Johan och Lisa på fredag. Men hans lägenhet är rörig. Han har skjutit på städningen i flera veckor.',
 'På fredag morgon börjar han äntligen. Han tar bort tidningarna från soffan och lägger böckerna på sin plats. Han har många skor, men bara hälften får plats i hallen. Resten ställer han under sängen.',
 'På eftermiddagen ringer hans mamma. Hon hälsar på honom ibland, men i dag har hon bara lite tid. – Jag ska gå förbi affären nära dig. Får jag titta in en stund? frågar hon.',
 'Mamma tittar runt i lägenheten. – Vad fint det är! säger hon. Förra gången var det mycket rörigt här. Kenji skrattar. Hon dricker en kopp kaffe och går sedan.',
 'På kvällen kommer Johan och Lisa. De äter, spelar spel och pratar länge. Klockan tolv går Johan hem, men Lisa stannar kvar och hjälper Kenji att diska.'],
 [ch('q1', 'detail', 'Varför är Kenjis lägenhet rörig?', ['Han har väntat länge med att städa.', 'Johan och Lisa har varit där.', 'Han har nyss flyttat in.', 'Hans mamma har bott där.'],
     'Han har skjutit på städningen i flera veckor.', 'ケンジは{何週間|なんしゅうかん}も{掃除|そうじ}を{先|さき}{延|の}ばしにしていました。'),
  tf('q2', 'detail', 'Alla skor får plats i hallen.', False,
     'Han har många skor, men bara hälften får plats i hallen. Resten ställer han under sängen.', '{靴|くつ}が{全部|ぜんぶ}{玄関|げんかん}に{入|はい}らないので、いくつかはベッドの{下|した}に{置|お}きます。'),
  ch('q3', 'usage', 'Mamma frågar: ”Får jag titta in en stund?” Vad vill hon göra?', ['Besöka Kenji en kort stund', 'Titta in genom fönstret', 'Bo hos Kenji några dagar', 'Bjuda hem Kenji'],
     'Hon dricker en kopp kaffe och går sedan.', '「titta in」は、{少|すこ}しだけ{誰|だれ}かのところに{寄|よ}ることです。{母|はは}はコーヒーを{一杯|いっぱい}{飲|の}んで{帰|かえ}ります。'),
  tf('q4', 'inference', 'Kenjis mamma tycker att lägenheten ser bättre ut än förra gången.', True,
     'Förra gången var det mycket rörigt här.', '{前|まえ}に{来|き}たときはとても{散|ち}らかっていたので、{今回|こんかい}はきれいだと{感|かん}じています。'),
  ch('q5', 'detail', 'Vem stannar kvar efter klockan tolv?', ['Lisa', 'Johan', 'Kenjis mamma', 'Ingen'],
     'Klockan tolv går Johan hem, men Lisa stannar kvar och hjälper Kenji att diska.', 'ヨハンは{帰|かえ}りますが、リサは{残|のこ}ってケンジの{皿洗|さらあら}いを{手伝|てつだ}います。')])
conv = ('Ni pratar om att få besök hemma och om att städa före och efter.',
 ['Vad gör du hemma innan du bjuder hem vänner?', 'Skjuter du ofta på städningen? Vad gör du helst sist?',
  'Är det vanligt i Japan att någon tittar in utan att ringa först?', 'Vilka saker har en egen plats hemma hos dig?'])
vd(85, 'stada-och-fa-besok', 'Städa och få besök', '{掃除|そうじ}とお{客|きゃく}さん',
   'Lär dig prata om att bjuda hem gäster och hälsa på andra, och säga var saker ska stå när du städar.',
   'お{客|きゃく}さんを{家|いえ}に{招|まね}いたり、{人|ひと}を{訪|たず}ねたりすることについて{話|はな}し、{片付|かたづ}けのときに{物|もの}をどこに{置|お}くかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['hem', 'besök', 'städning'])
