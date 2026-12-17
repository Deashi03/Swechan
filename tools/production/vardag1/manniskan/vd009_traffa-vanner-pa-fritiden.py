import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.titta-förbi.1', examples=[{'sv': 'Titta förbi om du är i närheten!', 'ja': '{近|ちか}くに{来|き}たら{寄|よ}ってね！'}])
fix('s.hålla-fest.1', defSv='Ordna en fest och bjuda in andra människor.')
fix('s.middagsbjudning.1', defSv='En middag hemma som man har bjudit in andra till.')
reading = ('En vecka med vänner', [
 'Sara har många vänner, och den här veckan har hon träffat nästan alla. På måndagen ville en kollega ta en fika med henne efter jobbet. Hon gick på bio med Yuki på onsdagen.',
 'På torsdagen hade de filmkväll hemma hos Emma. De tittade på en gammal svensk film och åt popcorn. Varje månad har de också en spelkväll. Då spelar de sällskapsspel till sent på kvällen.',
 'Grannen tittade förbi en kort stund på fredagen. Hon ville bara säga hej. Sedan ringde Saras kusin: – Kan jag komma förbi på en kopp kaffe? – Ja, gärna, svarade Sara.',
 'Johan höll fest på lördagen. Det var en middagsbjudning för tio personer. Alla hade det trevligt, och när de gick hem sa de: – Tack för i kväll, vi ses snart!',
 'På söndagen var Sara hemma och vilade. Hon tycker om att träffa vänner, men ibland vill hon vara ensam.'],
 [ch('q1', 'detail', 'Vad gjorde Sara på onsdagen?', ['Hon gick på bio med Yuki', 'Hon tog en fika', 'Hon spelade spel', 'Hon höll fest'],
     'Hon gick på bio med Yuki på onsdagen.', '{水曜日|すいようび}はユキと{映画|えいが}を{見|み}に{行|い}きました。'),
  ch('q2', 'detail', 'Var hade de filmkväll?', ['Hemma hos Emma', 'Hemma hos Sara', 'Hemma hos Johan', 'På bio'],
     'På torsdagen hade de filmkväll hemma hos Emma.', '{木曜日|もくようび}、エマの{家|いえ}で{映画|えいが}を{見|み}ました。'),
  tf('q3', 'usage', 'Grannen hade bestämt med Sara att hon skulle komma på fredagen.', False,
     'Grannen tittade förbi en kort stund på fredagen.', '「titta förbi」は、{前|まえ}もって{決|き}めずにちょっと{立|た}ち{寄|よ}ることです。{隣|となり}の{人|ひと}はあいさつをしに{来|き}ただけでした。'),
  ch('q4', 'detail', 'Hur många personer var det på Johans middagsbjudning?', ['Tio', 'Fem', 'Sju', 'Tjugo'],
     'Det var en middagsbjudning för tio personer.', '10{人|にん}のディナーパーティーでした。'),
  tf('q5', 'inference', 'Sara vill träffa vänner varje dag.', False,
     'Hon tycker om att träffa vänner, men ibland vill hon vara ensam.', 'サラは{友達|ともだち}に{会|あ}うのが{好|す}きですが、ときどきはひとりでいたいと{思|おも}っています。')])
conv = ('Ni pratar om vad ni gör när ni träffar vänner.',
 ['Vad gör du helst med dina vänner?', 'Tycker du mer om filmkväll hemma eller att gå på bio? Varför?', 'Vilka sällskapsspel tycker du om?', 'Är det vanligt i Japan att grannar tittar förbi?'])
vd(9, 'traffa-vanner-pa-fritiden', 'Träffa vänner på fritiden', '{自由時間|じゆうじかん}に{友達|ともだち}と{会|あ}う',
   'Lär dig berätta vad du gör med vänner, bjuda hem någon och föreslå att ni ses.',
   '{友達|ともだち}と{何|なに}をするかを{話|はな}したり、{人|ひと}を{家|いえ}に{招|まね}いたり、{会|あ}うことを{提案|ていあん}したりできるようになります。',
   'A2', reading, conv, tags=['vänner', 'fritid'])
