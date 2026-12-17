import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En ny soffa', [
 'Lena och Ali har köpt en hörnsoffa till vardagsrummet. Den är stor och mjuk. När man sätter sig sjunker man djupt ner i den. – Här kan jag sitta hela kvällen, säger Ali.',
 'Men nu får det inte plats lika mycket i rummet. Det gamla soffbordet är för stort, så de ställer ett mindre framför soffan. Lenas gamla gungstol får flytta ner i källarförrådet.',
 'I sovrummet är det också stökigt. Garderoben är överfull, och det ligger kläder på stolen. Lena tar ut allt och hänger upp skjortor och klänningar på galgar. Det hon inte använder lägger hon i en påse för att ge bort.',
 'Ali sätter fast en ny sänggavel av trä på sängen. Sedan ställer han ett litet nattduksbord på varje sida, med en lampa på.',
 'På söndag kväll är allt i ordning. Lena sätter sig i hörnsoffan och lägger fötterna på soffbordet. – Inte fötterna på bordet! skrattar Ali. Men han sätter sig bredvid och gör likadant.',
 ], [
  ch('q1', 'detail', 'Vad händer när man sätter sig i hörnsoffan?', ['Man sjunker djupt ner i den.', 'Den gungar.', 'Den låter.', 'Man sitter hårt.'],
     'När man sätter sig sjunker man djupt ner i den.', 'ソファに{座|すわ}ると、{深|ふか}く{沈|しず}みこみます。'),
  ch('q2', 'detail', 'Var hamnar Lenas gungstol?', ['I källarförrådet', 'I sovrummet', 'Hos grannen', 'I köket'],
     'Lenas gamla gungstol får flytta ner i källarförrådet.', 'レーナの{古|ふる}いロッキングチェアは{地下|ちか}の{物置|ものおき}に{移|うつ}されます。'),
  tf('q3', 'usage', 'Det fanns mycket ledig plats i garderoben.', False,
     'Garderoben är överfull, och det ligger kläder på stolen.', 'クローゼットはいっぱいすぎて、{椅子|いす}の{上|うえ}にも{服|ふく}が{置|お}いてあります。'),
  ch('q4', 'detail', 'Vad står på varje nattduksbord?', ['En lampa', 'En klocka', 'En bok', 'En blomma'],
     'Sedan ställer han ett litet nattduksbord på varje sida, med en lampa på.', 'ベッドの{両側|りょうがわ}のナイトテーブルには、ランプが{置|お}いてあります。'),
  tf('q5', 'inference', 'Ali lägger också fötterna på soffbordet.', True,
     'Men han sätter sig bredvid och gör likadant.', 'アリも{隣|となり}に{座|すわ}って、{同|おな}じようにテーブルに{足|あし}をのせます。'),
 ])
conv = ('Ni pratar om möbler och om hur ni har det hemma.',
 ['Vilken möbel tycker du mest om hemma?', 'Har du en garderob som är överfull?', 'Vad har du på ditt nattduksbord?', 'Hur skiljer sig möbler i Japan och i Sverige?'])
v2(207, 'mobler-i-vardagsrum-och-sovrum', 'Möbler i vardagsrum och sovrum', 'リビングと{寝室|しんしつ}の{家具|かぐ}',
   'Lär dig berätta om dina möbler, hur du ordnar dem i rummen och var du förvarar saker som du inte använder.',
   '{家具|かぐ}について{話|はな}し、{部屋|へや}にどう{置|お}くか、{使|つか}わない{物|もの}をどこにしまうかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hem', 'möbler', 'inredning'])
