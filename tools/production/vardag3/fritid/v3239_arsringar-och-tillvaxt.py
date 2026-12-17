import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.uråldrig.1', explanation={
    'sv': 'Uråldrig betyder att något är extremt gammalt, ofta flera hundra eller tusen år. Man säger det om träd, berg, traditioner och byggnader: ett uråldrigt träd, en uråldrig sed. Ordet är starkare än mycket gammal och används mest när man skriver.',
    'ja': '「uråldrig」は、{何百年|なんびゃくねん}、{何千年|なんぜんねん}というほど{非常|ひじょう}に{古|ふる}いことを{表|あらわ}します。{木|き}、{山|やま}、{伝統|でんとう}、{建物|たてもの}などに{使|つか}います：「ett uråldrigt träd（とても{古|ふる}い{木|き}）」「en uråldrig sed（{太古|たいこ}からの{習慣|しゅうかん}）」。「mycket gammal」より{強|つよ}い{言葉|ことば}で、おもに{書|か}き{言葉|ことば}で{使|つか}われます。'})
reading = ('Vad årsringarna berättar', [
 'Anders ska fälla ett stort och gammalt träd som står för nära huset. Hans dotter Emma och hennes japanska vän Saki hjälper till. De sågar trädet i bitar, och på stubben syns många ringar.',
 '– Det är årsringar, säger Anders. Varje år får trädet en ny ring. Den ljusa delen är vårved, som växer på våren när trädet växer snabbt. Den mörka delen är sommarved. Om man räknar ringarna kan man åldersbestämma trädet.',
 'Saki och Emma räknar. Trädet är 86 år. Några ringar är breda och andra är smala. – Breda ringar betyder oftast att sommaren var varm och regnig, förklarar Anders. Då frodas träden. Smala ringar kan betyda att det var torrt eller kallt och att trädet växte långsamt.',
 '– Det är inte så gammalt, säger Saki. I Japan finns det uråldriga träd som kan vara flera tusen år gamla.',
 'Efteråt går de runt i trädgården. Anders klipper häcken med häcksaxen, och Saki tittar på en spirea med små vita blommor. Under äppelträdet berättar Anders att det är en gammal svensk äppelsort som hans mormor planterade.',
 'Året efter ser Emma att ett litet träd har vuxit upp en bit från stubben. Det har ett ljusgrönt skott i toppen. – Här börjar ett nytt träd, säger Anders. Om hundra år kanske någon räknar dess årsringar.'],
 [ch('q1', 'detail', 'Vad ser Emma och Saki på stubben?', ['Många ringar', 'Ett nytt skott', 'Ett hål där en fågel bor', 'Små vita blommor'],
     'De sågar trädet i bitar, och på stubben syns många ringar.', '{切|き}り{株|かぶ}に、たくさんの{年輪|ねんりん}が{見|み}えます。'),
  ch('q2', 'usage', 'Vad är vårved?', ['Den ljusa delen av en årsring', 'Den mörka delen av en årsring', 'Trä som man eldar med på våren', 'Ett nytt träd som växer på våren'],
     'Den ljusa delen är vårved, som växer på våren när trädet växer snabbt.', '{春材|しゅんざい}は、{木|き}が{速|はや}く{育|そだ}つ{春|はる}にできる、{年輪|ねんりん}の{明|あか}るい{部分|ぶぶん}です。'),
  ch('q3', 'inference', 'Vad kan en smal årsring säga om ett år?', ['Att det var torrt eller kallt', 'Att sommaren var varm och regnig', 'Att trädet var mycket ungt', 'Att trädet stod för nära huset'],
     'Smala ringar kan betyda att det var torrt eller kallt och att trädet växte långsamt.', '{狭|せま}い{年輪|ねんりん}は、その{年|とし}が{乾燥|かんそう}していたか{寒|さむ}かったことを{示|しめ}すことがあります。'),
  tf('q4', 'detail', 'Trädet var över hundra år gammalt.', False,
     'Trädet är 86 år.', 'その{木|き}は{樹齢|じゅれい}86{年|ねん}でした。'),
  tf('q5', 'detail', 'Anders mormor planterade äppelträdet.', True,
     'Under äppelträdet berättar Anders att det är en gammal svensk äppelsort som hans mormor planterade.', 'リンゴの{木|き}は、アンデシュの{祖母|そぼ}が{植|う}えた{古|ふる}いスウェーデンの{品種|ひんしゅ}です。')])
conv = ('Ni pratar om ålder, tillväxt och gamla träd.',
 ['Har du räknat årsringar på en stubbe någon gång?', 'Känner du till något mycket gammalt träd?',
  'Vad behöver ett träd för att frodas?', 'Vilka träd och buskar har du i din trädgård eller nära ditt hem?'])
v3(239, 'arsringar-och-tillvaxt', 'Årsringar och tillväxt', '{年輪|ねんりん}と{成長|せいちょう}',
   'Lär dig läsa ett träds historia i årsringarna: hur man räknar ut trädets ålder och vad breda och smala ringar säger om vädret, och prata om träd och buskar i trädgården.',
   '{年輪|ねんりん}から{木|き}の{歴史|れきし}を{読|よ}み{取|と}る{方法|ほうほう}を{学|まな}びます。{木|き}の{年齢|ねんれい}の{数|かぞ}え{方|かた}や、{広|ひろ}い{年輪|ねんりん}と{狭|せま}い{年輪|ねんりん}が{天気|てんき}について{何|なに}を{語|かた}るかがわかり、{庭|にわ}の{木|き}や{低木|ていぼく}についても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['natur', 'växter', 'träd'])
