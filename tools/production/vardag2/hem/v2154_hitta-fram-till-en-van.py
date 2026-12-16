import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Middag hos Elsa', [
 'Elsa har flyttat till en liten stad sydväst om Uppsala, och hon har bjudit Kenji och Sara på middag. På telefonen förklarar hon vägen.',
 '– Ni kör söderut på den stora vägen hela vägen tills ni ser en skylt med stadens namn. Där svänger ni vänster, mot sydost. Efter en kilometer ser ni en stor röd kyrka. Du kan inte missa det. Jag bor i det gula huset mittemot.',
 'Det är mörkt, och det regnar. Kenji kör försiktigt, för det är mycket mötande trafik. Vid ett övergångsställe stannar han och släpper fram en man med en hund.',
 'Efter en halvtimme ser de kyrkan och det gula huset. – Vi har hittat fram, säger Sara glad.',
 'På dörren står det att Elsa bor en trappa upp. – Är det första eller andra våningen? frågar Kenji. I Japan skulle det heta andra våningen. I hissen står det våningsplan 1.',
 'De går uppför trappan och ringer på. Elsa öppnar med ett stort leende. – Välkomna! Hittade ni lätt? – Ja, säger Kenji. Kyrkan kunde vi inte missa.',
 ], [
  ch('q1', 'detail', 'Var ligger Elsas nya stad?', ['Sydväst om Uppsala', 'Sydost om Uppsala', 'Norr om Uppsala', 'I Uppsala'],
     'Elsa har flyttat till en liten stad sydväst om Uppsala, och hon har bjudit Kenji och Sara på middag.', 'エルサはウプサラの{南西|なんせい}にある{小|ちい}さな{町|まち}に{引|ひ}っ{越|こ}しました。'),
  ch('q2', 'usage', 'Varför säger Elsa ”du kan inte missa det” om kyrkan?', ['Den är stor och lätt att se.', 'Den är liten.', 'Den är stängd.', 'Den ligger långt bort.'],
     'Efter en kilometer ser ni en stor röd kyrka.', '{大|おお}きな{赤|あか}い{教会|きょうかい}なので、すぐに{見|み}つけられるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Kenji kör fort i regnet.', False,
     'Kenji kör försiktigt, för det är mycket mötande trafik.', '{対向車|たいこうしゃ}が{多|おお}いので、ケンジは{慎重|しんちょう}に{運転|うんてん}します。'),
  ch('q4', 'detail', 'Vem släpper Kenji fram?', ['En man med en hund', 'En buss', 'En cykel', 'Elsa'],
     'Vid ett övergångsställe stannar han och släpper fram en man med en hund.', 'ケンジは{横断歩道|おうだんほどう}で{止|と}まって、{犬|いぬ}を{連|つ}れた{男性|だんせい}を{先|さき}に{通|とお}します。'),
  tf('q5', 'inference', 'Elsa bor på det som i Japan kallas andra våningen.', True,
     'I Japan skulle det heta andra våningen.', '「en trappa upp」は、{日本|にほん}の{数|かぞ}え{方|かた}では2{階|かい}です。'),
 ])
conv = ('Ni pratar om att hitta fram till någon som man hälsar på.',
 ['Hur förklarar du vägen hem till dig?', 'Använder du karta i mobilen, eller frågar du om vägen?', 'Har du gått till fel våning någon gång?', 'Hur räknar man våningar i Japan och i Sverige?'])
v2(154, 'hitta-fram-till-en-van', 'Hitta fram till en vän', '{友|とも}だちの{家|いえ}にたどり{着|つ}く',
   'Lär dig förklara och förstå vägen hem till någon, köra försiktigt i trafiken och hitta rätt våning när du kommer fram.',
   '{誰|だれ}かの{家|いえ}までの{道|みち}を{説明|せつめい}したり{理解|りかい}したりし、{交通|こうつう}の{中|なか}で{慎重|しんちょう}に{運転|うんてん}して、{着|つ}いたら{正|ただ}しい{階|かい}を{見|み}つけられるようになります。',
   'B1', reading, conv, tags=['resor', 'vägbeskrivning', 'bil'])
