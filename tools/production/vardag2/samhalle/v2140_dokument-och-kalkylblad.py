import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ordbehandlingsprogram.1', defSv='Ett datorprogram som man skriver och ändrar texter i, till exempel brev och rapporter.')

reading = ('Ett cv och en budget', [
 'Naoko söker jobb i Sverige. Hon slår på familjens dator, och på låsskärmen syns en bild från semestern. Hon loggar in på sitt eget användarkonto och öppnar ett ordbehandlingsprogram. Där hittar hon en mall för cv med rubriker som Utbildning och Erfarenhet.',
 'Hon skriver ett kort stycke om sig själv och gör en lista med sina språk. Hon väljer ett enkelt typsnitt och skriver sitt namn i fetstil. Sedan infogar hon ett foto högst upp i dokumentet.',
 'Stavningskontrollen visar en röd linje under några ord. Naoko rättar felen och sparar dokumentet. Hon ber också en vän att läsa texten.',
 'På kvällen vill Naoko och hennes man göra en budget. De öppnar ett kalkylblad. I den första kolumnen skriver de vad pengarna går till, till exempel hyra, mat och resor. Varje månad får en egen rad, och varje cell får en siffra.',
 'Längst ner skriver Naoko en formel, så att kalkylbladet räknar ut summan själv. När hon ändrar en siffra blir summan ny direkt. Till sist ser de att maten kostar mer än de trodde.',
 ], [
  ch('q1', 'detail', 'Vad finns i mallen som Naoko hittar?', ['Rubriker som Utbildning och Erfarenhet', 'Hennes foto', 'En budget', 'En lista med jobb'],
     'Där hittar hon en mall för cv med rubriker som Utbildning och Erfarenhet.', '「{学歴|がくれき}」や「{職歴|しょくれき}」などの{見出|みだ}しがある{履歴書|りれきしょ}のテンプレートを{見|み}つけます。'),
  ch('q2', 'detail', 'Hur skriver Naoko sitt namn i cv:t?', ['I fetstil', 'Med röd färg', 'I ett kalkylblad', 'Med handskrift'],
     'Hon väljer ett enkelt typsnitt och skriver sitt namn i fetstil.', '{名前|なまえ}を{太字|ふとじ}で{書|か}きます。'),
  ch('q3', 'usage', 'Vad gör formeln i kalkylbladet?', ['Den räknar ut summan själv.', 'Den rättar stavfel.', 'Den infogar ett foto.', 'Den låser datorn.'],
     'Längst ner skriver Naoko en formel, så att kalkylbladet räknar ut summan själv.', '{数式|すうしき}を{入|い}れると、スプレッドシートが{自動的|じどうてき}に{合計|ごうけい}を{出|だ}します。'),
  tf('q4', 'detail', 'Stavningskontrollen hittade inga fel i Naokos cv.', False,
     'Stavningskontrollen visar en röd linje under några ord.', 'スペルチェックで、いくつかの{言葉|ことば}の{下|した}に{赤|あか}い{線|せん}が{出|で}ました。'),
  tf('q5', 'inference', 'Naoko och hennes man trodde att maten kostade mindre.', True,
     'Till sist ser de att maten kostar mer än de trodde.', '{食費|しょくひ}が{思|おも}っていたより{高|たか}いことがわかりました。'),
 ])
conv = ('Ni pratar om hur ni skriver texter och räknar med siffror på datorn.',
 ['Vilket typsnitt tycker du är lätt att läsa?', 'Använder du kalkylblad, till exempel för en budget?',
  'Litar du på stavningskontrollen, eller ber du någon läsa din text?', 'Vilken bild har du på låsskärmen?'])
v2(140, 'dokument-och-kalkylblad', 'Dokument och kalkylblad', '{文書|ぶんしょ}とスプレッドシート',
   'Lär dig berätta hur du skriver ett dokument och gör en enkel budget på datorn och förstå vanliga ord i sådana datorprogram.',
   'パソコンで{文書|ぶんしょ}を{作|つく}ったり、{簡単|かんたん}な{家計|かけい}の{表|ひょう}を{作|つく}ったりする{方法|ほうほう}を{話|はな}し、そうしたソフトのよく{使|つか}われる{言葉|ことば}がわかるようになります。',
   'B1', reading, conv, tags=['datorer', 'dokument', 'kalkylblad'])
