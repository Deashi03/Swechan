import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Trädgården som vaknade', [
 'När Elsa och Kenji köpte sitt hus var trädgården helt vildvuxen. Häcken var två meter hög, och gamla grenar hängde ner överallt. – Var ska vi börja? frågade Kenji.',
 'Elsas morfar Gunnar kom och hjälpte dem. Först klippte han häcken med häcksaxen. Sedan beskar han det gamla äppelträdet. Tunna kvistar klippte han med sekatören, och de tjocka grenarna tog han med grensaxen. – Titta här, sa han och visade en knopp. Här kommer det blommor i vår.',
 'Gunnar tog också bort alla tjuvskott som växte rakt upp. – De tar bara kraft från trädet, förklarade han. På våren visade han Elsa hur man toppar basilikan så att den får nya skott på sidorna.',
 'I augusti plockade de plommon, och Elsa syltade dem i stora glasburkar. I september gick de till skogen för att plocka svamp. Kenji skar i en sopp, och den började blåna. – Vissa soppar blånar när man skär i dem, sa Gunnar. Det betyder inte att de är farliga, men plocka bara svamp som du känner igen.',
 'Hela sommaren var de ute och rensade ogräs och klippte bort vissna blommor. Nu tycker Gunnar att det är roligt att ansa trädgården tillsammans med dem. – Det tar tid, men det är värt det, säger han.',
 ],
 [
  ch('q1', 'detail', 'Hur såg trädgården ut när Elsa och Kenji köpte huset?', ['Den var vildvuxen', 'Den var nyss ansad', 'Den var helt tom', 'Den var full av blommor'],
     'När Elsa och Kenji köpte sitt hus var trädgården helt vildvuxen.', '{家|いえ}を{買|か}ったとき、{庭|にわ}は{荒|あ}れ{放題|ほうだい}でした。'),
  ch('q2', 'usage', 'Vad använde Gunnar för att klippa de tjocka grenarna?', ['Grensaxen', 'Sekatören', 'Häcksaxen', 'En vattenkanna'],
     'Tunna kvistar klippte han med sekatören, och de tjocka grenarna tog han med grensaxen.', '{太|ふと}い{枝|えだ}は{太枝|ふとえだ}{切|き}りばさみで{切|き}りました。'),
  ch('q3', 'inference', 'Varför tog Gunnar bort tjuvskotten?', ['De tar kraft från trädet', 'De ger för mycket frukt', 'De är sjuka', 'Kenji tyckte att de var fula'],
     'De tar bara kraft från trädet, förklarade han.', '{徒長枝|とちょうし}は{木|き}の{力|ちから}を{奪|うば}うだけだからです。'),
  tf('q4', 'detail', 'Soppen som Kenji skar i blev blå.', True,
     'Kenji skar i en sopp, och den började blåna.', 'ケンジがイグチを{切|き}ると、{切|き}り{口|くち}が{青|あお}くなり{始|はじ}めました。'),
  tf('q5', 'inference', 'Gunnar tycker om att arbeta i trädgården med Elsa och Kenji.', True,
     'Nu tycker Gunnar att det är roligt att ansa trädgården tillsammans med dem.', 'いっしょに{庭|にわ}の{手入|てい}れをするのを{楽|たの}しんでいます。'),
 ])
conv = ('Ni pratar om att sköta en trädgård: klippa, beskära och rensa.',
 ['Tycker du om ansade trädgårdar, eller är vildvuxna trädgårdar finare?', 'Har du någon gång klippt en häck eller beskurit ett träd?', 'Vilket trädgårdsarbete tycker du är roligast, och vilket är tråkigast?', 'Hur ser trädgårdar ut i Japan jämfört med i Sverige?'])
fs = [{'text': 'Fruktträd beskärs ofta på senvintern, i februari och mars, eller på sommaren. Tjuvskott (vattenskott) växer rakt upp och ger sällan frukt.', 'source': 'Riksförbundet Svensk Trädgård (beskärning)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'En sekatör klarar grenar upp till ungefär två centimeter. Till tjockare grenar använder man grensax eller såg.', 'source': 'Riksförbundet Svensk Trädgård (beskärning)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Morötter gallras när plantorna är några centimeter höga, så att de som blir kvar får plats att växa.', 'source': 'Riksförbundet Svensk Trädgård (morötter)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Basilika blir tätare och får fler sidoskott om man toppar den.', 'source': 'Riksförbundet Svensk Trädgård (kryddväxter)', 'checked': '2026-12-03', 'recheck': 'aldrig'}]
v4(200, 'beskara-och-gallra', 'Beskära och ansa', '{剪定|せんてい}と{庭|にわ}の{手入|てい}れ',
   'Du lär dig prata om hur man sköter en trädgård, vilka verktyg man använder och vad man gör med det man plockar på hösten.',
   '{庭|にわ}の{手入|てい}れのしかたと、そのときに{使|つか}う{道具|どうぐ}、そして{秋|あき}に{収穫|しゅうかく}したものをどうするかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['växter', 'natur', 'trädgård'], factSources=fs)
