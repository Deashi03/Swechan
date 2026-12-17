import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.rabatt.2', defSv='En smal del av en trädgård eller park där det växer blommor.',
    defJa='{庭|にわ}や{公園|こうえん}で、{花|はな}が{植|う}えてある{細長|ほそなが}い{場所|ばしょ}。',
    examples=[{'sv': 'Det växer röda blommor i rabatten.', 'ja': '{花壇|かだん}に{赤|あか}い{花|はな}が{咲|さ}いています。'}])
fix('s.tre-för-två.1', examples=[{'sv': 'Det är tre för två på ost.', 'ja': 'チーズが{三|みっ}つで{二|ふた}つ{分|ぶん}の{値段|ねだん}です。'}])
fix('s.scanna.2', examples=[{'sv': 'Kan du scanna papperet och skicka det till mig?', 'ja': 'その{書類|しょるい}をスキャンして{送|おく}ってくれますか。'}])
reading = ('Elin handlar billigt', [
 'Elin är student och har inte mycket pengar. Därför läser hon alltid reklambladet från butiken. Där står veckans erbjudanden.',
 'Den här veckan har butiken en kampanj på frukt. Äpplen och bananer är på extrapris. Det är också tre för två på ost.',
 'I butiken hittar Elin bröd från i går. Det är nedsatt till halva priset. Hon tar två.',
 'I den här butiken får studenter rabatt på måndagar. Därför handlar Elin alltid på måndag. Hon går till en kassa där man scannar varorna själv.',
 'Men en ost scannar hon två gånger. – Oj, nu betalar jag för fyra ostar! säger hon. En kvinna som arbetar i butiken kommer och hjälper henne. Hemma räknar Elin. Hon har sparat nästan hundra kronor.'],
 [ch('q1', 'detail', 'Var läser Elin om veckans erbjudanden?', ['I reklambladet', 'I tidningen', 'På internet', 'På en skylt i butiken'],
     'Därför läser hon alltid reklambladet från butiken.', 'エリンはいつも{店|みせ}のチラシを{読|よ}みます。'),
  ch('q2', 'usage', 'Det är tre för två på ost. Hur många ostar betalar man för om man tar tre?', ['Två', 'En', 'Tre', 'Fyra'],
     'Det är också tre för två på ost.', '「tre för två」は、{三|みっ}つ{取|と}っても{二|ふた}つ{分|ぶん}だけ{払|はら}うという{意味|いみ}です。'),
  tf('q3', 'detail', 'Brödet från i går kostar hälften av det vanliga priset.', True,
     'Det är nedsatt till halva priset.', '{昨日|きのう}のパンは{半額|はんがく}に{値下|ねさ}げされています。'),
  ch('q4', 'detail', 'När får studenter rabatt i butiken?', ['På måndagar', 'På söndagar', 'Varje dag', 'Aldrig'],
     'I den här butiken får studenter rabatt på måndagar.', 'この{店|みせ}では、{月曜日|げつようび}に{学生|がくせい}{割引|わりびき}があります。'),
  tf('q5', 'inference', 'Först ser det ut som att Elin ska betala för en ost för mycket.', True,
     'Men en ost scannar hon två gånger.', 'チーズを1つ2{回|かい}スキャンしたので、{四|よっ}つ{分|ぶん}{払|はら}うことになりそうでした。')])
conv = ('Ni pratar om att handla billigt: reklamblad, erbjudanden och rabatter i Sverige och i Japan.',
 ['Läser du reklamblad eller tittar du efter erbjudanden?', 'Vilka varor köper du helst på extrapris?',
  'Scannar du varorna själv när du handlar?', 'Finns det rabatter för studenter i Japan?'])
vd(63, 'erbjudanden-i-butiken', 'Erbjudanden i butiken', '{店|みせ}のお{買|か}い{得|どく}{品|ひん}',
   'Lär dig förstå erbjudanden och rabatter i en butik och berätta hur du handlar billigt.',
   '{店|みせ}のお{買|か}い{得|どく}{品|ひん}や{割引|わりびき}を{理解|りかい}し、{安|やす}く{買|か}い{物|もの}をする{方法|ほうほう}を{話|はな}せるようになります。',
   'A2', reading, conv, tags=['handla', 'pengar'])
