import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Orden hade inga okända ordformer längs vägen; bara texten skrivs om.
reading = ('Att hitta en punkt', [
 'Ett koordinatsystem är tvådimensionellt. Det har en x-axel åt sidan och en y-axel uppåt. När man ska rita upp ett koordinatsystem, drar man först de två axlarna. Sedan ska man gradera dem. Det betyder att man sätter små streck med samma avstånd och skriver tal vid dem.',
 'Skalan visar hur stora stegen är. Om man ritar på rutat papper, kan en ruta vara 1, men den kan också vara 5 eller 10. Det beror på hur stora talen är. Om talen går upp till 100, är det bra att låta varje ruta vara 10.',
 'Var en punkt ligger visar man med ett talpar, till exempel (3, 2). Det första talet är x-koordinaten. Det visar hur långt åt höger eller vänster man ska gå från origo. Det andra talet är y-koordinaten. Det visar hur långt upp eller ner man ska gå. Till punkten (3, 2) går man alltså tre steg åt höger och två steg upp. Ordningen är viktig: (2, 3) är en annan punkt.',
 'Axlarna delar koordinatsystemet i fyra kvadranter. I första kvadranten, uppe till höger, är båda koordinaterna positiva. Punkten (−4, −1) ligger i tredje kvadranten, nere till vänster, eftersom båda talen är negativa.'],
 [ch('q1', 'detail', 'Vad betyder det att gradera en axel?', ['Att sätta streck och tal med samma avstånd', 'Att dra axeln på rutat papper', 'Att dela systemet i fyra delar', 'Att skriva ett talpar'],
     'Det betyder att man sätter små streck med samma avstånd och skriver tal vid dem.', '{軸|じく}に{同|おな}じ{間隔|かんかく}で{小|ちい}さな{線|せん}と{数|かず}をつけることです。'),
  ch('q2', 'inference', 'Vilken är x-koordinaten för punkten (6, 1)?', ['6', '1', '7', '5'],
     'Det första talet är x-koordinaten.', '{最初|さいしょ}の{数|かず}がx{座標|ざひょう}なので、6です。'),
  ch('q3', 'inference', 'I vilken kvadrant ligger punkten (5, 2)?', ['Den första', 'Den andra', 'Den tredje', 'Den fjärde'],
     'I första kvadranten, uppe till höger, är båda koordinaterna positiva.', '5も2も{正|せい}の{数|かず}なので、{第一象限|だいいちしょうげん}にあります。'),
  tf('q4', 'detail', 'Talparen (2, 3) och (3, 2) visar samma punkt.', False,
     'Ordningen är viktig: (2, 3) är en annan punkt.', '{順番|じゅんばん}が{大切|たいせつ}なので、(2, 3) と (3, 2) は{別|べつ}の{点|てん}です。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Om talen går upp till 100, ska man välja en annan … på axeln.”', ['skala', 'kvadrant', 'koordinat', 'ruta'],
     'Skalan visar hur stora stegen är.', '{目盛|めも}りの{間隔|かんかく}のことなので「skala」です。')])
conv = ('Ni pratar om hur man beskriver var något finns, på papper och i verkligheten.',
 ['Har du använt koordinater på en karta eller i en app? När?', 'Hur skulle du förklara för en vän hur man hittar punkten (−2, 3)?',
  'Vilka spel känner du till där man använder rutor och koordinater?', 'Varför tror du att ordningen i ett talpar är viktig?'])
gk(221, 'punkter-och-axlar', 'Punkter och axlar', '{点|てん}と{座標軸|ざひょうじく}',
   'Lär dig rita upp och gradera ett koordinatsystem, välja en skala och beskriva var en punkt ligger med två tal.',
   '{座標系|ざひょうけい}をかいて{目盛|めも}りをつけ、{目盛|めも}りの{間隔|かんかく}を{選|えら}び、{二|ふた}つの{数|かず}で{点|てん}の{位置|いち}を{表|あらわ}せるようになります。',
   'B2', reading, conv, tags=['matematik', 'koordinatsystem'])
