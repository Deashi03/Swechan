import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Karins morgnar', [
 'Karin bor i Uppsala och jobbar i Stockholm. Pendlingen tar en timme och tio minuter dörr till dörr. Själva restiden med tåget är bara fyrtio minuter, men hon måste också gå till stationen och vänta.',
 'Förut tog hon bilen. Men i rusningstid står bilarna i kö på vägen in till stan, och det var tidsödande. Nu tar hon tåget i stället.',
 'I våras började hon cykelpendla till stationen. Det är smidigt: hon behöver inte vänta på bussen, och hon rör på sig varje morgon.',
 'Men Karin har en ovana. Hon tittar på mobilen i sängen långt in på natten och är trött när klockan ringer. – Det är svårt att bryta en vana, säger hon till sin kollega Johan. Men jag ska försöka.',
 'Nu lägger hon mobilen i köket när hon går och lägger sig. Hon somnar tidigare och orkar mer på morgonen.',
 'På lördagar har hon sovmorgon. Då stannar hon i sängen till nio och dricker kaffe i lugn och ro.'],
 [ch('q1', 'detail', 'Hur lång tid tar Karins pendling dörr till dörr?', ['En timme och tio minuter', 'Fyrtio minuter', 'Två timmar', 'Tio minuter'],
     'Pendlingen tar en timme och tio minuter dörr till dörr.', '{家|いえ}から{職場|しょくば}まで、ドア・ツー・ドアで1{時間|じかん}10{分|ぷん}かかります。'),
  ch('q2', 'usage', 'Varför är restiden kortare än tiden dörr till dörr?', ['Restiden räknar bara tåget, inte promenaden och väntan.', 'Tåget är snabbare på lördagar.', 'Karin cyklar hela vägen.', 'Restiden räknar också bussen.'],
     'Själva restiden med tåget är bara fyrtio minuter, men hon måste också gå till stationen och vänta.', '{電車|でんしゃ}の{移動時間|いどうじかん}は40{分|ぷん}だけですが、「dörr till dörr」には{駅|えき}まで{行|い}く{時間|じかん}と{待|ま}ち{時間|じかん}も{入|はい}ります。'),
  tf('q3', 'detail', 'Karin tar bilen till jobbet nu.', False,
     'Nu tar hon tåget i stället.', 'カリンは{今|いま}、{車|くるま}ではなく{電車|でんしゃ}で{通勤|つうきん}しています。'),
  tf('q4', 'inference', 'Karin sov för lite på grund av mobilen.', True,
     'Hon tittar på mobilen i sängen långt in på natten och är trött när klockan ringer.', 'カリンは{夜遅|よるおそ}くまでベッドで{携帯|けいたい}を{見|み}ていたので、{朝|あさ}は{疲|つか}れていました。'),
  ch('q5', 'detail', 'Vad gör Karin på lördagar?', ['Hon har sovmorgon och dricker kaffe i lugn och ro.', 'Hon cykelpendlar.', 'Hon jobbar i Stockholm.', 'Hon står i kö med bilen.'],
     'På lördagar har hon sovmorgon.', '{土曜日|どようび}は{朝|あさ}ゆっくり{寝|ね}て、{落|お}ち{着|つ}いてコーヒーを{飲|の}みます。')])
conv = ('Ni pratar om era morgnar: hur ni tar er till jobbet eller skolan, och om vanor som ni vill ändra.',
 ['Hur lång tid tar din resa dörr till dörr?', 'Har du någon ovana som du vill bryta?', 'Skulle du vilja cykelpendla? Varför eller varför inte?', 'Hur är rusningstiden i Tokyo jämfört med i Stockholm?'])
v3(66, 'morgonvanor-och-pendling', 'Morgonvanor och pendling', '{朝|あさ}の{習慣|しゅうかん}と{通勤|つうきん}',
   'Lär dig berätta hur du tar dig till jobbet eller skolan, hur lång tid det tar och vilka vanor du har på morgonen och kvällen.',
   '{職場|しょくば}や{学校|がっこう}へどうやって{行|い}くか、どのくらい{時間|じかん}がかかるか、{朝|あさ}や{夜|よる}にどんな{習慣|しゅうかん}があるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'pendling'])
