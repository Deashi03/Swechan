import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Kenji målar fjällen', [
 'Kenji brukar fotografera fjällen, men i somras ville han prova något annat. Han gick en kurs i friluftsmåleri i Jämtland. Varje morgon bar deltagarna ut ett fältstaffli, en låda med färg och en termos kaffe.',
 'Första dagen målade de en utsikt över en sjö. – Börja med horisonten, sa kursledaren Elin. Sedan målar ni himlen och till sist det som ligger närmast. Kenji tyckte att fjällen kändes stora och lite ödsliga, utan ett enda hus. Dagen efter lade han sig på marken och målade en stor gran i grodperspektiv.',
 'Ljuset i fjällen skiftar hela tiden. På morgonen låg det dimma över sjön, och vid lunch var allt klart och skarpt. – Därför målar man snabbt när man målar utomhus, sa Elin. Ljuset väntar inte på dig.',
 'Sista kvällen målade Kenji en sjö i skymningen. Speglingen av bergen i vattnet blev det bästa i hela bilden. Elin tyckte att landskapet var stämningsfullt. – Det påminner om nationalromantiken, sa hon. Runt år 1900 ville många svenska konstnärer måla den nordiska naturen.',
 'Hemma i Stockholm gick Kenji till Prins Eugens Waldemarsudde. Prins Eugen var landskapsmålare, och hans hem på Djurgården är i dag ett museum. Där såg Kenji bilder av skärgården och idylliska sommarkvällar. – Nu vet jag hur svårt det är, tänkte han.'],
 [ch('q1', 'detail', 'Vad brukar Kenji göra i fjällen?', ['Fotografera', 'Fiska', 'Simma', 'Plocka bär'],
     'Kenji brukar fotografera fjällen, men i somras ville han prova något annat.', 'ケンジはふだん{山|やま}の{写真|しゃしん}を{撮|と}っています。'),
  ch('q2', 'detail', 'Vad ska man börja med enligt Elin?', ['Horisonten', 'Himlen', 'Det som ligger närmast', 'Husen'],
     '– Börja med horisonten, sa kursledaren Elin.', '{最初|さいしょ}に{地平線|ちへいせん}を{描|か}きます。'),
  ch('q3', 'usage', 'Vad betyder det att ljuset i fjällen skiftar?', ['Det ändrar sig hela tiden.', 'Det är alltid starkt.', 'Det kommer bara på morgonen.', 'Det syns inte i dimma.'],
     'Ljuset i fjällen skiftar hela tiden.', '「skifta」は{変|か}わることです。{山|やま}の{光|ひかり}は{朝|あさ}から{昼|ひる}まで{絶|た}えず{変|か}わります。'),
  tf('q4', 'detail', 'På morgonen låg det dimma över sjön.', True,
     'På morgonen låg det dimma över sjön, och vid lunch var allt klart och skarpt.', '{朝|あさ}は{湖|みずうみ}に{霧|きり}がかかっていました。'),
  tf('q5', 'inference', 'Prins Eugen bor fortfarande i sitt hus på Djurgården.', False,
     'Prins Eugen var landskapsmålare, och hans hem på Djurgården är i dag ett museum.', '{家|いえ}は{今|いま}は{美術館|びじゅつかん}になっています。')])
conv = ('Ni pratar om landskap, natur och konst.',
 ['Vilket landskap i Sverige eller Japan skulle du vilja måla?', 'Föredrar du fjäll, skog, skärgård eller stad? Varför?', 'När tycker du att ljuset är som vackrast: på morgonen, mitt på dagen eller i skymningen?', 'Har du en tavla eller ett foto av ett landskap hemma?'])
v4(52, 'landskapsmaleri', 'Landskapsmåleri', '{風景画|ふうけいが}',
   'Lär dig prata om att måla landskap utomhus: hur ljus och väder påverkar det man ser, och hur man beskriver känslan i ett landskap.',
   '{屋外|おくがい}で{風景画|ふうけいが}を{描|か}くことについて{話|はな}せるようになります。{光|ひかり}や{天気|てんき}が{見|み}えるものにどう{影響|えいきょう}するか、{風景|ふうけい}から{受|う}ける{気分|きぶん}をどう{言|い}い{表|あらわ}すかを{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'konst'],
   factSources=[('Prins Eugen (1865–1947) var landskapsmålare, och hans hem Waldemarsudde på Djurgården i Stockholm är i dag ett museum.', 'Prins Eugens Waldemarsudde; Nationalencyklopedin, uppslaget ”Eugen”', 'aldrig'),
                ('Nationalromantiken i Sverige omkring år 1900 skildrade gärna den nordiska naturen.', 'Nationalencyklopedin, uppslaget ”nationalromantik”', 'aldrig')])
