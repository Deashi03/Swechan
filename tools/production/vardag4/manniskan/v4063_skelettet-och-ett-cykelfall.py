import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Anders och cykeln', [
 'Anders cyklar till jobbet varje dag. En morgon i oktober är vägen våt av löv, och han ramlar rakt över styret. Han landar på axeln och på handen.',
 'På sjukhuset tar de röntgenbilder. Läkaren Ali visar bilderna på en skärm. – Du har brutit nyckelbenet, säger han, och ett litet ben i handleden. Två revben har också fått ett slag, men de är inte brutna.',
 'I rummet står ett skelett av plast. Ali pekar på det. – Du hade tur, säger han. Kraniet skyddar hjärnan, men det var bra att du hade hjälm. Ryggraden ser också bra ut. Den består av många små kotor, från halsen ner till svanskotan.',
 'Han pekar på bröstbenet mitt på bröstet och på bäckenet längst ner. – Bäckenet och höftbenen är hela. Det är bra, för en skada där tar mycket längre tid att läka.',
 'Handleden ska Ali gipsa. – Nyckelbenet gipsar man oftast inte, säger han. Armen får hänga i ett band runt halsen i stället, så att den kan vila. Anders suckar. Sex veckor utan cykel. Men han är glad att det inte var värre.'],
 [ch('q1', 'detail', 'Varför ramlar Anders?', ['Vägen är våt av löv.', 'Det är is på vägen.', 'En bil kör in i honom.', 'Cykeln går sönder.'],
     'En morgon i oktober är vägen våt av löv, och han ramlar rakt över styret.', '{道|みち}が{落|お}ち{葉|ば}でぬれていて、{転|ころ}んでしまいました。'),
  tf('q2', 'detail', 'Anders har brutit två revben.', False,
     'Två revben har också fått ett slag, men de är inte brutna.', '{肋骨|ろっこつ}は{打|う}っただけで、{折|お}れていません。'),
  ch('q3', 'usage', 'Vad består ryggraden av?', ['Många små kotor', 'Ett enda långt ben', 'Revben och bröstben', 'Bäcken och höftben'],
     'Den består av många små kotor, från halsen ner till svanskotan.', '{背骨|せぼね}は{首|くび}から{尾骨|びこつ}までの{多|おお}くの{小|ちい}さな{椎骨|ついこつ}でできています。'),
  ch('q4', 'detail', 'Vad gör läkaren med handleden?', ['Han gipsar den.', 'Han opererar den.', 'Han lägger is på den.', 'Han gör ingenting.'],
     'Handleden ska Ali gipsa.', '{手首|てくび}はギプスで{固定|こてい}します。'),
  tf('q5', 'inference', 'Hjälmen skyddade Anders huvud.', True,
     'Kraniet skyddar hjärnan, men det var bra att du hade hjälm.', 'ヘルメットをかぶっていたので、{頭|あたま}は{無事|ぶじ}でした。')],
)
conv = ('Ni pratar om skelettet och om att bryta ben.',
 ['Har du någon gång brutit ett ben? Vilket?', 'Använder du hjälm när du cyklar? Varför eller varför inte?',
  'Vilka ben i kroppen tror du är lättast att bryta?', 'Hur är det att cykla till jobbet i Sverige och i Japan?'])
v4(63, 'skelettet-och-ett-cykelfall', 'Ben och skelettdelar', '{骨|ほね}と{骨格|こっかく}の{部分|ぶぶん}',
   'Lär dig vad de viktigaste delarna av skelettet heter och berätta om en olycka där man bryter något.',
   '{骨格|こっかく}のおもな{部分|ぶぶん}の{名前|なまえ}を{覚|おぼ}え、{骨|ほね}を{折|お}った{事故|じこ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kroppen', 'skador'])
