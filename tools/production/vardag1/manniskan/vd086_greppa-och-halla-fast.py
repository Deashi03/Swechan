import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.grepp.1', examples=[{'sv': 'Ha ett stadigt grepp om repet.', 'ja': 'ロープをしっかり{握|にぎ}ってください。'}])
reading = ('Klättra för första gången', [
 'Mia och Leo ska klättra inomhus för första gången. Tränaren visar hur man ska greppa de små stenarna på väggen. – Ett bra grepp är viktigt, säger hon.',
 'Mia griper tag i en sten högt upp. Hon håller fast med båda händerna och letar med foten efter nästa sten.',
 'Plötsligt glippar Leos hand, och han faller ner på en mjuk matta. – Släpp taget om du blir för trött, säger tränaren. Det är inte farligt.',
 'Efteråt är Mias händer så trötta att hon knappt kan hålla en kopp. Hon ska öppna en flaska vatten, men det går inte. Leo får vrida om locket åt henne.',
 'När de går ut klämmer Leo fingret i dörren. Det gör ont, men det går snabbt över.',
 'Väskan med kläder och skor känns som en tung börda på ryggen. Mia letar länge i den, men till sist lyckas hon få tag i nyckeln till cykeln. Sedan cyklar de hem.'],
 [ch('q1', 'detail', 'Vad visar tränaren?', ['Hur man greppar stenarna', 'Hur man faller', 'Hur man öppnar en flaska', 'Hur man cyklar'],
     'Tränaren visar hur man ska greppa de små stenarna på väggen.', 'トレーナーは{壁|かべ}の{小|ちい}さな{石|いし}のつかみ{方|かた}を{見|み}せます。'),
  ch('q2', 'usage', 'Leos hand ”glippar”. Vad betyder det?', ['Handen glider, så att han tappar taget', 'Han släpper taget själv', 'Han får tag i en sten', 'Han klämmer handen'],
     'Plötsligt glippar Leos hand, och han faller ner på en mjuk matta.', '「glippa」は、{手|て}がすべってつかんでいたものを{離|はな}してしまうことです。'),
  tf('q3', 'detail', 'Tränaren säger att det är farligt att släppa taget.', False,
     'Det är inte farligt.', 'トレーナーは「{危|あぶ}なくない」と{言|い}っています。'),
  ch('q4', 'detail', 'Varför kan Mia inte öppna flaskan?', ['Händerna är trötta', 'Locket är varmt', 'Hon är arg', 'Flaskan är tom'],
     'Efteråt är Mias händer så trötta att hon knappt kan hålla en kopp.', '{手|て}が{疲|つか}れすぎて、カップもほとんど{持|も}てないからです。'),
  tf('q5', 'inference', 'Mia och Leo åker buss hem.', False,
     'Sedan cyklar de hem.', 'ふたりは{自転車|じてんしゃ}で{帰|かえ}ります。')])
conv = ('Ni pratar om saker man gör med händerna.',
 ['Har du klättrat någon gång? Hur var det?', 'Vad är svårt att öppna eller vrida om?', 'Har du klämt fingret någon gång?', 'Vad bär du med dig som känns som en börda?'])
vd(86, 'greppa-och-halla-fast', 'Greppa och hålla fast', 'つかんで{離|はな}さない',
   'Lär dig beskriva hur man tar tag i något, håller fast och släpper, till exempel när man klättrar.',
   'クライミングなどで、{何|なに}かをつかむ、しっかり{持|も}つ、{手|て}を{離|はな}すといった{動|うご}きを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kroppen', 'händer'])
