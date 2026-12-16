import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Att kunna ha fel', [
 'Alla människor är felbara. Även kloka forskare och läkare med lång erfarenhet kan ta fel. Inom kunskapsteorin menar många att ingen människa, ingen bok och ingen metod är ofelbar. Därför är det viktigt att vara öppen för nya belägg.',
 'Det kräver ödmjukhet. Den som vet att hon kan ha fel lyssnar på andra och vill lära sig mer. Vissa svar ligger kanske för alltid utom räckhåll för oss, men vi kan ändå komma närmare sanningen.',
 'Frågan om rätt och fel är lika gammal som filosofin. Moral handlar om hur vi ska behandla varandra, till exempel att man inte ska ljuga eller ta det som är andras. En moralisk fråga är en fråga där man måste välja mellan rätt och fel.',
 'Många gamla sagor handlar om kampen mellan gott och ont. Där är det ofta lätt att se vem som är god och vem som är elak. I verkligheten är det sällan så enkelt.',
 'Filosofer har länge diskuterat var ondska kommer ifrån. Föds vissa människor elaka, eller kan vanliga människor göra mycket elaka saker när de lyder order eller är rädda? På samma sätt kan man fråga om godhet är något man föds med eller något man lär sig.',
 ], [
 ch('q1', 'detail', 'Vem kan ta fel enligt texten?', ['Alla människor', 'Bara barn', 'Bara forskare', 'Ingen'],
    'Alla människor är felbara.',
    'すべての{人間|にんげん}は{間違|まちが}えることがあります。'),
 ch('q2', 'usage', 'Vad betyder det att ett svar ligger utom räckhåll?', ['Man kan inte nå det', 'Det är mycket nära', 'Det är förbjudet', 'Det är lätt att förstå'],
    'Vissa svar ligger kanske för alltid utom räckhåll för oss, men vi kan ändå komma närmare sanningen.',
    '「utom räckhåll」は、{手|て}が{届|とど}かず、{得|え}ることができないという{意味|いみ}です。'),
 tf('q3', 'detail', 'Moral handlar om hur vi ska behandla varandra.', True,
    'Moral handlar om hur vi ska behandla varandra, till exempel att man inte ska ljuga eller ta det som är andras.',
    '{道徳|どうとく}とは、{人|ひと}がお{互|たが}いをどう{扱|あつか}うべきかということです。'),
 ch('q4', 'inference', 'Varför behöver man ödmjukhet när man söker kunskap?', ['Man kan själv ha fel', 'Andra har alltid fel', 'Det är en lag', 'Forskare är ofelbara'],
    'Den som vet att hon kan ha fel lyssnar på andra och vill lära sig mer.',
    '{自分|じぶん}も{間違|まちが}えることがあると{知|し}っている{人|ひと}は、{他人|たにん}の{意見|いけん}を{聞|き}き、さらに{学|まな}ぼうとします。'),
 tf('q5', 'inference', 'I verkligheten är det alltid lätt att se vem som är god.', False,
    'I verkligheten är det sällan så enkelt.',
    '{昔話|むかしばなし}とは{違|ちが}って、{現実|げんじつ}では{誰|だれ}が{善|ぜん}で{誰|だれ}が{悪|あく}かを{見分|みわ}けるのは{簡単|かんたん}ではありません。'),
 ])
conv = ('Ni pratar om att ha fel och om rätt och fel.',
 ['När hade du senast fel om något viktigt? Vad hände?', 'Är ödmjukhet lika viktigt i ditt land som i Sverige?',
  'Lär man sig vad som är rätt och fel, eller föds man med det?', 'Vilken saga om gott och ont minns du från din barndom?'])
fo(206, 'ratt-och-fel', 'Rätt och fel', '{善悪|ぜんあく}',
   'Lär dig resonera om att alla kan ha fel, varför ödmjukhet är viktig för kunskap och hur filosofer har tänkt om gott och ont.',
   '{誰|だれ}でも{間違|まちが}えること、{知識|ちしき}にとってなぜ{謙虚|けんきょ}さが{大切|たいせつ}なのか、そして{哲学者|てつがくしゃ}が{善|ぜん}と{悪|あく}についてどう{考|かんが}えてきたかを{論|ろん}じられるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'etik'])
