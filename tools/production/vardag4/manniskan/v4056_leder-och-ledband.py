import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Knät som inte höll', [
 'Johan spelar fotboll med några kollegor varje torsdag. En kväll vänder han snabbt med bollen, och det känns som om knät går åt fel håll. Han faller och kan inte spela mer.',
 'Nästa morgon är knät stort och svullet. När han försöker gå känns det instabilt, som om det inte vill hålla honom. Han går till vårdcentralen.',
 'Läkaren ritar en bild av knät. – Knät är en gångjärnsled, säger hon. Det kan böja sig fram och tillbaka, ungefär som en dörr. Höften och axeln är kulleder, som kan röra sig åt alla håll. Knät hålls ihop av ledband, och inne i knät finns två korsband som går i kors.',
 '– Mellan benen finns brosk, fortsätter hon. Menisken är en liten bit brosk som tar emot vikten när du går och hoppar. Runt hela leden finns en ledkapsel, och inne i den finns ledvätska, som gör att leden rör sig lätt. När man skadar knät blir det ofta mer vätska, och då svullnar det.',
 'Efter en undersökning med magnetkamera får Johan veta att ett korsband har gått av. Menisken är hel. – Du får träna med en sjukgymnast i flera månader, säger läkaren. Johan suckar. Det blir ingen fotboll på ett tag.'],
 [ch('q1', 'detail', 'Hur skadar sig Johan?', ['Han vänder snabbt med bollen.', 'Han halkar på isen.', 'Han ramlar av cykeln.', 'Han lyfter något tungt.'],
     'En kväll vänder han snabbt med bollen, och det känns som om knät går åt fel håll.', 'ボールを{持|も}って{急|きゅう}に{向|む}きを{変|か}えたとき、ひざが{変|へん}な{方向|ほうこう}に{曲|ま}がりました。'),
  ch('q2', 'usage', 'Vad betyder det att knät känns instabilt?', ['Det känns som om det inte håller honom.', 'Det gör inte ont.', 'Det är kallt.', 'Det har blivit mindre.'],
     'När han försöker gå känns det instabilt, som om det inte vill hålla honom.', '「instabil」は、ひざがしっかりせず、{体|からだ}を{支|ささ}えられないように{感|かん}じることです。'),
  tf('q3', 'detail', 'Knät kan röra sig åt alla håll.', False,
     '– Knät är en gångjärnsled, säger hon.', 'ひざは{蝶番関節|ちょうばんかんせつ}で、{前後|ぜんご}にしか{曲|ま}がりません。{全方向|ぜんほうこう}に{動|うご}くのは{肩|かた}と{股関節|こかんせつ}です。'),
  ch('q4', 'detail', 'Vad gör ledvätskan?', ['Den gör att leden rör sig lätt.', 'Den håller ihop benen.', 'Den tar emot vikten.', 'Den gör knät kallt.'],
     'Runt hela leden finns en ledkapsel, och inne i den finns ledvätska, som gör att leden rör sig lätt.', '{関節液|かんせつえき}は{関節|かんせつ}を{滑|なめ}らかに{動|うご}かします。'),
  tf('q5', 'inference', 'Johan kommer inte att spela fotboll på torsdag nästa vecka.', True,
     'Det blir ingen fotboll på ett tag.', '{何|なん}か{月|げつ}もリハビリが{必要|ひつよう}なので、しばらくサッカーはできません。')],
)
conv = ('Ni pratar om leder, skador och träning.',
 ['Har du någon gång skadat ett knä eller en annan led?', 'Vilka sporter tror du är svårast för knäna?',
  'Vad kan man göra för att skydda lederna?', 'Hur lång tid tror du att det tar att bli bra efter en skada på korsbandet?'])
v4(56, 'leder-och-ledband', 'Leder och ledband', '{関節|かんせつ}と{靭帯|じんたい}',
   'Lär dig hur lederna i kroppen fungerar och berätta om en skada i knät och vad läkaren säger.',
   '{体|からだ}の{関節|かんせつ}のしくみを{学|まな}び、ひざのけがと{医師|いし}の{説明|せつめい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'kroppen'])
