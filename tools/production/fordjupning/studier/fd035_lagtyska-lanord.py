import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.dö-ut.1', examples=[
    {'sv': 'Många djur dog ut för mycket länge sedan.', 'ja': '{多|おお}くの{動物|どうぶつ}が、ずっと{昔|むかし}に{絶滅|ぜつめつ}しました。'},
    {'sv': 'Fjällräven var nära att dö ut i Sverige.', 'ja': 'ホッキョクギツネは、スウェーデンで{絶滅|ぜつめつ}しかけていました。'}])
fix('s.skomakare.1', examples=[{'sv': 'Jag lämnade skorna hos skomakaren.', 'ja': '{靴|くつ}を{靴|くつ}の{修理屋|しゅうりや}に{預|あず}けました。'}])

reading = ('Varför säger vi betala?', [
 'Naoko går i en bokcirkel på biblioteket. Just nu läser gruppen en bok om livet i Visby på 1300-talet. Många av personerna i boken är tyska köpmän. – Varför kommer så många i boken från Tyskland? frågar Naoko.',
 'Bibliotekarien Lars förklarar. Under medeltiden var Hansan ett starkt förbund av handelsstäder runt Östersjön. Köpmän från norra Tyskland reste till Visby, Stockholm och Kalmar. Många tyska borgare och hantverkare flyttade också hit. De talade lågtyska. Svenskarna tyckte inte alltid om att tyskarna hade så mycket makt i städerna, och ibland talade man nedsättande om dem.',
 'Det blev mycket språkkontakt mellan svenskar och köpmän från Tyskland, och lågtyskan fick stort inflytande. Svenskan lånade tusentals ord. – Vilka ord då? undrar Naoko. – Till exempel betala, arbete, fönster och frukost, svarar Lars. Till och med ordet språk är ett lånord från lågtyskan.',
 'Lågtyskan påverkade också hur man bildar nya ord. Ändelserna -het och -bar och förledet be- kommer därifrån. Yrkesord som skomakare och borgmästare kom också från lågtyskan.',
 'Samtidigt har svenskan förändrats på andra sätt. Fornsvenskan hade fyra kasus, men de flesta av de gamla ändelserna har dött ut. En svensk text från 1300-talet låter därför mycket ålderdomlig i dag, även om många ord är samma som nu.',
 'Naoko tycker att det är roligt att ta reda på var orden kommer ifrån. Hon slår upp några vardagsord i en stor ordbok för att se var de kommer ifrån. – Lågtyskan har lämnat tydliga spår i vårt ordförråd, säger Lars. – Det påminner om japanskan, säger Naoko. Vi har lånat många ord från Kina, och senare till exempel pan från Portugal.',
 ], [
  ch('q1', 'detail', 'Vilka människor finns det många av i boken som bokcirkeln läser?', ['Tyska köpmän', 'Japanska turister', 'Svenska barn', 'Unga studenter'],
     'Många av personerna i boken är tyska köpmän.', '{本|ほん}の{登場人物|とうじょうじんぶつ}の{多|おお}くはドイツ{人|じん}の{商人|しょうにん}です。'),
  ch('q2', 'detail', 'Vilket språk talade de tyska köpmännen och hantverkarna?', ['Lågtyska', 'Engelska', 'Japanska', 'Fornsvenska'],
     'De talade lågtyska.', '{彼|かれ}らは{低地|ていち}ドイツ{語|ご}を{話|はな}していました。'),
  tf('q3', 'detail', 'Ordet språk är ett lånord från lågtyskan.', True,
     'Till och med ordet språk är ett lånord från lågtyskan.', 'språk という{言葉|ことば}も{低地|ていち}ドイツ{語|ご}からの{外来語|がいらいご}です。'),
  ch('q4', 'usage', 'Hur tar Naoko reda på var orden kommer ifrån?', ['Hon slår upp orden i en stor ordbok', 'Hon frågar sin lärare', 'Hon läser en bok om Visby', 'Hon reser till Tyskland'],
     'Hon slår upp några vardagsord i en stor ordbok för att se var de kommer ifrån.', '{大|おお}きな{辞書|じしょ}で、{言葉|ことば}がどこから{来|き}たのかを{調|しら}べます。'),
  tf('q5', 'inference', 'Lågtyskan gav svenskan bara några få ord.', False,
     'Svenskan lånade tusentals ord.', 'スウェーデン{語|ご}は{何千|なんぜん}もの{言葉|ことば}を{借|か}りました。'),
 ])
conv = ('Ni pratar om lånord och om var orden i era språk kommer ifrån.',
 ['Vilka lånord finns det i ditt modersmål? Från vilka språk?', 'Kan du några svenska vardagsord som kommer från tyskan?', 'Tycker du att det är intressant att slå upp ett ords etymologi? Varför?', 'Vilka språk har påverkat ditt språk mest, tror du?'])
fd(35, 'lagtyska-lanord', 'Lågtyska lånord', '{低地|ていち}ドイツ{語|ご}からの{外来語|がいらいご}',
   'Lär dig förklara hur handeln under medeltiden gav svenskan många ord från lågtyskan och hur ett språk förändras genom kontakt med andra språk.',
   '{中世|ちゅうせい}の{交易|こうえき}によってスウェーデン{語|ご}に{低地|ていち}ドイツ{語|ご}から{多|おお}くの{言葉|ことば}が{入|はい}ったこと、そして{言語|げんご}がほかの{言語|げんご}との{接触|せっしょく}でどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['språk', 'språkhistoria'])
