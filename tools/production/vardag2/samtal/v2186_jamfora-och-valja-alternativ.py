import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Till Göteborg', [
 'Yuki och Jonas ska hälsa på en vän i Göteborg. De har flera valmöjligheter: tåg, buss, bil eller flyg. De vill väga alternativen mot varandra.',
 'Jämfört med bussen är tåget dyrare, men det går snabbare. Flyget verkar snabbast, men det tar lång tid att åka till flygplatsen och vänta där. Med den tiden är flyget inte snabbare. – Då kan vi lika bra ta tåget, säger Jonas.',
 'Bilen är ett mellanting: den är snabbare än bussen men billigare än flyget. Men då måste någon köra hela vägen. Jonas pappa tycker att bara bilen är bra. – Han är lite trångsynt, skrattar Jonas. Mamma är mer vidsynt och tar gärna tåget.',
 'Fördelarna med tåget väger upp nackdelarna, tycker de. Priset spelar roll för Yuki, men inte för Jonas. – Huvudsaken är att vi kommer fram, säger han.',
 'Till sist väljer de tåget. Om tåget inte går, tar de bussen. Det är deras reservplan. – Vi chansar inte, säger Yuki. Vi bokar biljetterna i dag.',
 ], [
  ch('q1', 'detail', 'Vilka valmöjligheter har Yuki och Jonas?', ['Tåg, buss, bil eller flyg', 'Bara tåg och buss', 'Bil eller cykel', 'Bara flyg'],
     'De har flera valmöjligheter: tåg, buss, bil eller flyg.', '{電車|でんしゃ}、バス、{車|くるま}、{飛行機|ひこうき}という{選択肢|せんたくし}があります。'),
  ch('q2', 'inference', 'Varför är flyget inte snabbare än tåget?', ['Det tar lång tid att åka till flygplatsen och vänta där.', 'Flyget är alltid sent.', 'Det finns inget flyg till Göteborg.', 'Flyget är för dyrt.'],
     'Flyget verkar snabbast, men det tar lång tid att åka till flygplatsen och vänta där.', '{空港|くうこう}まで{行|い}って{待|ま}つのに{時間|じかん}がかかるので、{飛行機|ひこうき}は{速|はや}くありません。'),
  ch('q3', 'usage', 'Varför säger Jonas att hans pappa är trångsynt?', ['Pappan tycker att bara bilen är bra.', 'Pappan ser dåligt.', 'Pappan tar gärna tåget.', 'Pappan vill flyga.'],
     'Jonas pappa tycker att bara bilen är bra.', 'お{父|とう}さんは{車|くるま}だけがいいと{思|おも}っていて、ほかの{考|かんが}えを{受|う}け{入|い}れないからです。'),
  tf('q4', 'detail', 'Om tåget inte går, tar de bussen.', True,
     'Om tåget inte går, tar de bussen.', '{電車|でんしゃ}が{走|はし}らなければ、バスに{乗|の}ります。'),
  tf('q5', 'inference', 'Yuki vill vänta med att boka biljetterna.', False,
     '– Vi chansar inte, säger Yuki.', 'ユキは{危|あぶ}ない{橋|はし}を{渡|わた}りたくないので、{今日|きょう}{切符|きっぷ}を{予約|よやく}します。'),
 ])
conv = ('Ni pratar om hur ni väljer mellan olika alternativ.',
 ['Hur reser du helst inom Sverige eller Japan? Varför?', 'Vad spelar störst roll för dig när du väljer: priset eller tiden?',
  'Har du alltid en reservplan, eller chansar du ibland?', 'Hur kan man bli mer vidsynt?'])
v2(186, 'jamfora-och-valja-alternativ', 'Jämföra alternativ', '{選択肢|せんたくし}を{比|くら}べる',
   'Lär dig jämföra olika alternativ, säga vad som spelar roll för dig och förklara varför du väljer som du gör.',
   'いくつかの{選択肢|せんたくし}を{比|くら}べ、{何|なに}が{大切|たいせつ}かを{言|い}い、なぜそれを{選|えら}ぶのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samtal', 'åsikter', 'val'])
