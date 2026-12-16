import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.besikta.1', defSv='Låta en tekniker undersöka en bil eller ett hus noga, för att se att allt är säkert och i ordning.')
reading = ('När bilen säger ifrån', [
 'En bil som går sönder visar det ofta innan den stannar. Ett missljud, en lampa som lyser eller en motor som går ojämnt är tecken på att något är fel. Att felsöka betyder att man försöker hitta orsaken steg för steg, i stället för att gissa och byta delar.',
 'Ljuden säger mycket. Om det skramlar under bilen sitter oftast något löst, till exempel avgasröret eller en plåt. Om det tjuter när man startar bilen eller svänger kan en rem vara sliten. Om det knackar inifrån motorn är det allvarligare: det kan bero på för lite olja eller slitna delar, och då ska man inte köra långt.',
 'Om motorn hackar tappar bilen fart en kort stund och går sedan igen. Det händer ofta när det är kallt ute. I moderna bilar sparar datorn en felkod när något sådant händer. Med en felkodsläsare, som man kopplar in under ratten, kan verkstaden eller man själv läsa koden och få veta ungefär var felet finns.',
 'När felet är lagat ska man provköra bilen. Man kör en sträcka på olika vägar och lyssnar efter samma ljud. Först när bilen går som den ska vet man att felet verkligen är borta.',
 'I Sverige måste man besikta personbilar regelbundet. Om teknikern hittar fel som måste lagas blir bilen underkänd, och då behövs en ombesiktning inom en viss tid. Om felen är farliga, eller om man har glömt att besikta bilen i tid, kan bilen få körförbud. Då får man bara köra kortaste vägen till en verkstad eller till besiktningen.'],
 [ch('q1', 'detail', 'Vad kan det betyda om det skramlar under bilen?', ['Att något sitter löst', 'Att motorn har för lite olja', 'Att bilen har körförbud', 'Att remmen är ny'],
     'Om det skramlar under bilen sitter oftast något löst, till exempel avgasröret eller en plåt.', '{車|くるま}の{下|した}でガタガタ{音|おと}がするときは、たいてい{何|なに}かが{緩|ゆる}んでいます。'),
  tf('q2', 'detail', 'Man kopplar in en felkodsläsare under ratten.', True,
     'Med en felkodsläsare, som man kopplar in under ratten, kan verkstaden eller man själv läsa koden och få veta ungefär var felet finns.', '{故障診断機|こしょうしんだんき}はハンドルの{下|した}につなぎます。'),
  ch('q3', 'usage', 'Vilket ord passar i meningen ”Bilen blev underkänd och måste på … inom en månad”?', ['ombesiktning', 'körförbud', 'felkodsläsare', 'missljud'],
     'Om teknikern hittar fel som måste lagas blir bilen underkänd, och då behövs en ombesiktning inom en viss tid.', '{不合格|ふごうかく}になった{車|くるま}は、{決|き}められた{期間|きかん}の{中|なか}で{再検査|さいけんさ}を{受|う}けます。'),
  tf('q4', 'inference', 'Det är lika allvarligt när det knackar i motorn som när det skramlar under bilen.', False,
     'Om det knackar inifrån motorn är det allvarligare: det kan bero på för lite olja eller slitna delar, och då ska man inte köra långt.', 'エンジンの{中|なか}からカンカン{音|おと}がするほうが{深刻|しんこく}です。'),
  ch('q5', 'inference', 'Varför ska man provköra bilen efter en reparation?', ['För att se att felet verkligen är borta', 'För att få en ny felkod', 'För att slippa besiktningen', 'För att motorn ska hacka'],
     'Först när bilen går som den ska vet man att felet verkligen är borta.', '{車|くるま}がちゃんと{走|はし}って{初|はじ}めて、{故障|こしょう}が{本当|ほんとう}に{直|なお}ったとわかります。')])
conv = ('Ni pratar om bilar som går sönder och om besiktning.',
 ['Har du hört ett konstigt ljud från en bil eller en maskin? Vad gjorde du?', 'Skulle du försöka laga en bil själv? Varför eller varför inte?',
  'Hur fungerar besiktning av bilar i Japan?', 'Tycker du att bilar ska kontrolleras ofta? Varför?'])
fd(130, 'felsoka-bilens-funktioner', 'Felsöka bilens funktioner', '{車|くるま}の{故障|こしょう}を{探|さが}す',
   'Lär dig beskriva ljud och tecken på fel i en bil, berätta hur man hittar orsaken och förklara hur besiktning och körförbud fungerar i Sverige.',
   '{車|くるま}の{音|おと}や{故障|こしょう}のしるしを{説明|せつめい}し、{原因|げんいん}の{見|み}つけ{方|かた}を{話|はな}し、スウェーデンの{車検|しゃけん}と{運行禁止|うんこうきんし}のしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fordon'])
