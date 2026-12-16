import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.lasermätare.1', defSv='Ett verktyg med batteri som mäter avstånd med en stark, smal ljusstråle.',
 defJa='{電池|でんち}で{動|うご}き、{強|つよ}くて{細|ほそ}い{光|ひかり}で{距離|きょり}を{測|はか}る{道具|どうぐ}。',
 explanation={
 'sv': 'En lasermätare skickar en liten röd prick av ljus mot en vägg och visar avståndet direkt på en skärm. Den är praktisk för långa mått, till exempel ett helt rum, när man arbetar ensam. För korta mått på en liten bit trä använder man hellre tumstock, måttband eller skjutmått.',
 'ja': 'レーザー{距離計|きょりけい}は{赤|あか}い{光|ひかり}の{小|ちい}さな{点|てん}を{壁|かべ}に{当|あ}てて、{距離|きょり}をすぐ{画面|がめん}に{表示|ひょうじ}します。{部屋|へや}{全体|ぜんたい}のような{長|なが}い{距離|きょり}を{一人|ひとり}で{測|はか}るときに{便利|べんり}です。{材料|ざいりょう}の{短|みじか}い{寸法|すんぽう}を{測|はか}るときは、{折尺|おりじゃく}やメジャー、ノギスを{使|つか}うほうがよいでしょう。'})
fix('s.noggrann.1', defSv='Som tänker mycket på detaljerna när man gör något, eller som görs på det sättet.',
 explanation={
 'sv': 'Den som är noggrann kontrollerar detaljerna och gör saker ordentligt. Man kan säga både en noggrann person och en noggrann mätning. Motsatsen är slarvig.',
 'ja': '「noggrann」な{人|ひと}は{細|こま}かいところを{確|たし}かめ、きちんと{作業|さぎょう}します。「en noggrann person（{丁寧|ていねい}な{人|ひと}）」とも「en noggrann mätning（{正確|せいかく}な{測定|そくてい}）」とも{言|い}えます。{反対|はんたい}の{意味|いみ}の{言葉|ことば}は「slarvig」です。'})
reading = ('Att mäta rätt', [
 'Den som bygger något av trä, till exempel en hylla eller ett köksskåp, behöver mäta rätt. Ett fel på några millimeter kan göra att delarna inte passar ihop. Därför finns det många olika verktyg för att mäta.',
 'Det vanligaste är tumstocken, som man kan vika ihop och som ofta är två meter lång. Ett måttband är mjukt och passar för runda saker, men i verkstaden används oftare ett måttband av metall som rullas upp i en liten låda. För långa mått, till exempel ett helt rum, kan man använda en lasermätare. Den visar avståndet till väggen på några sekunder.',
 'För mycket små mått, som hur tjock en skruv är, använder man ett skjutmått. Det mäter på en tiondels millimeter. Med ett vattenpass ser man om en hylla är vågrät: bubblan ska ligga i mitten.',
 'När man har mätt markerar man var man ska såga med en snickarpenna. Pennan är platt, så att den inte rullar ner från arbetsbänken. Långa brädor lägger man på två sågbockar medan man sågar.',
 'Den viktigaste regeln är att vara noggrann. Många snickare säger: ”Mät två gånger, såga en gång.” Om man kontrollmäter innan man sågar, kan man hitta ett fel medan det fortfarande går att rätta.'],
 [ch('q1', 'detail', 'Vad använder man för att mäta hur tjock en skruv är?', ['Ett skjutmått', 'En tumstock', 'En lasermätare', 'Ett vattenpass'],
     'För mycket små mått, som hur tjock en skruv är, använder man ett skjutmått.', 'ねじの{太|ふと}さのようなとても{小|ちい}さな{寸法|すんぽう}はノギスで{測|はか}ります。'),
  tf('q2', 'detail', 'En snickarpenna är rund.', False,
     'Pennan är platt, så att den inte rullar ner från arbetsbänken.', '{大工用|だいくよう}{鉛筆|えんぴつ}は{平|ひら}たいので、{作業台|さぎょうだい}から{転|ころ}がり{落|お}ちません。'),
  ch('q3', 'usage', 'Var ska bubblan ligga i ett vattenpass när hyllan är vågrät?', ['I mitten', 'Längst till vänster', 'Längst till höger', 'Utanför vattenpasset'],
     'Med ett vattenpass ser man om en hylla är vågrät: bubblan ska ligga i mitten.', '{棚|たな}が{水平|すいへい}なら、{泡|あわ}は{真|ま}ん{中|なか}にあります。'),
  tf('q4', 'inference', 'En lasermätare passar bäst för långa mått.', True,
     'För långa mått, till exempel ett helt rum, kan man använda en lasermätare.', 'レーザー{距離計|きょりけい}は、{部屋|へや}{全体|ぜんたい}のような{長|なが}い{距離|きょり}を{測|はか}るのに{向|む}いています。'),
  ch('q5', 'inference', 'Varför ska man kontrollmäta innan man sågar?', ['Då kan man hitta ett fel medan det går att rätta', 'Då går det snabbare att såga', 'Då behöver man ingen sågbock', 'Då blir brädan längre'],
     'Om man kontrollmäter innan man sågar, kan man hitta ett fel medan det fortfarande går att rätta.', '{切|き}る{前|まえ}に{測|はか}り{直|なお}せば、まだ{直|なお}せるうちに{間違|まちが}いを{見|み}つけられます。')])
conv = ('Ni pratar om att mäta och bygga saker själv.',
 ['Vilka mätverktyg har du hemma?', 'Har du mätt fel någon gång? Vad hände?',
  'Är du en noggrann person, eller gör du saker snabbt?', 'Vad skulle du vilja bygga av trä?'])
fo(266, 'matverktyg', 'Mätverktyg', '{測定工具|そくていこうぐ}',
   'Lär dig välja rätt verktyg för att mäta och markera när du bygger något, och förklara varför man ska mäta noggrant.',
   'ものを{作|つく}るときに{測|はか}ったり{印|しるし}をつけたりするための{正|ただ}しい{道具|どうぐ}を{選|えら}び、なぜ{正確|せいかく}に{測|はか}るべきなのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'verktyg'])
