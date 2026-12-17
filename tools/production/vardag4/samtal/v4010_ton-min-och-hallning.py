import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Det som sägs utan ord', [
 'Kenji har bott i Sverige i två år och pratar bra svenska. Men han tycker att det svåraste inte är orden. Det svåraste är att förstå allt som människor säger utan ord.',
 'På fredagsmötet läser chefen upp siffrorna för månaden med monoton röst. Kenji ser att flera kollegor nästan somnar. Sedan gör chefen en konstpaus och ler. – Och vi har fått det stora uppdraget! Alla klappar händerna.',
 'Efteråt frågar Kenji sin kollega Ida om en sak, men hon snäser: – Inte nu! Kenji tittar frågande på henne. En stund senare kommer hon fram och säger förlåt. Hon darrar på rösten när hon berättar att hennes mamma är sjuk.',
 'På eftermiddagen säger Jonas: – Vad roligt att vi ska jobba på lördag! Först förstår Kenji inte att det är sarkasm. Men Jonas har en bister min och sitter med en sluten hållning, med armarna i kors.',
 'På vägen hem ser Kenji en äldre man som hyttar med näven åt en cyklist på trottoaren. Cyklisten vänder ryggen till och cyklar vidare. – Vissa saker förstår man på alla språk, tänker Kenji.'],
 [ch('q1', 'detail', 'Hur läser chefen upp siffrorna?', ['Med monoton röst', 'Med glad röst', 'Med många konstpauser', 'Mycket högt'],
     'På fredagsmötet läser chefen upp siffrorna för månaden med monoton röst.', '{上司|じょうし}は{抑揚|よくよう}のない{声|こえ}で{今月|こんげつ}の{数字|すうじ}を{読|よ}み{上|あ}げます。'),
  ch('q2', 'usage', 'Varför gör chefen en konstpaus?', ['För att nyheten ska verka mer spännande', 'För att hen har glömt vad hen ska säga', 'För att hen är arg', 'För att kollegorna somnar'],
     'Sedan gör chefen en konstpaus och ler.', '{上司|じょうし}は、よいニュースをもっと{印象的|いんしょうてき}にするためにわざと{間|ま}を{置|お}きます。'),
  tf('q3', 'inference', 'Ida snäste åt Kenji för att hon var ledsen och stressad.', True,
     'Hon darrar på rösten när hon berättar att hennes mamma är sjuk.', 'イーダは{母親|ははおや}が{病気|びょうき}で{心配|しんぱい}していたので、ケンジにつっけんどんに{言|い}ってしまったのだとわかります。'),
  tf('q4', 'detail', 'Jonas tycker verkligen att det är roligt att jobba på lördag.', False,
     'Först förstår Kenji inte att det är sarkasm.', 'ヨナスの{言葉|ことば}は{嫌味|いやみ}で、{本当|ほんとう}は{土曜日|どようび}に{働|はたら}きたくないと{思|おも}っています。'),
  ch('q5', 'detail', 'Vad gör cyklisten när mannen hyttar med näven?', ['Han vänder ryggen till och cyklar vidare.', 'Han säger förlåt.', 'Han ringer polisen.', 'Han stannar och skriker åt mannen.'],
     'Cyklisten vänder ryggen till och cyklar vidare.', '{自転車|じてんしゃ}の{人|ひと}は{背|せ}を{向|む}けて、そのまま{走|はし}っていきます。')])
conv = ('Du pratar med en vän om hur man förstår människor utan ord.',
 ['Hur märker du att någon är irriterad, även om hen inte säger det?', 'Använder du sarkasm? När kan det bli fel?',
  'Vilka gester betyder olika saker i Sverige och i Japan?', 'Vad gör du när någon snäser åt dig?'])
v4(10, 'ton-min-och-hallning', 'Ton, min och hållning', '{口調|くちょう}、{表情|ひょうじょう}と{姿勢|しせい}',
   'Lär dig beskriva och förstå hur människor visar känslor med rösten, ansiktet och kroppen, även när orden säger något annat.',
   '{言葉|ことば}が{別|べつ}のことを{言|い}っているときでも、{人|ひと}が{声|こえ}や{顔|かお}、{体|からだ}でどう{気持|きも}ちを{表|あらわ}しているかを{説明|せつめい}し、{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samtal', 'kroppsspråk', 'tonfall'])
