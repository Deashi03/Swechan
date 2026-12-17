import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ozon.1', defSv='En gas som är en sorts syre och som stoppar en del av det farliga ljuset från solen.',
 defJa='{酸素|さんそ}の{一種|いっしゅ}で、{太陽|たいよう}からの{有害|ゆうがい}な{光|ひかり}の{一部|いちぶ}を{防|ふせ}ぐ{気体|きたい}。',
 explanation={'sv': 'Ozon är en gas som är en sorts syre, men den har en stark lukt. Vanligt syre består av två syreatomer, men ozon består av tre. Högt uppe i luften är ozon mycket bra, eftersom det skyddar oss mot farligt ljus från solen. Nere vid marken gör ozon däremot luften sämre och kan göra det svårt att andas.',
  'ja': '「ozon」は{酸素|さんそ}の{一種|いっしゅ}で、{強|つよ}いにおいのある{気体|きたい}です。ふつうの{酸素|さんそ}は{酸素原子|さんそげんし}2{個|こ}、オゾンは3{個|こ}でできています。{空|そら}の{高|たか}いところでは、{太陽|たいよう}からの{有害|ゆうがい}な{光|ひかり}から{守|まも}ってくれるので、とても{役|やく}に{立|た}ちます。しかし{地面|じめん}の{近|ちか}くでは、{空気|くうき}を{汚|よご}し、{息|いき}をしにくくすることがあります。'})
fix('s.klorgas.1', examples=[
 {'sv': 'Om man blandar fel saker när man städar kan det bildas klorgas.', 'ja': '{掃除|そうじ}のときに{間違|まちが}ったものを{混|ま}ぜると、{塩素|えんそ}ガスが{発生|はっせい}することがあります。'},
 {'sv': 'Klorgas är tyngre än luft och samlas nere vid golvet.', 'ja': '{塩素|えんそ}ガスは{空気|くうき}より{重|おも}く、{床|ゆか}の{近|ちか}くにたまります。'}],
 explanation={'sv': 'Klorgas är grundämnet klor i form av gas. Två kloratomer delar på ett elektronpar och sitter ihop med en enkelbindning. Gasen är mycket farlig att andas in. Därför ska man aldrig blanda två saker som man städar med, om den ena innehåller klor och den andra är sur.',
  'ja': '「klorgas（{塩素|えんそ}ガス）」は、{元素|げんそ}の{塩素|えんそ}が{気体|きたい}になったものです。2つの{塩素原子|えんそげんし}が{電子対|でんしつい}を1つ{共有|きょうゆう}し、{単結合|たんけつごう}でつながっています。{吸|す}い{込|こ}むととても{危険|きけん}です。そのため、{塩素|えんそ}を{含|ふく}む{洗剤|せんざい}と{酸性|さんせい}の{洗剤|せんざい}を{混|ま}ぜてはいけません。'})
reading = ('Atomer som delar på elektroner', [
 'Atomer vill gärna ha fullt med elektroner i skalet längst ut. Ädelgaserna har redan det, och därför reagerar de nästan aldrig. När en annan atom får lika många elektroner i skalet längst ut som en ädelgas, säger man att den har fått ädelgasstruktur. För de flesta atomer betyder det åtta elektroner, men för väte räcker det med två.',
 'Ett sätt att få ädelgasstruktur är att dela på elektroner med en annan atom. Två väteatomer har var sin elektron. När de delar på dem, bildas ett gemensamt elektronpar mellan atomerna. Det kallas en kovalent bindning. Den är vanlig mellan atomer som inte är metaller, som väte, syre, kol och kväve.',
 'För att visa bindningarna kan man rita en elektronformel, där valenselektronerna är prickar runt atomernas tecken. I en strukturformel ritar man i stället ett streck för varje gemensamt elektronpar. Ett streck är en enkelbindning, som i vätgas, H–H. Även klorgas, Cl₂, har en enkelbindning. Den gasen är giftig och mycket farlig att andas in.',
 'Ibland delar atomerna på fler elektronpar. I syrgas, O₂, finns en dubbelbindning, O=O. Kvävet i luften, N₂, har en trippelbindning med tre elektronpar. Den är mycket stark, och därför reagerar kvävet nästan inte med andra ämnen.',
 'Syre kan också bilda ozon, O₃, med tre atomer. Högt uppe i luften skyddar ozon oss mot farligt ljus från solen, men nere vid marken kan det göra det svårt att andas.'],
 [ch('q1', 'detail', 'Hur många elektroner behöver väte i skalet längst ut för att få ädelgasstruktur?', ['Två', 'Åtta', 'En', 'Tre'],
     'För de flesta atomer betyder det åtta elektroner, men för väte räcker det med två.', 'ほとんどの{原子|げんし}は8{個|こ}ですが、{水素|すいそ}は2{個|こ}で{十分|じゅうぶん}です。'),
  ch('q2', 'usage', 'Vad visar ett streck i en strukturformel?', ['Ett gemensamt elektronpar', 'En enda elektron', 'En hel molekyl', 'En ädelgas'],
     'I en strukturformel ritar man i stället ett streck för varje gemensamt elektronpar.', '{構造式|こうぞうしき}では、{共有|きょうゆう}された{電子対|でんしつい}1つにつき1{本|ぽん}の{線|せん}を{書|か}きます。'),
  tf('q3', 'detail', 'Kovalenta bindningar är vanliga mellan metaller.', False,
     'Den är vanlig mellan atomer som inte är metaller, som väte, syre, kol och kväve.', '{共有結合|きょうゆうけつごう}は、{水素|すいそ}、{酸素|さんそ}、{炭素|たんそ}、{窒素|ちっそ}のような{非金属|ひきんぞく}の{原子|げんし}の{間|あいだ}によく{見|み}られます。'),
  tf('q4', 'inference', 'En molekyl syrgas har fler gemensamma elektronpar än en molekyl vätgas.', True,
     'I syrgas, O₂, finns en dubbelbindning, O=O.', '{酸素|さんそ}ガスは{二重結合|にじゅうけつごう}で{電子対|でんしつい}が2つ、{水素|すいそ}ガスは{単結合|たんけつごう}で1つです。'),
  ch('q5', 'detail', 'Var är ozon bra för oss?', ['Högt uppe i luften', 'Nere vid marken', 'Inne i huset', 'I vattnet'],
     'Högt uppe i luften skyddar ozon oss mot farligt ljus från solen, men nere vid marken kan det göra det svårt att andas.', '{空|そら}の{高|たか}いところのオゾンは{太陽|たいよう}の{有害|ゆうがい}な{光|ひかり}から{守|まも}ってくれますが、{地面|じめん}の{近|ちか}くでは{息|いき}がしにくくなります。')])
conv = ('Ni pratar om kemi och om ämnen som finns i luften och i hemmet.',
 ['Minns du hur man ritade molekyler i skolan?', 'Vilka gaser i luften kan du namnen på, på svenska och japanska?',
  'Vad gör du för att städa säkert hemma?', 'Varför tror du att kväve är bra att ha i luften?'])
fo(153, 'kovalenta-bindningar', 'Kovalenta bindningar', '{共有結合|きょうゆうけつごう}',
   'Lär dig förklara hur atomer delar på elektroner och hur man ritar enkla, dubbla och tredubbla bindningar.',
   '{原子|げんし}がどのように{電子|でんし}を{共有|きょうゆう}するかを{説明|せつめい}し、{単結合|たんけつごう}、{二重結合|にじゅうけつごう}、{三重結合|さんじゅうけつごう}の{書|か}き{方|かた}がわかるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'bindningar'])
