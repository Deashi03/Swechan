import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ordning i skafferiet', [
 'Maria har bott i sin lägenhet i tre år. Hon har ett litet skafferi i köket, men nu går dörren knappt att stänga. I söndags bestämde hon sig för att städa där.',
 'Först tog hon ut allt och lade det på köksbordet. Det fanns mycket torrvaror: fyra paket pasta, tre paket ris och två påsar mjöl. – Varför köper jag alltid mer pasta? tänkte hon.',
 'Längst in hittade hon gamla konserver. En burk bönor var gjord av plåt och såg mycket gammal ut. På en annan förpackning kunde hon inte läsa datumet, för etiketten hade lossnat. Hon slängde båda.',
 'Sedan ville hon öppna en burk tomater till middagen. Men var var konservöppnaren? Hon letade i alla lådor. Till slut låg den i en kartong med gamla saker från flytten.',
 'Nu har Maria en lista på dörren till skafferiet. Där skriver hon vad som finns. – Nästa gång jag är i affären köper jag inte mer pasta, säger hon. I alla fall inte i år!'],
 [ch('q1', 'detail', 'Varför städade Maria skafferiet?', ['Dörren gick knappt att stänga.', 'Hon skulle flytta.', 'Hon hade fått nya skåp.', 'Hennes vän kom på middag.'],
     'Hon har ett litet skafferi i köket, men nu går dörren knappt att stänga.', '{物|もの}が{多|おお}すぎて、パントリーのドアがほとんど{閉|し}まらなかったからです。'),
  ch('q2', 'usage', 'Pasta, ris och mjöl är mat som är torr och håller länge. Vad kallas den?', ['Torrvaror', 'Konserver', 'Förpackningar', 'Etiketter'],
     'Det fanns mycket torrvaror: fyra paket pasta, tre paket ris och två påsar mjöl.', 'パスタ、{米|こめ}、{小麦粉|こむぎこ}のように{乾|かわ}いていて{長|なが}くもつ{食|た}べ{物|もの}は「torrvaror」です。'),
  tf('q3', 'detail', 'Maria slängde en burk bönor.', True,
     'Hon slängde båda.', '{古|ふる}そうな{豆|まめ}の{缶|かん}と、{日付|ひづけ}が{読|よ}めない{缶|かん}の{両方|りょうほう}を{捨|す}てました。'),
  ch('q4', 'detail', 'Var hittade Maria konservöppnaren?', ['I en kartong från flytten', 'I en låda i köket', 'I skafferiet', 'På köksbordet'],
     'Till slut låg den i en kartong med gamla saker från flytten.', '{缶切|かんき}りは、{引|ひ}っ{越|こ}しのときの{古|ふる}い{物|もの}が{入|はい}ったボール{箱|ばこ}の{中|なか}にありました。'),
  tf('q5', 'inference', 'Maria har ofta köpt pasta som hon redan hade hemma.', True,
     '– Varför köper jag alltid mer pasta? tänkte hon.', 'パスタが4{袋|ふくろ}もあったので、{家|いえ}にあるのにまた{買|か}ってしまっていたことがわかります。')])
conv = ('Ni pratar om mat som håller länge: vad ni har hemma, var ni har det och hur ni håller ordning.',
 ['Har du ett skafferi eller ett skåp för torrvaror? Vad finns där?', 'Vilka konserver brukar du köpa?',
  'Läser du på förpackningen när du handlar? Vad tittar du efter?', 'Vad har man ofta hemma i Japan som håller länge?'])
vd(132, 'torrvaror-och-konserver', 'Torrvaror och konserver', '{乾物|かんぶつ}と{缶詰|かんづめ}',
   'Lär dig prata om mat som håller länge, om vad den ligger i och om hur du håller ordning på den hemma.',
   '{長|なが}くもつ{食|た}べ{物|もの}や、それが{入|はい}っている{入|い}れ{物|もの}について{話|はな}し、{家|いえ}でどう{整理|せいり}しているかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hem', 'mat', 'kök'])
