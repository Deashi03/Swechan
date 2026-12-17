import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.tänkbar.1', explanation={'sv': 'Något tänkbart är möjligt: man kan tänka sig att det händer eller fungerar. Man säger ofta tänkbara lösningar eller tänkbara orsaker.',
    'ja': '「tänkbar」なことは{可能|かのう}なことで、それが{起|お}こったりうまくいったりすることが{考|かんが}えられます。よく「tänkbara lösningar（{考|かんが}えられる{解決策|かいけつさく}）」や「tänkbara orsaker（{考|かんが}えられる{原因|げんいん}）」と{言|い}います。'})
fix('s.kontraintuitiv.1', explanation={'sv': 'Ett kontraintuitivt resultat gör oss förvånade, eftersom det går emot vår intuition. Många nya idéer i vetenskapen var kontraintuitiva när de kom. Tankeexperiment kan visa att vår intuition ibland leder oss fel.',
    'ja': '「kontraintuitiv」な{結果|けっか}は、{直観|ちょっかん}に{反|はん}するので{私|わたし}たちを{驚|おどろ}かせます。{科学|かがく}の{新|あたら}しい{考|かんが}えの{多|おお}くは、{最初|さいしょ}は{直観|ちょっかん}に{反|はん}するものでした。{思考実験|しこうじっけん}は、{直観|ちょっかん}がときに{私|わたし}たちを{誤|あやま}らせることを{示|しめ}してくれます。'})
fix('s.maktposition.1', explanation={'sv': 'En maktposition är en roll som ger makt, till exempel att vara minister, chef för ett stort företag eller domare. Den som har en maktposition har ofta också ett stort ansvar. Man kan sitta i en maktposition, och man kan använda sin maktposition fel, för att själv få fördelar.',
    'ja': '「maktposition」は、{大臣|だいじん}、{大企業|だいきぎょう}の{社長|しゃちょう}、{裁判官|さいばんかん}のように、{権力|けんりょく}を{与|あた}える{役割|やくわり}のことです。{権力|けんりょく}のある{地位|ちい}にいる{人|ひと}は、{大|おお}きな{責任|せきにん}も{負|お}っています。「sitta i en maktposition（{権力|けんりょく}の{座|ざ}にある）」と{言|い}い、{自分|じぶん}の{得|とく}のためにその{地位|ちい}を{悪用|あくよう}することもありえます。'})

reading = ('Om ingen kunde se dig', [
 'Filosofer ställer ofta hypotetiska frågor. De beskriver ett scenario, alltså hur något skulle kunna hända, och frågar vad vi skulle göra. Scenariot kan vara helt fiktivt, alltså påhittat. Det gör inget, eftersom målet är att pröva en idé och inte att beskriva världen som den är.',
 'Ett mycket gammalt exempel kommer från Platon. Han berättar om en fattig man som hittar en ring. När mannen vrider på ringen kan ingen se honom. Han använder ringen för att komma nära kungen, och till sist tar han själv kungens makt. Platon frågar: Skulle en rättvis människa göra något annat om hon hade en sådan ring?',
 'Många har en intuition om svaret: de tror att de själva skulle fortsätta att vara ärliga. Men Platon låter en person i boken säga något kontraintuitivt. Nästan alla skulle göra orätt om de visste att ingen kunde se dem. Enligt honom är människor ärliga för att de är rädda för straff.',
 'En sådan ring är otänkbar i verkligheten. Men det är tänkbart att en människa hamnar i en liknande situation. Ringen liknar nämligen en maktposition där ingen granskar det man gör. Om en ledare vet att ingen kontrollerar hen, kan hen göra nästan vad som helst.',
 'I teorin gäller lagarna för alla. I praktiken är det svårare, eftersom den som har mycket makt ibland kan gömma det hen gör. Därför menar många att makt alltid måste granskas, och den gamla berättelsen om ringen visar varför.',
 ], [
 ch('q1', 'detail', 'Vad händer när mannen vrider på ringen?', ['Ingen kan se honom', 'Han blir kung', 'Han blir rik', 'Han blir ärlig'],
    'När mannen vrider på ringen kan ingen se honom.',
    '{指輪|ゆびわ}を{回|まわ}すと、{誰|だれ}にも{彼|かれ}の{姿|すがた}が{見|み}えなくなります。'),
 tf('q2', 'usage', 'Ett fiktivt scenario är påhittat.', True,
    'Scenariot kan vara helt fiktivt, alltså påhittat.',
    '「fiktiv」は「{架空|かくう}の、{作|つく}り{話|ばなし}の」という{意味|いみ}です。'),
 ch('q3', 'inference', 'Varför är människor ärliga, enligt personen i Platons bok?', ['De är rädda för straff', 'De är rättvisa', 'De har ingen ring', 'De tycker om kungen'],
    'Enligt honom är människor ärliga för att de är rädda för straff.',
    '{彼|かれ}によれば、{人|ひと}が{正直|しょうじき}なのは{罰|ばつ}を{恐|おそ}れているからです。'),
 tf('q4', 'detail', 'Enligt texten skulle en sådan ring kunna finnas i verkligheten.', False,
    'En sådan ring är otänkbar i verkligheten.',
    'そのような{指輪|ゆびわ}は{現実|げんじつ}には{考|かんが}えられません。'),
 ch('q5', 'inference', 'Vad liknar ringen enligt texten?', ['En maktposition där ingen granskar en', 'En lag som gäller alla', 'En rättvis kung', 'Ett vanligt straff'],
    'Ringen liknar nämligen en maktposition där ingen granskar det man gör.',
    '{指輪|ゆびわ}は、{誰|だれ}にもチェックされない{権力|けんりょく}のある{地位|ちい}に{似|に}ています。'),
 ])
conv = ('Ni prövar hypotetiska frågor tillsammans.',
 ['Vad skulle du göra om ingen kunde se dig under en dag?', 'Litar du mest på din intuition eller på fakta när du fattar beslut?',
  'Kan du ge ett exempel på något som fungerar i teorin men inte i praktiken?', 'Vilka maktpositioner borde granskas mest i ett samhälle?'])
fo(34, 'hypotetiska-fragor', 'Hypotetiska frågor', '{仮定|かてい}の{問|と}い',
   'Lär dig tala om påhittade situationer som filosofer använder för att pröva idéer, och skilja mellan det som gäller i teorin och i praktiken.',
   '{哲学者|てつがくしゃ}が{考|かんが}えを{試|ため}すために{使|つか}う{架空|かくう}の{状況|じょうきょう}について{話|はな}し、{理論上|りろんじょう}のことと{実際|じっさい}のことを{区別|くべつ}できるようになります。',
   'B2', reading, conv, tags=['filosofi', 'tänkande', 'makt'])
