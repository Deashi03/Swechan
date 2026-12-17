import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan sömn, taxin
fix('s.i-takt-med.1', examples=[
    {'sv': 'Priset ökar i takt med vikten.', 'ja': '{値段|ねだん}は{重|おも}さにつれて{上|あ}がります。'},
    {'sv': 'I takt med att barnen blir äldre behöver de sova mindre.', 'ja': '{子|こ}どもは{大|おお}きくなるにつれて、{必要|ひつよう}な{睡眠時間|すいみんじかん}が{短|みじか}くなります。'}])
fix('s.startavgift.1', examples=[
    {'sv': 'Om man hyr en cykel i staden, finns det en startavgift på 10 kronor.', 'ja': '{町|まち}で{自転車|じてんしゃ}を{借|か}りると、10クローナの{基本料金|きほんりょうきん}がかかります。'}])
reading = ('Från proportionalitet till funktion', [
 'Äpplen kostar 30 kronor per kilo. Två kilo kostar 60 kronor och tre kilo 90 kronor. Priset ökar alltså i takt med vikten. När två storheter hänger ihop på det sättet, kallar man det proportionalitet. Man kan skriva y = 30x, där x är antalet kilo och y är priset. Talet 30 är proportionalitetskonstanten. Grafen blir en rak linje genom origo.',
 'Priset beror på vikten. I matematik säger man att priset är en funktion av vikten. En funktion är en regel som ger exakt ett svar för varje tal som man sätter in. Man kan tänka sig en funktionsmaskin: man stoppar in ett tal, maskinen följer regeln och ett nytt tal kommer ut. Det tal som kommer ut kallas funktionsvärdet.',
 'Om man hyr en cykel i staden, betalar man en startavgift på 10 kronor och sedan 2 kronor per minut. Då blir priset y = 2x + 10, där x är antalet minuter. Om man cyklar i 15 minuter, blir funktionsvärdet 2 · 15 + 10 = 40 kronor. Dubbelt så lång tid ger inte dubbelt så högt pris, eftersom startavgiften är densamma.',
 'Definitionsmängden är alla tal som man får sätta in. Antalet minuter kan inte vara negativt, så x måste vara 0 eller mer. Värdemängden är alla svar som funktionen kan ge. Här kan priset aldrig bli lägre än 10 kronor.'],
 [ch('q1', 'detail', 'Vad är proportionalitetskonstanten i y = 30x?', ['30', 'x', 'y', '0'],
     'Talet 30 är proportionalitetskonstanten.', 'y = 30xの{比例定数|ひれいていすう}は30です。'),
  ch('q2', 'inference', 'Vad kostar cykeln om man cyklar i 20 minuter?', ['50 kronor', '40 kronor', '30 kronor', '12 kronor'],
     'Då blir priset y = 2x + 10, där x är antalet minuter.', 'x = 20を{入|い}れると、2 × 20 + 10 = 50クローナです。'),
  tf('q3', 'inference', 'När man hyr cykeln, är det dubbelt så dyrt att cykla dubbelt så länge.', False,
     'Dubbelt så lång tid ger inte dubbelt så högt pris, eftersom startavgiften är densamma.', '{基本料金|きほんりょうきん}は{変|か}わらないので、{時間|じかん}が2{倍|ばい}でも{料金|りょうきん}は2{倍|ばい}になりません。{比例|ひれい}ではありません。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Det tal som kommer ut ur en funktionsmaskin kallas …”', ['funktionsvärdet', 'definitionsmängden', 'startavgiften', 'proportionaliteten'],
     'Det tal som kommer ut kallas funktionsvärdet.', '{出|で}てくる{数|かず}は「funktionsvärde（{関数|かんすう}の{値|あたい}）」です。'),
  ch('q5', 'detail', 'Vilket är det lägsta pris som man kan betala för cykeln?', ['10 kronor', '2 kronor', '0 kronor', '40 kronor'],
     'Här kan priset aldrig bli lägre än 10 kronor.', '{料金|りょうきん}は10クローナより{安|やす}くなりません。')])
conv = ('Ni pratar om priser och avgifter i vardagen.',
 ['Vilka priser i vardagen är proportionella, till exempel pris per kilo?', 'Vilka tjänster har en startavgift i Japan eller i Sverige?',
  'Vad beror priset på när du reser med tåg eller buss?', 'Hur skulle du förklara vad en funktion är för någon som inte har läst matematik?'])
gk(239, 'proportionalitet-och-funktioner', 'Proportionalitet och funktioner', '{比例|ひれい}と{関数|かんすう}',
   'Lär dig känna igen när två storheter är proportionella, beskriva ett samband som en funktion och ange vilka tal som funktionen gäller för.',
   '{二|ふた}つの{量|りょう}が{比例|ひれい}しているかどうかを{見分|みわ}け、{関係|かんけい}を{関数|かんすう}として{表|あらわ}し、その{関数|かんすう}がどの{数|かず}について{成|な}り{立|た}つかを{言|い}えるようになります。',
   'B2', reading, conv, tags=['matematik', 'funktioner'])
