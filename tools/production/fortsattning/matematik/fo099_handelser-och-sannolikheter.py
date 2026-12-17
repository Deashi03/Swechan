import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.slumpgenerator.1',
 defSv='Ett datorprogram eller en app som väljer tal eller namn helt slumpmässigt.',
 defJa='{数|かず}や{名前|なまえ}を、まったくランダムに{選|えら}ぶコンピューターのプログラムやアプリ。',
 explanation={
 'sv': 'En slumpgenerator är ett datorprogram som tar fram tal som man inte kan förutsäga. Man använder den i spel och när man vill välja något rättvist, till exempel en vinnare. Datorer använder också sådana tal för att skydda lösenord och data.',
 'ja': '「slumpgenerator」は、{予測|よそく}できない{数|かず}を{作|つく}り{出|だ}すコンピューターのプログラムです。ゲームや、{当選者|とうせんしゃ}を{選|えら}ぶときのように{公平|こうへい}に{何|なに}かを{選|えら}びたいときに{使|つか}います。コンピューターは、パスワードやデータを{守|まも}るためにも、そうした{数|かず}を{使|つか}います。'})
fix('s.lika-sannolik.1', examples=[
 {'sv': 'Båda sidorna på ett mynt är lika sannolika när man kastar myntet.', 'ja': 'コインを{投|な}げるとき、{表|おもて}と{裏|うら}が{出|で}る{確率|かくりつ}は{同|おな}じです。'},
 {'sv': 'Det är lika sannolikt att få en etta som att få en sexa.', 'ja': '1が{出|で}るのも6が{出|で}るのも、{同|おな}じくらいの{確率|かくりつ}です。'}])
fix('s.femtio-femtio.1', explanation={
 'sv': 'Femtio-femtio betyder att båda möjligheterna är lika troliga, som när man kastar ett mynt. Man kan också dela något femtio-femtio, alltså hälften var. Uttrycket är vardagligt.',
 'ja': '「femtio-femtio」は、コインを{投|な}げるときのように、どちらの{可能性|かのうせい}も{同|おな}じくらいだという{意味|いみ}です。「dela något femtio-femtio（{半分|はんぶん}ずつ{分|わ}ける）」のようにも{使|つか}います。くだけた{言|い}い{方|かた}です。'})
fix('s.de-stora-talens-lag.1', explanation={
 'sv': 'De stora talens lag säger att resultaten jämnar ut sig när man gör många försök. Om man kastar ett mynt tio gånger kan man få krona sju gånger. Men efter tiotusen kast ligger andelen krona mycket nära 50 procent. Lagen säger inget om nästa enskilda kast.',
 'ja': '{大数|たいすう}の{法則|ほうそく}は、{試行|しこう}を{何度|なんど}もくり{返|かえ}すと{結果|けっか}がならされることを{表|あらわ}します。コインを10{回|かい}{投|な}げると、{表|おもて}が7{回|かい}{出|で}ることもあります。しかし1{万回|まんかい}{投|な}げれば、{表|おもて}の{割合|わりあい}は50パーセントにとても{近|ちか}くなります。この{法則|ほうそく}は、{次|つぎ}の1{回|かい}の{結果|けっか}については{何|なに}も{言|い}いません。'})
reading = ('Hur stor är chansen?', [
 'Sannolikhetslära handlar om hur stor chansen är att något händer. När man kastar en vanlig tärning finns det sex utfall, och alla är lika sannolika. En händelse är ett eller flera av utfallen, till exempel ”jämnt tal”, som består av 2, 4 och 6. Sannolikheten för den händelsen är alltså 3/6, en halv.',
 'Komplementhändelsen till ”sexa” är ”inte sexa”. Tillsammans har en händelse och dess komplementhändelse sannolikheten 1. Om sannolikheten för en sexa är 1/6, är sannolikheten att inte få en sexa 5/6.',
 'I vardagen säger vi att något är troligt eller osannolikt. Att få tio sexor i rad är mycket osannolikt, men det kan hända. När två saker har samma chans säger man att det är femtio-femtio, som vid krona eller klave.',
 'Om man kastar ett mynt tio gånger kan man få krona sju gånger. Men enligt de stora talens lag kommer andelen krona närmare och närmare 50 procent ju fler gånger man kastar. En slumpgenerator på en dator kan göra tusentals sådana försök på en sekund.',
 'Ibland vet man redan något. Om man vet att tärningen visar ett jämnt tal, är den betingade sannolikheten för en sexa en tredjedel, inte en sjättedel. Försök med flera steg kan man rita i ett träddiagram, där varje gren visar ett utfall och dess sannolikhet.'],
 [ch('q1', 'detail', 'Vilka utfall består händelsen ”jämnt tal” av?', ['2, 4 och 6', '1, 3 och 5', '5 och 6', 'Bara 6'],
     'En händelse är ett eller flera av utfallen, till exempel ”jämnt tal”, som består av 2, 4 och 6.', '「{偶数|ぐうすう}が{出|で}る」という{事象|じしょう}は、2、4、6からなります。'),
  ch('q2', 'detail', 'Hur stor är sannolikheten att inte få en sexa?', ['5/6', '1/6', '1/2', '1'],
     'Om sannolikheten för en sexa är 1/6, är sannolikheten att inte få en sexa 5/6.', '{余事象|よじしょう}の{確率|かくりつ}は 1 − 1/6 ＝ 5/6 です。'),
  tf('q3', 'inference', 'Tio sexor i rad kan aldrig hända.', False,
     'Att få tio sexor i rad är mycket osannolikt, men det kan hända.', 'とても{起|お}こりにくいですが、{起|お}こる{可能性|かのうせい}はあります。'),
  tf('q4', 'usage', 'De stora talens lag säger att andelen krona kommer nära 50 procent efter många kast.', True,
     'Men enligt de stora talens lag kommer andelen krona närmare och närmare 50 procent ju fler gånger man kastar.', '{投|な}げる{回数|かいすう}が{多|おお}いほど、{表|おもて}の{割合|わりあい}は50パーセントに{近|ちか}づきます。'),
  ch('q5', 'detail', 'Hur stor är sannolikheten för en sexa om man vet att tärningen visar ett jämnt tal?', ['En tredjedel', 'En sjättedel', 'En halv', 'Noll'],
     'Om man vet att tärningen visar ett jämnt tal, är den betingade sannolikheten för en sexa en tredjedel, inte en sjättedel.', '{偶数|ぐうすう}だとわかっていれば、6が{出|で}る{条件付|じょうけんつ}き{確率|かくりつ}は3{分|ぶん}の1です。')])
conv = ('Ni pratar om chans och sannolikhet i vardagen.',
 ['Vad är troligt och vad är osannolikt att du gör i helgen?', 'Har du någon gång varit med om något mycket osannolikt?',
  'När har du sagt att chansen var femtio-femtio?', 'Varför tror du att många spelar på lotter, fast chansen att vinna är liten?'])
fo(99, 'handelser-och-sannolikheter', 'Händelser och sannolikheter', '{事象|じしょう}と{確率|かくりつ}',
   'Lär dig räkna ut sannolikheten för en händelse och för motsatsen till den, och förklara hur ny information och många försök påverkar det man kan säga om chansen.',
   'ある{事象|じしょう}とその{余事象|よじしょう}の{確率|かくりつ}を{計算|けいさん}し、{新|あたら}しい{情報|じょうほう}や{多|おお}くの{試行|しこう}が{確率|かくりつ}についての{判断|はんだん}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'sannolikhet'])
