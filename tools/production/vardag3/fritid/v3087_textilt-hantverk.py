import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.trasmatta.1', examples=[{'sv': 'I köket ligger en trasmatta med ränder.', 'ja': '{台所|だいどころ}には、しま{模様|もよう}の{裂|さ}き{織|お}りのラグが{敷|し}いてあります。'}])

reading = ('Garn och kaffe på biblioteket', [
 'Varje torsdag träffas en grupp på biblioteket för att sticka och virka. Saki kommer från Japan och har bott i Sverige i två år. Hon har med sig en påse med garn.',
 'Emma lär Saki att sticka vantar. Saki tycker att det är lättare att virka, eftersom man bara har en virknål. – Ett nystan räcker till en vante, säger Emma.',
 'En annan kvinna broderar blommor på en duk med röd tråd och en tunn nål. Hennes broderier har gamla mönster från Skåne.',
 'I hörnet står en vävstol. Där väver gruppen trasmattor av gamla lakan och kläder. – Vi gör nästan likadant i Japan, säger Saki.',
 'Förr spann man själv tråd av ull på en spinnrock. I dag köper de flesta garnet färdigt. Nästa vecka ska gruppen börja sy ett stort lapptäcke tillsammans. Allt de gör ska säljas på en marknad, och pengarna går till skolan i området.',
 ], [
  ch('q1', 'detail', 'Vad gör gruppen på biblioteket varje torsdag?', ['De stickar och virkar', 'De läser böcker högt', 'De målar', 'De lagar mat'],
     'Varje torsdag träffas en grupp på biblioteket för att sticka och virka.', '{毎週|まいしゅう}{木曜日|もくようび}に{編|あ}み{物|もの}をします。'),
  ch('q2', 'inference', 'Varför tycker Saki att det är lättare att virka?', ['Man har bara en virknål', 'Garnet är tjockare', 'Emma virkar bättre', 'Det går fortare'],
     'Saki tycker att det är lättare att virka, eftersom man bara har en virknål.', 'かぎ{針|ばり}が{一本|いっぽん}だけだからです。'),
  ch('q3', 'detail', 'Vad väver gruppen trasmattorna av?', ['Gamla lakan och kläder', 'Nytt garn', 'Ull från en spinnrock', 'Papper'],
     'Där väver gruppen trasmattor av gamla lakan och kläder.', '{古|ふる}いシーツや{服|ふく}で{織|お}ります。'),
  tf('q4', 'detail', 'De flesta spinner sin tråd själva i dag.', False,
     'I dag köper de flesta garnet färdigt.', '{今|いま}はほとんどの{人|ひと}が{毛糸|けいと}を{買|か}います。'),
  tf('q5', 'inference', 'Gruppen ska arbeta tillsammans med lapptäcket.', True,
     '… och börja sy ett stort lapptäcke tillsammans.', 'みんなでいっしょにキルトを{縫|ぬ}います。'),
 ])
conv = ('Ni pratar om att sticka, virka, väva och sy.',
 ['Kan du sticka eller virka? Vem lärde dig?', 'Har du något hemma som är broderat eller vävt för hand?', 'Vad kan man göra av gamla kläder?', 'Vilket textilt hantverk från Japan skulle du vilja visa en svensk?'])
v3(87, 'textilt-hantverk', 'Textilt hantverk', '{織物|おりもの}と{手芸|しゅげい}',
   'Lär dig tala om att arbeta med garn, tråd och tyg: hur man stickar, virkar, broderar och väver, vilka redskap man behöver och hur gamla kläder kan få nytt liv.',
   '{毛糸|けいと}、{糸|いと}、{布|ぬの}を{使|つか}う{手仕事|てしごと}：{棒針|ぼうばり}やかぎ{針|ばり}での{編|あ}み{方|かた}、{刺繍|ししゅう}、{機織|はたお}り、{必要|ひつよう}な{道具|どうぐ}、そして{古|ふる}い{服|ふく}がどう{生|い}まれ{変|か}わるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hantverk', 'textil'])
