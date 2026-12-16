import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Hur man säger det', [
 'Aiko läser svenska på kvällarna. Hennes lärare Per säger att tonfallet är lika viktigt som orden. Med samma ord kan man låta glad, arg eller trött. Också röstläget, alltså om rösten är hög eller låg, betyder mycket.',
 'I dag tränar de betoning. Per förklarar att man måste betona rätt del av ordet. Om betoningen är fel kan svenskar ha svårt att förstå. Han spelar också svensk satsmelodi för dem, och Aiko tycker att den låter som en sång.',
 'Sedan lyssnar de på olika röster. En kvinna viskar, och en man sänker rösten så att ingen ska höra. En annan man höjer rösten, för han är arg. En lågmäld person pratar lugnt, och ett barn skriker med gäll röst.',
 'Per säger samma mening på olika sätt: först med frågande tonfall, sedan som om han är ledsen. Till sist väntar han en stund innan han säger det viktigaste. Alla lyssnar.',
 'Sist hör de en man som säger ”Vad bra!” när bussen är sen. – Han menar inte vad han säger, förklarar Per. Det hörs på tonfallet, inte på orden.',
 ], [
  ch('q1', 'detail', 'Vad är lika viktigt som orden, enligt Per?', ['Tonfallet', 'Handstilen', 'Kläderna', 'Håret'],
     'Hennes lärare Per säger att tonfallet är lika viktigt som orden.', 'ペールは、{言葉|ことば}と{同|おな}じくらい{口調|くちょう}が{大切|たいせつ}だと{言|い}います。'),
  ch('q2', 'inference', 'Varför måste man betona rätt del av ordet?', ['Annars kan svenskar ha svårt att förstå.', 'Annars blir läraren arg.', 'Det är bra för rösten.', 'Det går fortare.'],
     'Om betoningen är fel kan svenskar ha svårt att förstå.', 'アクセントを{間違|まちが}えると、スウェーデン{人|じん}には{理解|りかい}しにくくなります。'),
  ch('q3', 'usage', 'Vad gör mannen som sänker rösten?', ['Han pratar tystare.', 'Han pratar högre.', 'Han sjunger.', 'Han slutar prata.'],
     'En kvinna viskar, och en man sänker rösten så att ingen ska höra.', '{声|こえ}を{落|お}とすとは、{小|ちい}さい{声|こえ}で{話|はな}すことです。'),
  tf('q4', 'detail', 'Barnet pratar med låg och lugn röst.', False,
     'En lågmäld person pratar lugnt, och ett barn skriker med gäll röst.', '{子|こ}どもは{甲高|かんだか}い{声|こえ}で{叫|さけ}んでいます。'),
  ch('q5', 'inference', 'Vad menar mannen när han säger ”Vad bra!” om bussen?', ['Att det är dåligt', 'Att han är glad', 'Att bussen är snabb', 'Att han tycker om att åka buss'],
     '– Han menar inte vad han säger, förklarar Per.', '{男|おとこ}の{人|ひと}は{本当|ほんとう}はバスが{遅|おく}れて{困|こま}っていて、{口調|くちょう}でそれがわかります。'),
 ])
conv = ('Ni pratar om hur man låter när man pratar svenska och japanska.',
 ['Vad är svårast för dig med svensk betoning och satsmelodi?', 'När brukar du höja eller sänka rösten?',
  'Är det vanligt att vara lågmäld på tåget och bussen i Japan?', 'Har du någon gång missförstått någon på grund av tonfallet?'])
v2(33, 'tonfall-och-betoning-i-talet', 'Tonfall och betoning', '{口調|くちょう}とアクセント',
   'Lär dig prata om hur rösten låter och förstå hur tonfall och betoning ändrar vad en mening betyder.',
   '{声|こえ}の{調子|ちょうし}について{話|はな}し、{口調|くちょう}やアクセントで{文|ぶん}の{意味|いみ}がどう{変|か}わるかがわかるようになります。',
   'B2', reading, conv, tags=['kommunikation', 'röst'])
