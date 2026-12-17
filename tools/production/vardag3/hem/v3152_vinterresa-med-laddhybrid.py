import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Karin kör till Östersund', [
 'I februari ska Karin hälsa på sin bror i Östersund. Hon lånar sin pappas bil. Det är en ny laddhybrid. Hans gamla bil hade manuell växellåda, men den här är mycket lättare att köra.',
 'Innan hon åker visar pappa instrumentbrädan. – Här ser du hur mycket el det finns kvar i batteriet. Räckvidden är kort på vintern, så du kör nog mest på bensin på motorvägen. Laddkabeln ligger i bagageluckan.',
 'Efter tre timmar stannar Karin för att äta lunch. Bredvid restaurangen finns en snabbladdare. Medan hon äter laddar hon bilen. När hon kommer tillbaka är batteriet nästan fullt.',
 'Längre norrut blir vägen smal och full av is. Karin ser en trafikskylt med en bil som sladdar. Hon kör långsamt. Men framför henne sladdar en annan bil och glider av vägen ut i snön.',
 'Karin stannar och frågar om alla mår bra. Ingen är skadad, men bilen sitter fast i snön. Föraren ringer efter en bärgningsbil. Karin väntar med honom tills den kommer. Sedan kör hon vidare, ännu lite långsammare än innan.'],
 [ch('q1', 'detail', 'Vad för slags bil lånar Karin?', ['En laddhybrid', 'En gammal bil med manuell växellåda', 'En bärgningsbil', 'En bil som bara går på bensin'],
     'Det är en ny laddhybrid.', 'カーリンが{借|か}りるのは{新|あたら}しいプラグインハイブリッド{車|しゃ}です。'),
  ch('q2', 'inference', 'Varför tror pappa att Karin mest kommer att köra på bensin?', ['Räckvidden på el är kort på vintern.', 'Det finns inga snabbladdare.', 'Laddkabeln är trasig.', 'Bensin är billigare.'],
     'Räckvidden är kort på vintern, så du kör nog mest på bensin på motorvägen.', '{冬|ふゆ}は{電気|でんき}での{航続距離|こうぞくきょり}が{短|みじか}いので、ほとんどガソリンで{走|はし}るだろうと{思|おも}っています。'),
  tf('q3', 'detail', 'Karin laddar bilen medan hon äter lunch.', True,
     'Medan hon äter laddar hon bilen.', 'カーリンは{昼|ひる}ごはんを{食|た}べている{間|あいだ}に{車|くるま}を{充電|じゅうでん}します。'),
  ch('q4', 'usage', 'Vad betyder det att en bil ”sladdar”?', ['Den glider åt sidan på vägen.', 'Den kör mycket fort.', 'Den laddar batteriet.', 'Den stannar vid en skylt.'],
     'Men framför henne sladdar en annan bil och glider av vägen ut i snön.', '「sladda」は、{車|くるま}が{横|よこ}に{滑|すべ}ってコントロールできなくなることです。'),
  tf('q5', 'inference', 'Olyckan gör Karin mer försiktig.', True,
     'Sedan kör hon vidare, ännu lite långsammare än innan.', 'カーリンは{前|まえ}よりもっとゆっくり{走|はし}るので、さらに{気|き}をつけるようになりました。')])
conv = ('Ni pratar om bilar och om att köra på vintern.',
 ['Har du kört en elbil eller en laddhybrid? Hur var det?', 'Har du kört bil med manuell växellåda?', 'Vad är viktigt när man kör på vintervägar?', 'Är elbilar vanliga i Japan? Varför eller varför inte?'])
v3(152, 'vinterresa-med-laddhybrid', 'Vinterresa med laddhybrid', 'プラグインハイブリッド{車|しゃ}で{冬|ふゆ}のドライブ',
   'Lär dig prata om olika slags bilar, ladda och tanka på en lång resa och berätta vad som händer när en bil kör av vägen på vintern.',
   'いろいろな{種類|しゅるい}の{車|くるま}について{話|はな}し、{長|なが}いドライブで{充電|じゅうでん}や{給油|きゅうゆ}をして、{冬|ふゆ}に{車|くるま}が{道|みち}から{外|はず}れたときのことを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'bil', 'vinter'])
