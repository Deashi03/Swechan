import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En dag på hembygdsgården', [
 'I många svenska byar finns en hembygdsgård. Där står gamla trähus som har flyttats dit från gårdar runt omkring, och där kan man se hur människor byggde och bodde förr. Guiderna har ofta en dräkt från 1800-talet, och de försöker engagera besökarna genom att ställa frågor och låta dem prova själva.',
 'Förr timrade man nästan alla hus på landsbygden i Sverige. Stockarna kom från skogen, och man behövde inte köpa mycket virke. I knuten går stockarna från två väggar in i varandra. En skicklig timmerman kunde göra det utan en enda spik.',
 'Längst ner i väggen ligger syllen på stora stenar. Den fick inte ligga i den blöta jorden, eftersom den då ruttnade. Därför är det vanligt att man måste byta syllen på gamla hus.',
 'Många hus har en röd panel och vita knutar. På gaveln, husets kortsida, sitter ofta ett litet fönster. Taken kunde se olika ut. På ett torvtak låg jord med gräs, som höll huset varmt. Gamla kyrkor av trä har ofta ett spåntak av tunna bitar av trä.',
 'I södra Sverige ser husen annorlunda ut. Där var trä dyrt, så man byggde ofta i korsvirke. Man gjorde först en ram av bjälkar och fyllde sedan mellan dem med lera eller tegel.',
 ], [
  ch('q1', 'detail', 'Hur försöker guiderna engagera besökarna?', ['Genom att ställa frågor och låta dem prova själva', 'Genom att visa film', 'Genom att sälja böcker', 'Genom att tala länge'],
     'Guiderna har ofta en dräkt från 1800-talet, och de försöker engagera besökarna genom att ställa frågor och låta dem prova själva.', 'ガイドはよく1800{年代|ねんだい}の{衣装|いしょう}を{着|き}ていて、{質問|しつもん}をしたり{自分|じぶん}で{試|ため}させたりして、{来場者|らいじょうしゃ}の{関心|かんしん}を{引|ひ}きつけようとします。'),
  tf('q2', 'inference', 'Att timra var dyrt, eftersom man måste köpa mycket virke.', False,
     'Stockarna kom från skogen, och man behövde inte köpa mycket virke.', '{丸太|まるた}は{森|もり}から{取|と}れたので、{材木|ざいもく}をたくさん{買|か}う{必要|ひつよう}はありませんでした。'),
  ch('q3', 'inference', 'Varför låg syllen på stora stenar?', ['Så att den inte skulle ruttna i blöt jord', 'Så att huset skulle bli högre', 'Så att man kunde se den', 'Så att huset kunde flyttas'],
     'Den fick inte ligga i den blöta jorden, eftersom den då ruttnade.', '{土台木|どだいぎ}は、{湿|しめ}った{土|つち}の{上|うえ}に{置|お}くと{腐|くさ}ってしまうので、{直接|ちょくせつ}{置|お}いてはいけませんでした。'),
  ch('q4', 'usage', 'Vad är en gavel?', ['Husets kortsida', 'Ett tak av gräs', 'Den nedersta stocken', 'Ett hörn där stockar möts'],
     'På gaveln, husets kortsida, sitter ofta ett litet fönster.', '{家|いえ}の{短|みじか}い{側|がわ}である{妻壁|つまかべ}には、よく{小|ちい}さな{窓|まど}がついています。'),
  tf('q5', 'detail', 'I södra Sverige byggde man ofta i korsvirke, eftersom trä var dyrt.', True,
     'Där var trä dyrt, så man byggde ofta i korsvirke.', 'そこでは{木|き}が{高|たか}かったので、よく{木骨造|もっこつづく}りで{建|た}てました。'),
 ])
conv = ('Ni pratar om gamla hus och hur man byggde förr.',
 ['Har du varit på en hembygdsgård eller ett friluftsmuseum? Vad såg du?', 'Hur byggde man traditionella hus i Japan?', 'Vilket tak tycker du är finast: torvtak eller spåntak? Varför?', 'Hur kan en guide engagera barn på ett museum?'])
fd(407, 'trahus-och-timmerbyggnader', 'Trähus och timmerbyggnader', '{木造|もくぞう}の{家|いえ}と{丸太|まるた}の{建物|たてもの}',
   'Lär dig hur man byggde trähus i Sverige förr, från väggarna till taket, och hur man kan visa gamla hus för besökare.',
   '{昔|むかし}のスウェーデンで、{壁|かべ}から{屋根|やね}まで{木造|もくぞう}の{家|いえ}をどのように{建|た}てたか、そして{古|ふる}い{家|いえ}を{来場者|らいじょうしゃ}にどう{見|み}せるかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'byggnader'])
