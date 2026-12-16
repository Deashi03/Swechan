import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tröska.1', explanation={'sv': 'Att tröska betyder att man tar bort kornen från säden. Förr slog man på säden med en stor pinne inne i ett hus, och det tog lång tid. I dag tröskar skördetröskan säden direkt ute på åkern. Det som blir kvar är stråna och de tunna skalen runt kornen.',
  'ja': '「tröska」は、{穀物|こくもつ}から{粒|つぶ}を{取|と}り{外|はず}すことです。{昔|むかし}は{建物|たてもの}の{中|なか}で{大|おお}きな{棒|ぼう}で{穀物|こくもつ}をたたいていて、{長|なが}い{時間|じかん}がかかりました。{今|いま}はコンバインが{畑|はたけ}でそのまま{脱穀|だっこく}します。あとに{残|のこ}るのは{茎|くき}と、{粒|つぶ}のまわりの{薄|うす}い{殻|から}です。'})
reading = ('Från åkern till skogskanten', [
 'Säd är gräs som människan har odlat i tusentals år för att få kornen. I Sverige skiljer man mellan säd som sås på hösten och vårsäd, som sås i april eller maj och skördas samma år. Korn och havre är oftast vårsäd. I norra Sverige, där vintern är lång, odlar man nästan bara vårsäd.',
 'Förr var skörden ett hårt arbete. Man skar säden för hand och tröskade den sedan, alltså tog bort kornen från stråna. Efter det kastade man säden upp i luften. Vinden tog de lätta agnarna, och de tunga kornen föll ner. I dag gör skördetröskan allt detta på en gång, ute på åkern. Kvar blir en stubbåker med korta, gula strån, där gäss och tranor letar efter korn på hösten.',
 'Vid skogskanten börjar en helt annan värld. Där är det skuggigt och fuktigt, och stenar och gamla träd är ofta mossiga. På marken kan en mjuk mossmatta täcka stora ytor. Mossor har inga rötter som tar upp vatten. I stället tar de in vatten genom hela ytan, nästan som en tvättsvamp.',
 'De flesta mossor är bladmossor. Om man tittar i en lupp ser man att varje mossa har ett litet strå med många små blad runt om. Levermossor ser annorlunda ut. De liknar ofta platta gröna band som ligger tätt mot en blöt sten eller marken vid en å.',
 'Mossor har varken blommor eller frön. På våren kommer det i stället upp tunna strån med en sporkapsel högst upp. Där inne finns tusentals mycket små korn, som vinden kan bära långt bort. Landar ett korn på en blöt plats, kan en ny mossa börja växa.'],
 [ch('q1', 'detail', 'När sår man vårsäd?', ['I april eller maj', 'I augusti', 'På hösten', 'Mitt i vintern'],
     'I Sverige skiljer man mellan säd som sås på hösten och vårsäd, som sås i april eller maj och skördas samma år.', '{春|はる}まきの{穀物|こくもつ}は4{月|がつ}か5{月|がつ}に{種|たね}をまき、{同|おな}じ{年|とし}に{収穫|しゅうかく}します。'),
  tf('q2', 'detail', 'Förr skilde man agnarna från kornen med hjälp av vinden.', True,
     'Vinden tog de lätta agnarna, och de tunga kornen föll ner.', '{風|かぜ}が{軽|かる}いもみ{殻|がら}を{飛|と}ばし、{重|おも}い{粒|つぶ}が{下|した}に{落|お}ちました。'),
  ch('q3', 'usage', 'Vad kallas en åker där bara korta strån står kvar efter skörden?', ['En stubbåker', 'En mossmatta', 'En skördetröska', 'En vårsäd'],
     'Kvar blir en stubbåker med korta, gula strån, där gäss och tranor letar efter korn på hösten.', '{収穫|しゅうかく}のあと、{短|みじか}い{黄色|きいろ}い{茎|くき}の{残|のこ}る{畑|はたけ}は「stubbåker」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'Mossor behöver rötter för att få vatten.', False,
     'I stället tar de in vatten genom hela ytan, nästan som en tvättsvamp.', 'コケは{根|ね}で{水|みず}を{吸|す}うのではなく、{体|からだ}の{表面|ひょうめん}{全体|ぜんたい}から{水|みず}を{取|と}り{込|こ}みます。'),
  ch('q5', 'inference', 'Hur kan en ny mossa börja växa långt från den gamla?', ['Vinden bär små korn från sporkapseln', 'Fåglar bär frön dit', 'Rötterna växer långt', 'Människor sår den'],
     'Där inne finns tusentals mycket små korn, som vinden kan bära långt bort.', '{蒴|さく}の{中|なか}の{小|ちい}さな{胞子|ほうし}は、{風|かぜ}で{遠|とお}くまで{運|はこ}ばれます。')])
conv = ('Ni pratar om odling och om naturen nära staden.',
 ['Vilken säd odlar man mest i Japan, och när skördar man den?', 'Har du sett en skördetröska arbeta?',
  'Var har du sett mossa, och hur såg den ut?', 'Varför tror du att mossa är så viktig i japanska trädgårdar?'])
fd(400, 'sad-pa-akern-och-mossa-i-skogen', 'Säd på åkern och mossa i skogen', '{畑|はたけ}の{穀物|こくもつ}と{森|もり}のコケ',
   'Lär dig berätta hur säd odlas och skördas och beskriva hur mossor växer och sprider sig utan frön.',
   '{穀物|こくもつ}がどのように{栽培|さいばい}され、{収穫|しゅうかく}されるかを{話|はな}し、コケが{種|たね}なしでどのように{育|そだ}ち、{広|ひろ}がるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
