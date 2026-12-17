import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sjunka-genom-jorden.1', synonyms=[{'senseId': 's.generad.1', 'relation': 'near'}], usageNote={'sv': 'Sjunka genom jorden är ett vardagligt uttryck för att man skäms väldigt mycket. Skam är känslan, skamsen beskriver hur någon ser ut, och skämmas ögonen ur sig betyder nästan samma sak.',
 'ja': '「sjunka genom jorden」は、とても{恥|は}ずかしいことを{表|あらわ}すくだけた{言|い}い{方|かた}です。「skam」は{気持|きも}ち、「skamsen」は{様子|ようす}を{表|あらわ}し、「skämmas ögonen ur sig」はほとんど{同|おな}じ{意味|いみ}です。'})

reading = ('Ett misslyckat prov', [
 'Kenji har skrivit sitt första stora prov på universitetet. Han har pluggat mycket, men det går inte bra. Det är ett stort nederlag för honom. När han ser resultatet vill han sjunka genom jorden.',
 'Han ringer Aiko och är mycket ledsen. – Det är mitt första misslyckande, säger han. Jag har aldrig klarat mig så dåligt förut.',
 'Aiko säger att ett felsteg inte betyder att han är dålig. – Man måste våga misslyckas. Varje försök gör dig bättre. Och du får göra om provet i juni.',
 'Hon berättar om sin egen erfarenhet. När hon kom till Sverige gjorde hon många fel. – Det var lärorikt, säger hon. Jag fick betala läropengar. Hon säger att man ibland måste lära sig den hårda vägen.',
 'Kenji tänker efter. Han vill dra lärdom av provet. Hans viktigaste lärdom är att han behöver öva mer på att skriva, inte bara läsa. Han förstår att nya färdigheter tar tid.'],
 [ch('q1', 'detail', 'Hur går det för Kenji på provet?', ['Det går inte bra', 'Han klarar det', 'Han kommer för sent', 'Han är sjuk'],
     'Han har pluggat mycket, men det går inte bra.', 'たくさん{勉強|べんきょう}しましたが、うまくいきませんでした。'),
  tf('q2', 'inference', 'Kenji har misslyckats många gånger förut.', False,
     '– Det är mitt första misslyckande, säger han.', 'ケンジにとって、これが{初|はじ}めての{失敗|しっぱい}です。'),
  ch('q3', 'detail', 'När kan Kenji göra om provet?', ['I juni', 'I morgon', 'Nästa år', 'Aldrig'],
     'Och du får göra om provet i juni.', '6{月|がつ}に{試験|しけん}をやり{直|なお}せます。'),
  ch('q4', 'usage', 'Vad menar Aiko med att hon fick betala läropengar?', ['Hon förlorade något när hon lärde sig genom att göra fel', 'Hon betalade för en kurs i svenska', 'Hon fick pengar av skolan', 'Hon lånade pengar av en vän'],
     'Jag fick betala läropengar.', '「betala läropengar」は、{失敗|しっぱい}して{何|なに}かを{失|うしな}い、そこから{学|まな}ぶという{意味|いみ}です。'),
  ch('q5', 'detail', 'Vad är Kenjis viktigaste lärdom?', ['Att han behöver öva mer på att skriva', 'Att han ska sluta plugga', 'Att provet var orättvist', 'Att han ska byta utbildning'],
     'Hans viktigaste lärdom är att han behöver öva mer på att skriva, inte bara läsa.', '{読|よ}むだけでなく、{書|か}く{練習|れんしゅう}をもっとする{必要|ひつよう}があるということです。'),
 ])
conv = ('Ni pratar om misslyckanden och om vad man kan lära sig av dem.',
 ['Berätta om ett misslyckande som blev lärorikt.', 'Är det lätt för dig att våga misslyckas?',
  'Har du någon gång fått betala läropengar?', 'När ville du sjunka genom jorden?'])
v2(222, 'misslyckanden-och-larande', 'Misslyckanden och lärande', '{失敗|しっぱい}と{学|まな}び',
   'Lär dig prata om när något går dåligt, hur det känns och vad man kan lära sig av det.',
   'うまくいかなかったときのことや、そのときの{気持|きも}ち、そこから{何|なに}を{学|まな}べるかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['lärande', 'känslor', 'studier'])
