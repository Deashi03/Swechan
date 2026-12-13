import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ha-på-sig.2', defSv='Ha något med sig, till exempel i väskan.', defJa='かばんなどに、{何|なに}かを{持|も}っている。')
fix('s.knäppa.1', frame={'subject': 'Hon', 'complement': 'jackan'})
fix('s.knäppa.3', defSv='Sätta på eller stänga av något, till exempel radion eller en lampa.',
    defJa='ラジオやランプなどのスイッチを{入|い}れたり{切|き}ったりする。')
reading = ('Byxor eller kjol?', [
 'Det är en kall morgon i oktober. Mia ska på skolresa i skogen. – Vad ska jag ha på mig? frågar hon. – Ta långbyxor, inte kjol, säger Aiko.',
 'Mia vill ha sina nya jeans, men de är lite för långa. Aiko viker upp dem längst ner, och nu är de bra.',
 'Leo springer runt i shorts fast det är kallt. – Byt till långbyxor! säger Erik. Leo tycker inte om det, men han gör det.',
 'Aiko själv har på sig en kort kjol och leggings, för hon ska cykla till jobbet. På fester har hon ofta långkjol. – I skolan i Japan hade jag nästan minikjol, säger hon och skrattar.',
 'Till sist tar Aiko på sig sin varma kappa. – Knäpp den hela vägen, säger Erik. Det blåser mycket i dag.'],
 [ch('q1', 'detail', 'Vad ska Mia ha på sig på skolresan?', ['Långbyxor', 'En kjol', 'Shorts', 'Leggings'],
     'Ta långbyxor, inte kjol, säger Aiko.', 'アイコはスカートではなく{長|なが}ズボンをはくように{言|い}います。'),
  ch('q2', 'detail', 'Vad är problemet med Mias nya jeans?', ['De är lite för långa.', 'De är för korta.', 'De är smutsiga.', 'De är för stora i magen.'],
     'Mia vill ha sina nya jeans, men de är lite för långa.', '{新|あたら}しいジーンズは{少|すこ}し{長|なが}すぎます。'),
  ch('q3', 'usage', 'Erik säger: ”Knäpp den hela vägen.” Vad ska Aiko göra?', ['Stänga kappan med alla knappar', 'Ta av sig kappan', 'Köpa en ny kappa', 'Ha kappan i väskan'],
     'Knäpp den hela vägen, säger Erik.', 'コートのボタンを{全部|ぜんぶ}{留|と}めるという{意味|いみ}です。'),
  tf('q4', 'detail', 'Aiko har långkjol i dag.', False,
     'Aiko själv har på sig en kort kjol och leggings, för hon ska cykla till jobbet.', '{今日|きょう}は{自転車|じてんしゃ}で{行|い}くので、{短|みじか}いスカートとレギンスです。'),
  tf('q5', 'inference', 'Leo vill först inte byta till långbyxor.', True,
     'Leo tycker inte om det, men han gör det.', 'レオは{嫌|いや}がりますが、{結局|けっきょく}{着替|きが}えます。')])
conv = ('Ni pratar om kläder: vad ni har på er till jobbet, i skolan och på fritiden, och vad man har på sig när det är kallt.',
 ['Vad har du på dig i dag?', 'Har du oftare byxor eller kjol? Varför?',
  'Vad hade man på sig i skolan när du var barn?', 'Vad har man på sig i Sverige på vintern, tror du?'])
vd(49, 'vad-ska-jag-ha-pa-mig', 'Vad ska jag ha på mig?', '{何|なに}を{着|き}ていこう？',
   'Lär dig säga vad du har på dig och välja byxor, kjol och kappa efter vädret.',
   '{自分|じぶん}が{何|なに}を{着|き}ているかを{言|い}い、{天気|てんき}に{合|あ}わせてズボンやスカートやコートを{選|えら}べるようになります。',
   'A2', reading, conv, tags=['kläder'])
