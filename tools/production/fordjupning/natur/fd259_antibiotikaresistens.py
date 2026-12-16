import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.penicillin.1', examples=[
 {'sv': 'Läkaren skrev ut penicillin mot infektionen i halsen.', 'ja': '{医者|いしゃ}は{喉|のど}の{感染症|かんせんしょう}にペニシリンを{処方|しょほう}しました。'}])
reading = ('När medicinen slutar fungera', [
 'Antibiotika är medicin som dödar bakterier. Den hjälper mot en bakterieinfektion, till exempel halsfluss eller lunginflammation, men inte mot virus. Den första sorten av antibiotika var penicillin. Det fick man från början fram ur ett mögel, och det började användas i stor skala på 1940-talet. Innan dess dog många människor av lunginflammation och av sår som blev infekterade.',
 'För att veta om en infektion beror på bakterier tar läkaren ofta ett prov, till exempel från halsen eller från ett sår. Provet skickas på odling. På laboratoriet får bakterierna växa i några dagar. Sedan kan man se vilka bakterier det är och vilken antibiotika som biter på dem.',
 'Om läkaren skriver ut antibiotika, får patienten ofta en kur som pågår i fem till tio dagar. Det är viktigt att fullfölja hela kuren, även om man mår bättre efter några dagar. Annars kan sjukdomen komma tillbaka.',
 'Problemet är att bakterier kan förändras. När man tar antibiotika, dör de flesta bakterierna, men några få kan tåla medicinen och överleva. De delar sig och blir fler. Efter en tid hjälper medicinen inte längre mot dem. Bakterierna har då blivit motståndskraftiga mot antibiotika, och det är ett av de största hoten mot människors hälsa i världen.',
 'Därför är läkare i Sverige noga med att bara skriva ut antibiotika när det verkligen behövs. Många infektioner i halsen går över av sig själva. Ju mindre antibiotika som används, desto längre fortsätter den att fungera när vi verkligen behöver den.'],
 [ch('q1', 'detail', 'Vad fick man penicillin ur från början?', ['Ett mögel', 'En bakterie', 'Ett virus', 'En växt'],
     'Det fick man från början fram ur ett mögel, och det började användas i stor skala på 1940-talet.', 'ペニシリンはもともとカビから{作|つく}られました。'),
  ch('q2', 'usage', 'Vad betyder det att ett prov skickas på odling?', ['Bakterierna i provet får växa på ett laboratorium', 'Provet kastas efter några dagar', 'Patienten får medicin direkt', 'Provet används för att göra penicillin'],
     'Provet skickas på odling. På laboratoriet får bakterierna växa i några dagar.', '{検体|けんたい}を{検査室|けんさしつ}に{送|おく}り、{細菌|さいきん}を{数日|すうじつ}{増|ふ}やして{調|しら}べます。'),
  tf('q3', 'detail', 'Man kan sluta ta antibiotika när man mår bättre.', False,
     'Det är viktigt att fullfölja hela kuren, även om man mår bättre efter några dagar.', 'よくなっても、{処方|しょほう}された{薬|くすり}は{最後|さいご}まで{飲|の}むことが{大切|たいせつ}です。'),
  ch('q4', 'inference', 'Hur kan bakterier bli motståndskraftiga mot antibiotika?', ['Bakterier som tål medicinen överlever och blir fler', 'Patienter tar för lite vatten', 'Virus äter upp bakterierna', 'Penicillinet blir för gammalt'],
     'När man tar antibiotika, dör de flesta bakterierna, men några få kan tåla medicinen och överleva.', '{薬|くすり}に{耐|た}えられる{細菌|さいきん}が{生|い}き{残|のこ}り、{増|ふ}えていくからです。'),
  tf('q5', 'inference', 'Läkare i Sverige försöker använda så lite antibiotika som möjligt.', True,
     'Därför är läkare i Sverige noga med att bara skriva ut antibiotika när det verkligen behövs.', 'スウェーデンの{医者|いしゃ}は、{本当|ほんとう}に{必要|ひつよう}なときだけ{抗生物質|こうせいぶっしつ}を{処方|しょほう}するよう{気|き}をつけています。')])
conv = ('Ni pratar om antibiotika och om att vara sjuk.',
 ['Har du fått antibiotika någon gång? Vad var det för sjukdom?', 'Får man lättare antibiotika av läkaren i Japan än i Sverige, tror du?',
  'Varför tror du att en del slutar ta sin medicin för tidigt?', 'Vad kan vanliga människor göra för att antibiotika ska fortsätta att fungera?'])
fd(259, 'antibiotikaresistens', 'Antibiotikaresistens', '{抗生物質|こうせいぶっしつ}への{耐性|たいせい}',
   'Lär dig förklara hur man behandlar en bakterieinfektion och varför bakterier kan sluta påverkas av medicin, och diskutera hur man undviker det.',
   '{細菌感染|さいきんかんせん}がどのように{治療|ちりょう}されるか、なぜ{細菌|さいきん}に{薬|くすり}が{効|き}かなくなることがあるかを{説明|せつめい}し、それを{防|ふせ}ぐ{方法|ほうほう}について{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['biologi', 'medicin'])
