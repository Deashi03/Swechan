import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Mönster i garderoben', [
 'Mia ska rensa sin garderob. Hon lägger alla kläder på sängen och delar upp dem efter mönster.',
 'Det finns tröjor med ränder, en blommig klänning, en prickig blus, en skjorta med små blå rutor och en kjol med rött rutmönster. Hon har också en väska med leopardmönster som hon fick av farmor.',
 'Leo har mest t-shirts med tryck: bilar, djur och fotboll. ”Jag gillar inte enfärgade kläder”, säger han.',
 'Mia tycker om att känna på tygerna. Den gamla handduken är sträv, mössan är ribbad och den nya tröjan är luddig. Hennes favoritklänning är av sammet, och den har en krage av spets.',
 'Till nyårsfesten vill hon ha något som glittrar. Hon hittar en topp med paljetter. ”Glansigt eller matt?” frågar Aiko. ”Glansigt!” säger Mia.',
 '”Kläder handlar inte bara om färg och mönster”, säger Aiko. ”Texturen är också viktig.”'],
 [ch('q1', 'detail', 'Hur delar Mia upp kläderna?', ['Efter mönster', 'Efter färg', 'Efter storlek', 'Efter pris'],
     'Hon lägger alla kläder på sängen och delar upp dem efter mönster.', 'ミアは{服|ふく}を{全部|ぜんぶ}ベッドに{置|お}いて、{模様|もよう}ごとに{分|わ}けます。'),
  ch('q2', 'detail', 'Vad har Leo mest?', ['T-shirts med tryck', 'Enfärgade tröjor', 'Blommiga skjortor', 'Tröjor med ränder'],
     'Leo har mest t-shirts med tryck: bilar, djur och fotboll.', 'レオが{持|も}っているのは、{車|くるま}や{動物|どうぶつ}、サッカーのプリントのTシャツがほとんどです。'),
  ch('q3', 'usage', 'Vad betyder det att handduken är sträv?', ['Den känns lite hård och inte slät.', 'Den är mjuk och luddig.', 'Den är blank.', 'Den har ett mönster.'],
     'Den gamla handduken är sträv, mössan är ribbad och den nya tröjan är luddig.', '「sträv」は、{少|すこ}し{硬|かた}くてなめらかでない、ごわごわした{感|かん}じのことです。'),
  ch('q4', 'detail', 'Vad hittar Mia till nyårsfesten?', ['En topp med paljetter', 'En klänning av sammet', 'En prickig blus', 'En ribbad mössa'],
     'Hon hittar en topp med paljetter.', 'ミアは{大晦日|おおみそか}のパーティーのために、スパンコールのついたトップスを{見|み}つけます。'),
  tf('q5', 'inference', 'Aiko tycker att det är viktigt hur ett tyg känns.', True,
     '”Texturen är också viktig.”', 'アイコは、{服|ふく}は{色|いろ}や{模様|もよう}だけでなく、{質感|しつかん}も{大切|たいせつ}だと{言|い}っています。')])
conv = ('Ni pratar om mönster och texturer: vilka mönster ni tycker om, hur olika tyger känns, och vad som är populärt.',
 ['Har du mest enfärgade kläder eller kläder med mönster?', 'Vilket mönster tycker du bäst om?', 'Vilket tyg tycker du känns skönast?', 'Finns det traditionella japanska mönster på kläder?'])
v4(167, 'monster-och-texturer-pa-tyg', 'Mönster och texturer', '{模様|もよう}と{質感|しつかん}',
   'Lär dig beskriva hur ett plagg ser ut och känns, både mönstret på tyget och hur ytan känns när man tar på den.',
   '{服|ふく}の{見|み}た{目|め}と{手触|てざわ}り、つまり{布|ぬの}の{模様|もよう}と、{触|さわ}ったときの{表面|ひょうめん}の{感|かん}じを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kläder', 'material'])
