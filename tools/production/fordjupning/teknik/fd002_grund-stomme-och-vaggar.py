import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tjäle.1', explanation={
 'sv': 'Tjäle är när vattnet i marken fryser till is på vintern. I norra Sverige kan tjälen gå mer än en meter ner. När marken fryser kan den lyfta upp stenar och skada vägar. Tjälen tinar bort varje vår, men på vissa platser långt i norr är marken frusen hela året.',
 'ja': '「tjäle」は、{冬|ふゆ}に{地面|じめん}の{中|なか}の{水|みず}が{凍|こお}って{氷|こおり}になることです。スウェーデン{北部|ほくぶ}では1メートル{以上|いじょう}の{深|ふか}さまで{凍|こお}ることがあります。{地面|じめん}が{凍|こお}ると{石|いし}を{押|お}し{上|あ}げたり、{道路|どうろ}を{傷|いた}めたりします。{毎年|まいとし}{春|はる}には{解|と}けてなくなりますが、ずっと{北|きた}の{一部|いちぶ}の{場所|ばしょ}では{地面|じめん}が{一年中|いちねんじゅう}{凍|こお}っています。'})
fix('s.sättning.1', defSv='När marken under ett hus sjunker lite, så att huset rör sig och kan få skador.',
 defJa='{家|いえ}の{下|した}の{地面|じめん}が{少|すこ}し{沈|しず}み、{家|いえ}が{動|うご}いて{傷|いた}むことがあること。',
 examples=[{'sv': 'Skadorna i väggen beror på sättningar i marken.', 'ja': '{壁|かべ}の{傷|いた}みは、{地盤|じばん}の{沈下|ちんか}が{原因|げんいん}です。'},
           {'sv': 'Huset står på lera och har satt sig lite med åren.', 'ja': '{家|いえ}は{粘土|ねんど}の{上|うえ}に{建|た}っていて、{年月|ねんげつ}とともに{少|すこ}し{沈|しず}みました。'}],
 explanation={'sv': 'Sättningar är vanliga i hus som står på lera, eftersom leran pressas ihop av husets tyngd. Ordet används ofta i plural: huset har sättningar. Små sättningar är normala de första åren, men stora sättningar kan skada sockeln och ge dörrar som är svåra att stänga. Man säger också att huset har satt sig.',
  'ja': '{粘土|ねんど}の{上|うえ}に{建|た}つ{家|いえ}では、{家|いえ}の{重|おも}さで{粘土|ねんど}が{押|お}し{縮|ちぢ}められるので、{沈下|ちんか}がよく{起|お}こります。「huset har sättningar」のように{複数形|ふくすうけい}でよく{使|つか}います。{最初|さいしょ}の{数年|すうねん}の{小|ちい}さな{沈下|ちんか}はふつうですが、{大|おお}きな{沈下|ちんか}は{基礎|きそ}を{傷|いた}め、ドアが{閉|し}めにくくなる{原因|げんいん}になります。「huset har satt sig（{家|いえ}が{沈|しず}んだ）」とも{言|い}います。'})
fix('s.bärande-vägg.1', explanation={
 'sv': 'Om man river en bärande vägg utan att sätta in något annat som bär i stället kan golvet ovanför sjunka eller i värsta fall rasa. Därför måste en expert räkna på saken innan man ändrar en bärande vägg, och kommunen ska få en anmälan. Motsatsen kallas ofta lätt vägg eller mellanvägg: den skiljer bara rum åt och bär ingenting.',
 'ja': '{耐力壁|たいりょくへき}を、{代|か}わりに{支|ささ}えるものを{入|い}れずに{壊|こわ}すと、{上|うえ}の{床|ゆか}が{下|さ}がったり、{最悪|さいあく}の{場合|ばあい}は{崩|くず}れたりします。そのため、{耐力壁|たいりょくへき}を{変更|へんこう}する{前|まえ}には{専門家|せんもんか}が{計算|けいさん}し、{市|し}への{届|とど}け{出|で}が{必要|ひつよう}です。{反対|はんたい}は「lätt vägg」や「mellanvägg」と{呼|よ}ばれ、{部屋|へや}を{仕切|しき}るだけで{何|なに}も{支|ささ}えていません。'})
fix('s.stomme.1', explanation={
 'sv': 'Stommen är det man ser när ett hus byggs, innan det har fått fasad och väggar inne. I ett trähus består stommen mest av trä, till exempel reglar, i ett höghus ofta av betong och stål. När stommen är klar säger man att huset är rest. En bärande vägg är en del av stommen.',
 'ja': '「stomme」は、{家|いえ}を{建|た}てている{途中|とちゅう}、{外壁|がいへき}や{内壁|ないへき}がつく{前|まえ}に{見|み}える{部分|ぶぶん}です。{木造|もくぞう}{住宅|じゅうたく}では{主|おも}に{間柱|まばしら}などの{木材|もくざい}、{高層|こうそう}ビルではコンクリートや{鉄骨|てっこつ}でできています。{骨組|ほねぐ}みができあがると、{家|いえ}が「rest（{建|た}ち{上|あ}がった）」と{言|い}います。{耐力壁|たいりょくへき}は{骨組|ほねぐ}みの{一部|いちぶ}です。'})
reading = ('Hur ett hus står stadigt', [
 'Ett hus måste bära sin egen tyngd, men också snö på taket och människor och möbler inne i rummen. Den del som tar emot all denna tyngd kallas husets stomme. Stommen kan vara av trä, stål eller betong, och den leder ner tyngden genom huset till grunden och marken.',
 'Alla väggar är inte lika viktiga för stommen. En bärande vägg bär upp golvet ovanför eller taket. En lätt vägg skiljer bara två rum åt. I svenska trähus består en lätt vägg ofta av reglar av trä som står med jämnt avstånd, och på dem skruvar man fast gipsskivor. Om man knackar på en sådan vägg låter det tomt mellan reglarna.',
 'Grunden är lika viktig som väggarna. I Sverige måste man tänka på tjälen. När vattnet i marken fryser på vintern tar isen mer plats än vattnet, och marken kan lyfta sig flera centimeter. På våren tinar den igen. Därför bygger man grunden så djupt att tjälen inte når under den, eller så skyddar man marken mot kyla.',
 'På mjuk lera kan marken inte bära ett tungt hus. Då slår man ner pålar av betong eller trä genom leran tills de står på fast berg. Huset vilar sedan på pålarna. Utan pålar kan huset få sättningar: marken under huset sjunker lite, ofta mer på ena sidan än på den andra.',
 'Sättningar märks ofta som en spricka i väggen eller som en dörr som har blivit svår att stänga. Små sättningar är vanliga under de första åren. Om en spricka blir större med tiden bör man däremot be en konstruktör titta på huset. En konstruktör räknar på hur stommen och grunden bär tyngden och föreslår vad man kan göra.'],
 [ch('q1', 'detail', 'Vad gör en lätt vägg, enligt texten?', ['Den skiljer bara två rum åt', 'Den bär upp taket', 'Den bär golvet ovanför', 'Den skyddar grunden mot kyla'],
     'En lätt vägg skiljer bara två rum åt.', '{軽|かる}い{壁|かべ}（{間仕切|まじき}り{壁|かべ}）は、{二|ふた}つの{部屋|へや}を{分|わ}けるだけです。'),
  tf('q2', 'detail', 'Man slår ner pålar genom leran tills de står på fast berg.', True,
     'Då slår man ner pålar av betong eller trä genom leran tills de står på fast berg.', 'コンクリートや{木|き}の{杭|くい}を、{固|かた}い{岩盤|がんばん}に{届|とど}くまで{粘土|ねんど}に{打|う}ち{込|こ}みます。'),
  ch('q3', 'usage', 'Vilket ord passar? I en lätt vägg skruvar man fast gipsskivorna på … av trä.', ['reglar', 'pålar', 'sprickor', 'tak'],
     'I svenska trähus består en lätt vägg ofta av reglar av trä som står med jämnt avstånd, och på dem skruvar man fast gipsskivor.', '{石膏|せっこう}ボードは、{一定|いってい}の{間隔|かんかく}で{立|た}っている{木|き}の{間柱|まばしら}（reglar）にねじで{留|と}めます。'),
  tf('q4', 'inference', 'En grund som inte ligger djupt nog kan lyftas när marken fryser.', True,
     'Därför bygger man grunden så djupt att tjälen inte når under den, eller så skyddar man marken mot kyla.', '{凍|こお}った{地面|じめん}は{持|も}ち{上|あ}がるので、{凍結|とうけつ}が{基礎|きそ}の{下|した}まで{届|とど}かないように{深|ふか}く{作|つく}ります。{浅|あさ}い{基礎|きそ}は{持|も}ち{上|あ}げられるおそれがあります。'),
  ch('q5', 'inference', 'Vad bör man göra om en spricka i väggen blir större med tiden?', ['Be en konstruktör titta på huset', 'Måla över den', 'Riva väggen', 'Vänta tills våren'],
     'Om en spricka blir större med tiden bör man däremot be en konstruktör titta på huset.', 'ひびがだんだん{大|おお}きくなるなら、{設計者|せっけいしゃ}に{家|いえ}を{見|み}てもらうべきです。')])
conv = ('Ni pratar om hur hus byggs där ni kommer ifrån och i Sverige.',
 ['Vad är stommen gjord av i hus där du kommer ifrån?', 'Hur kan man ta reda på om en vägg är bärande?',
  'Fryser marken på vintern där du har bott? Hur märks det?', 'Har du sett en spricka i en vägg? Vad tror du att den berodde på?'])
fd(2, 'grund-stomme-och-vaggar', 'Grund, stomme och väggar', '{基礎|きそ}、{骨組|ほねぐ}み、{壁|かべ}',
   'Lär dig förklara hur ett hus bär sin tyngd, vad som skiljer en bärande vägg från en lätt vägg och varför grunden måste klara frusen och mjuk mark.',
   '{家|いえ}がどのように{自分|じぶん}の{重|おも}さを{支|ささ}えるか、{耐力壁|たいりょくへき}と{軽|かる}い{壁|かべ}の{違|ちが}い、そして{基礎|きそ}が{凍|こお}った{地面|じめん}や{柔|やわ}らかい{地面|じめん}に{耐|た}えなければならない{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'hus'])
