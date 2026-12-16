import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Hösten kommer', [
 'Naoko kom till Sverige i fjol. Först bodde hon i en tillfällig lägenhet hos en vän, men vid månadsskiftet i augusti flyttade hon till en egen lägenhet i Umeå.',
 'I år har hon påbörjat en ny utbildning. Hon studerar på dagarna och jobbar i en affär på kvällarna. Affären har öppet dygnet runt, så ibland jobbar hon sent.',
 'Nu är det slutet av september. Det har regnat i nästan två veckor. – Det här är ett långvarigt regn, säger hennes kollega Nils. Det är vanligt på hösten.',
 'Naoko märker att skymningen kommer tidigare varje dag. När hon går hem från skolan har det redan blivit mörkt på gatorna.',
 '– Har du hört om dagjämningen? frågar Nils. Den var för några dagar sedan. Då är dag och natt lika långa. Sedan blir nätterna längre än dagarna. I Japan är det en röd dag, berättar Naoko.',
 'Den natten kan hon inte sova. Hon får ligga vaken länge och tänka på vintern. Hur blir det med så lite ljus? Men hon har köpt starka lampor och ett varmt täcke. Hon är redo.',
 ], [
  ch('q1', 'detail', 'När kom Naoko till Sverige?', ['I fjol', 'I år', 'För tio år sedan', 'I går'],
     'Naoko kom till Sverige i fjol.', 'ナオコは{去年|きょねん}スウェーデンに{来|き}ました。'),
  tf('q2', 'usage', 'Naoko bodde i den första lägenheten länge.', False,
     'Först bodde hon i en tillfällig lägenhet hos en vän, men vid månadsskiftet i augusti flyttade hon till en egen lägenhet i Umeå.', '{最初|さいしょ}の{部屋|へや}は{一時的|いちじてき}な{住|す}まいで、8{月|がつ}の{変|か}わり{目|め}に{引|ひ}っ{越|こ}しました。'),
  ch('q3', 'detail', 'Varför jobbar Naoko ibland sent?', ['Affären har öppet dygnet runt.', 'Hon studerar på kvällen.', 'Hon tycker om natten.', 'Nils är sjuk.'],
     'Affären har öppet dygnet runt, så ibland jobbar hon sent.', 'お{店|みせ}は24{時間営業|じかんえいぎょう}なので、ときどき{遅|おそ}くまで{働|はたら}きます。'),
  ch('q4', 'inference', 'Varför ligger Naoko vaken på natten?', ['Hon tänker på den mörka vintern.', 'Det regnar för mycket.', 'Hon har jobbat för länge.', 'Grannen stör.'],
     'Den natten kan hon inte sova. Hon får ligga vaken länge och tänka på vintern.', 'ナオコは{冬|ふゆ}のことを{考|かんが}えて、なかなか{眠|ねむ}れません。'),
  tf('q5', 'detail', 'Efter dagjämningen i september blir nätterna längre än dagarna.', True,
     'Sedan blir nätterna längre än dagarna.', '{秋分|しゅうぶん}のあとは、{夜|よる}が{昼|ひる}より{長|なが}くなります。'),
 ])
conv = ('Ni pratar om tiden på året och om hur ljuset ändras.',
 ['Vad gjorde du i fjol vid den här tiden?', 'Vad har du påbörjat i år?', 'Hur känns det när skymningen kommer tidigt?', 'Ligger du vaken ibland? Vad gör du då?'])
v2(250, 'tid-pa-dygnet-och-aret', 'Tid på dygnet och året', '{一日|いちにち}と{一年|いちねん}の{時間|じかん}',
   'Lär dig prata om när saker händer och hur länge de håller på, och berätta om hur ljuset ändras under året.',
   'いつ{何|なに}が{起|お}きて、どのくらい{続|つづ}くかを{話|はな}し、{一年|いちねん}の{間|あいだ}に{光|ひかり}がどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['tid', 'årstider', 'vardag'])
