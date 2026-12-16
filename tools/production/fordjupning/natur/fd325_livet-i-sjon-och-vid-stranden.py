import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.strandzon.1', examples=[
 {'sv': 'I strandzonen växer det mycket vass.', 'ja': '{水辺|みずべ}の{浅|あさ}いところには、ヨシがたくさん{生|は}えています。'},
 {'sv': 'Många fiskar leker i strandzonen på våren.', 'ja': '{多|おお}くの{魚|さかな}が、{春|はる}に{岸辺|きしべ}の{浅|あさ}いところで{産卵|さんらん}します。'}])
fix('s.vattenväxt.1', examples=[
 {'sv': 'Vassen är en vattenväxt.', 'ja': 'ヨシは{水生植物|すいせいしょくぶつ}です。'}])
reading = ('Livet i en svensk sjö', [
 'Sverige har nästan 100 000 sjöar, och vattnet i dem är sötvatten. Vattnet kommer från regn och snö och rinner till sjöarna i bäckar och åar. En å är större än en bäck men mindre än en älv.',
 'Det mesta livet i en sjö finns i strandzonen, området närmast stranden där vattnet inte är djupt. Där når solljuset ända ner till botten. Vass växer tätt nära land, och lite längre ut ligger näckrosor med stora runda blad på vattnet. Vattenväxterna ger mat, skydd och syre åt många djur.',
 'På våren simmar grodyngel mellan växterna. De har ett runt huvud och en svans, och efter några veckor får de ben och kryper upp på land som små grodor. Över vattnet flyger trollsländor. Deras ungar lever ofta flera år i vattnet innan de kryper upp på ett strå och blir vuxna.',
 'Ute i det öppna vattnet finns mycket små djur, till exempel vattenloppor. De är bara ett par millimeter långa och äter alger. Vattenlopporna är i sin tur mat åt små fiskar, som blir mat åt större fiskar.',
 'Hur mår en sjö? Ett enkelt sätt att undersöka det är att mäta siktdjupet. Man sänker ner en vit skiva i vattnet och ser hur djupt den syns. Om siktdjupet är litet kan det bero på att det finns mycket alger i vattnet, till exempel för att det har kommit för mycket näring från åkrarna. Men brunt vatten från myrar kan också ge ett litet siktdjup.'],
 [ch('q1', 'detail', 'Vad är en å?', ['Ett vattendrag som är större än en bäck men mindre än en älv', 'En liten sjö i skogen', 'Ett hav med salt vatten', 'En myr med mycket vatten'],
     'En å är större än en bäck men mindre än en älv.', '「å」は{小川|おがわ}より{大|おお}きく、{大|おお}きな{川|かわ}より{小|ちい}さい{川|かわ}です。'),
  ch('q2', 'inference', 'Varför finns det mesta livet i strandzonen?', ['Solljuset når ända ner till botten', 'Vattnet är salt där', 'Det finns inga växter där', 'Vattnet är kallast där'],
     'Där når solljuset ända ner till botten.', 'そこでは{太陽|たいよう}の{光|ひかり}が{底|そこ}まで{届|とど}くからです。'),
  tf('q3', 'detail', 'Grodyngel får ben efter några veckor.', True,
     'De har ett runt huvud och en svans, och efter några veckor får de ben och kryper upp på land som små grodor.', 'オタマジャクシは{数週間|すうしゅうかん}で{脚|あし}が{生|は}え、{小|ちい}さなカエルになって{陸|りく}に{上|あ}がります。'),
  ch('q4', 'detail', 'Vad äter vattenlopporna?', ['Alger', 'Små fiskar', 'Grodyngel', 'Näckrosor'],
     'De är bara ett par millimeter långa och äter alger.', 'ミジンコは{体長|たいちょう}{数|すう}ミリしかなく、{藻|も}を{食|た}べます。'),
  ch('q5', 'usage', 'Hur mäter man siktdjupet i en sjö?', ['Man sänker ner en vit skiva och ser hur djupt den syns', 'Man räknar fiskarna i sjön', 'Man mäter hur varmt vattnet är', 'Man väger lite av vattnet'],
     'Man sänker ner en vit skiva i vattnet och ser hur djupt den syns.', '{白|しろ}い{円盤|えんばん}を{水|みず}の{中|なか}に{沈|しず}めて、どのくらいの{深|ふか}さまで{見|み}えるかを{調|しら}べます。')])
conv = ('Ni pratar om sjöar och om livet i vattnet.',
 ['Badar du hellre i en sjö eller i havet? Varför?', 'Vilka djur har du sett vid en sjö eller ett vattendrag?',
  'Hur kan man se om vattnet i en sjö är rent?', 'Finns det många sjöar där du kommer ifrån?'])
fd(325, 'livet-i-sjon-och-vid-stranden', 'Livet i sjön och vid stranden', '{湖|みずうみ}と{水辺|みずべ}の{生|い}き{物|もの}',
   'Lär dig beskriva var växter och djur lever i en svensk sjö och förklara hur man kan undersöka hur en sjö mår.',
   'スウェーデンの{湖|みずうみ}のどこにどんな{植物|しょくぶつ}や{動物|どうぶつ}がいるかを{説明|せつめい}し、{湖|みずうみ}の{状態|じょうたい}をどう{調|しら}べるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'vatten'])
