import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Solen som klocka och kalender', [
 'Långt innan det fanns klockor mätte människor tiden med hjälp av himlen. En mycket enkel klocka är ett solur, där skuggan från en pinne visar vad klockan är. Ett solur visar soltid: klockan är tolv när solen står som högst på himlen, rakt i söder.',
 'Soltiden är inte densamma överallt. Solen står högst lite tidigare på platser längre österut, ungefär fyra minuter för varje grad. Förr hade därför varje stad sin egen tid. När järnvägen kom blev det för krångligt, och man införde tidszoner. Man räknar dem från nollmeridianen, linjen för noll grader som går genom London.',
 'Solen visar också hur långt norrut man är. Ju längre norrut man kommer, desto lägre står solen mitt på dagen. Förr mätte sjömännen vinkeln mellan solen och horisonten och kunde på så sätt räkna ut sin latitud, alltså hur långt norr om ekvatorn de var.',
 'Kalendern bygger på solåret, tiden det tar för jorden att gå ett varv runt solen, ungefär 365 dagar och nästan sex timmar. För att kalendern ska följa årstiderna lägger man till en extra dag vart fjärde år. I dag använder nästan hela världen den gregorianska kalendern. Sverige bytte till den år 1753, och Japan år 1873.',
 'Under året ser solen ut att vandra genom tolv stjärnbilder längs ekliptikan. Det bandet kallas djurkretsen. Vid vårdagjämningen står solen i vårpunkten, där ekliptikan korsar himmelsekvatorn. Solens rörelse bland stjärnorna är skenbar. Det är jorden som rör sig, inte solen. I astrologin har varje del av djurkretsen ett stjärntecken, men det säger inget om hur en människa är.'],
 [ch('q1', 'detail', 'Vad visar ett solur?', ['Soltid', 'Tiden i London', 'Tiden i mobilen', 'Vilken månad det är'],
     'Ett solur visar soltid: klockan är tolv när solen står som högst på himlen, rakt i söder.', '{日時計|ひどけい}は{太陽時|たいようじ}を{示|しめ}します。'),
  ch('q2', 'inference', 'Varför införde man tidszoner?', ['Varje stad hade sin egen tid, och det blev krångligt med järnvägen', 'Soluren gick sönder', 'Solen stod högst samtidigt överallt', 'Man flyttade nollmeridianen'],
     'När järnvägen kom blev det för krångligt, och man införde tidszoner.', '{町|まち}ごとに{時刻|じこく}が{違|ちが}うと{鉄道|てつどう}に{不便|ふべん}だったので、タイムゾーンができました。'),
  tf('q3', 'detail', 'Ju längre norrut man kommer, desto högre står solen mitt på dagen.', False,
     'Ju längre norrut man kommer, desto lägre står solen mitt på dagen.', '{北|きた}へ{行|い}くほど、{昼|ひる}の{太陽|たいよう}は{低|ひく}くなります。'),
  ch('q4', 'detail', 'När bytte Sverige till den gregorianska kalendern?', ['1753', '1873', '1582', '1884'],
     'Sverige bytte till den år 1753, och Japan år 1873.', 'スウェーデンは1753{年|ねん}にグレゴリオ{暦|れき}に{切|き}り{替|か}えました。'),
  tf('q5', 'usage', 'Solens rörelse genom djurkretsen är skenbar.', True,
     'Solens rörelse bland stjärnorna är skenbar.', '{太陽|たいよう}が{星|ほし}の{間|あいだ}を{動|うご}くのは{見|み}かけだけで、{実際|じっさい}に{動|うご}いているのは{地球|ちきゅう}です。')])
conv = ('Ni pratar om tid, kalendrar och stjärntecken.',
 ['Vilket stjärntecken är du? Tror du att det säger något om dig?', 'Har du sett ett solur någonstans? Var?',
  'Använder man någon annan kalender i Japan än den gregorianska, till exempel för år?', 'Hur skulle livet vara om varje stad hade sin egen tid?'])
F = [('Sverige övergick till den gregorianska kalendern 1753 och Japan 1873.', 'Nationalencyklopedin, ”gregorianska kalendern”', 'aldrig'),
     ('Ett tropiskt år (solår) är cirka 365 dagar, 5 timmar och 49 minuter.', 'Encyclopaedia Britannica, ”tropical year”', 'aldrig')]
fd(459, 'tidmatning-med-himlakroppar', 'Tidmätning med himlakroppar', '{天体|てんたい}による{時間|じかん}の{測|はか}り{方|かた}',
   'Lär dig förklara hur människor har mätt tid, plats och årets gång med hjälp av solen och stjärnorna.',
   '{人々|ひとびと}が{太陽|たいよう}や{星|ほし}を{使|つか}って、{時間|じかん}、{場所|ばしょ}、{一年|いちねん}の{流|なが}れをどのように{測|はか}ってきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'tid'], factSources=F)
