import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.sociolekt.1', explanation={
 'sv': 'En dialekt hänger ihop med en plats, medan en sociolekt hänger ihop med en grupp människor, till exempel unga, äldre eller människor med samma yrke. Det sätt som unga talar på är ett exempel på en sociolekt.',
 'ja': '{方言|ほうげん}は{場所|ばしょ}と{結|むす}びついていますが、{社会方言|しゃかいほうげん}は、{若者|わかもの}、{高齢者|こうれいしゃ}、{同|おな}じ{職業|しょくぎょう}の{人|ひと}たちなど、{人|ひと}のグループと{結|むす}びついています。{若者|わかもの}の{話|はな}し{方|かた}は{社会方言|しゃかいほうげん}の{一例|いちれい}です。'})
fix('s.brytning.2', defSv='Ett uttal som visar att man först lärde sig ett annat språk än det språk man talar.',
 defJa='{話|はな}している{言語|げんご}とは{別|べつ}の{言語|げんご}を{先|さき}に{身|み}につけたことがわかる{発音|はつおん}。',
 explanation={
 'sv': 'Brytning är det man hör när någon talar ett språk som inte är det första språket som hen lärde sig: vissa ljud kommer från det första språket. Man säger att någon talar svenska med brytning, med lätt brytning eller med japansk brytning. En dialekt är ett sätt att tala ett språk som hör till en region; brytning har att göra med att man först har lärt sig ett annat språk.',
 'ja': '「brytning」は、{最初|さいしょ}に{身|み}につけたのではない{言語|げんご}を{話|はな}すときに{聞|き}こえる、{最初|さいしょ}の{言語|げんご}から{来|く}る{音|おと}のことです。「tala svenska med brytning（なまりのあるスウェーデン{語|ご}を{話|はな}す）」「med lätt brytning（{少|すこ}しなまりのある）」「med japansk brytning（{日本語|にほんご}なまりの）」のように{言|い}います。「dialekt（{方言|ほうげん}）」は、ある{地方|ちほう}の{話|はな}し{方|かた}ですが、「brytning」は{先|さき}に{別|べつ}の{言語|げんご}を{身|み}につけたことに{関係|かんけい}します。'})
fix('s.brytning.1', examples=[
 {'sv': 'Brytningen gör att en sked ser knäckt ut i ett glas vatten.', 'ja': '{屈折|くっせつ}のせいで、{水|みず}の{入|はい}ったコップの{中|なか}のスプーンが{折|お}れて{見|み}えます。'},
 {'sv': 'Regnbågen uppstår genom brytning av solljus i små droppar av vatten.', 'ja': '{虹|にじ}は、{小|ちい}さな{水|みず}の{粒|つぶ}の{中|なか}で{太陽|たいよう}の{光|ひかり}が{屈折|くっせつ}することでできます。'}])
fix('s.brytning.3', defSv='Det att man tar upp sten med järn eller andra metaller ur marken.',
 defJa='{鉄|てつ}などの{金属|きんぞく}を{含|ふく}む{石|いし}を{地面|じめん}から{掘|ほ}り{出|だ}すこと。',
 examples=[{'sv': 'Brytningen av järn i Kiruna har pågått i över hundra år.', 'ja': 'キルナでの{鉄鉱石|てっこうせき}の{採掘|さいくつ}は、100{年|ねん}{以上|いじょう}{続|つづ}いています。'}])
fix('s.brytning.4', examples=[{'sv': 'Efter brytningen med partiet gick hon med i ett annat.', 'ja': '{党|とう}と{決裂|けつれつ}したあと、{彼女|かのじょ}は{別|べつ}の{党|とう}に{入|はい}りました。'}])
fix('s.flerspråkig.1', explanation={
 'sv': 'Den som är flerspråkig kan tala flera språk, ofta sedan barndomen. Ett land eller en stad kan också vara flerspråkig, om man använder flera språk där. I många länder i Afrika talar man ett språk hemma, ett annat i affären och ett tredje i skolan.',
 'ja': '「flerspråkig」は、{子|こ}どものころからいくつもの{言語|げんご}を{話|はな}せることを{表|あらわ}します。{複数|ふくすう}の{言語|げんご}が{使|つか}われている{国|くに}や{都市|とし}にも{使|つか}えます。アフリカの{多|おお}くの{国|くに}では、{家|いえ}で{一|ひと}つの{言語|げんご}を、{店|みせ}で{別|べつ}の{言語|げんご}を、{学校|がっこう}でさらに{別|べつ}の{言語|げんご}を{話|はな}すことがあります。'})
fix('s.berättelse.1', defSv='Det man berättar om något som har hänt eller som någon har hittat på.',
 explanation={
 'sv': 'En berättelse har en början, en mitt och ett slut. Den kan handla om något som verkligen har hänt eller om något som någon har hittat på, och man kan berätta den eller skriva den.',
 'ja': '{物語|ものがたり}には{始|はじ}まり、{中|なか}ほど、{終|お}わりがあります。{本当|ほんとう}にあったことの{話|はなし}も、{誰|だれ}かが{作|つく}った{話|はなし}もあり、{口|くち}で{語|かた}ることも{書|か}くこともできます。'})
fix('s.kronologisk.1', explanation={
 'sv': 'Kronologisk betyder att något kommer i den ordning som det hände i tiden. Man talar ofta om kronologisk ordning, till exempel i en bok om historia eller i en app där det nyaste inlägget kommer först.',
 'ja': '「kronologisk」は、{時間|じかん}の{中|なか}で{起|お}こった{順番|じゅんばん}どおりに{並|なら}んでいることです。{歴史|れきし}の{本|ほん}や、いちばん{新|あたら}しい{投稿|とうこう}が{最初|さいしょ}に{来|く}るアプリなどについて、「kronologisk ordning（{時系列順|じけいれつじゅん}）」とよく{言|い}います。'})
reading = ('Två språk vid bordet', [
 'Naoko är född i Japan, men hon har bott i Sverige i tjugo år. Hennes modersmål är japanska, och hon talar svenska med lätt brytning. Hennes man Per talar svenska och lite japanska. Deras barn Saki och Takeshi är tvåspråkiga.',
 'Hemma kodväxlar familjen hela tiden. Saki kan börja en mening på svenska och sluta den på japanska. Det är inte för att hon talar dåligt. Det är vanligt bland människor som kan flera språk.',
 'Med sina vänner talar Saki på ett annat sätt. Hennes ungdomsspråk har många ord från engelska och från andra språk som talas i hennes skola. Ungdomsspråk är ett exempel på en sociolekt, alltså ett sätt att tala som hör till en grupp i samhället.',
 'Skolan är flerspråkig. Eleverna talar tillsammans mer än tjugo olika språk hemma. Många av dem kan få lektioner i sitt eget modersmål.',
 'Naoko har skrivit en bok om familjen. Den är en berättelse om hennes mormor i Osaka, om Naoko själv och om barnen i Göteborg. Berättelsen är kronologisk: den börjar när mormor var ung och slutar i dag. Bokens titel är ”Två språk vid bordet”.'],
 [ch('q1', 'detail', 'Vilket är Naokos modersmål?', ['Japanska', 'Svenska', 'Engelska', 'Både svenska och japanska'],
     'Hennes modersmål är japanska, och hon talar svenska med lätt brytning.', 'ナオコの{母語|ぼご}は{日本語|にほんご}で、スウェーデン{語|ご}は{少|すこ}しなまりがあります。'),
  ch('q2', 'usage', 'Vad gör Saki när hon kodväxlar?', ['Byter mellan svenska och japanska', 'Talar bara svenska', 'Talar med brytning', 'Skriver en berättelse'],
     'Saki kan börja en mening på svenska och sluta den på japanska.', 'サキは、スウェーデン{語|ご}で{文|ぶん}を{始|はじ}めて、{日本語|にほんご}で{終|お}えることがあります。'),
  tf('q3', 'inference', 'Saki kodväxlar för att hon talar dåligt.', False,
     'Det är inte för att hon talar dåligt.', '{言語|げんご}を{切|き}り{替|か}えるのは、{話|はな}すのが{下手|へた}だからではありません。'),
  tf('q4', 'usage', 'Ungdomsspråk är ett exempel på en sociolekt.', True,
     'Ungdomsspråk är ett exempel på en sociolekt, alltså ett sätt att tala som hör till en grupp i samhället.', '{若者言葉|わかものことば}は、{社会|しゃかい}のあるグループの{話|はな}し{方|かた}、つまり{社会方言|しゃかいほうげん}の{一例|いちれい}です。'),
  ch('q5', 'detail', 'Hur är berättelsen i Naokos bok ordnad?', ['Kronologiskt, från förr till i dag', 'Från i dag till förr', 'Efter språk', 'Efter personernas namn'],
     'Berättelsen är kronologisk: den börjar när mormor var ung och slutar i dag.', '{物語|ものがたり}は{時系列|じけいれつ}で、{祖母|そぼ}が{若|わか}かったころから{今|いま}までを{描|えが}いています。')])
conv = ('Ni pratar om att leva med flera språk.',
 ['Känner du någon som är tvåspråkig? Hur använder hen sina språk?', 'Brukar du kodväxla mellan japanska och andra språk? När?',
  'Vad tycker du om att tala svenska med brytning?', 'Vilka ord i japanskt ungdomsspråk skulle du förklara för en svensk?'])
gk(236, 'flera-sprak-i-samma-familj', 'Flera språk i samma familj', '{一|ひと}つの{家族|かぞく}に{複数|ふくすう}の{言語|げんご}',
   'Lär dig prata om hur människor lever med flera språk, hur språket skiljer sig mellan grupper och hur en berättelse om en familj kan byggas upp.',
   '{人|ひと}が{複数|ふくすう}の{言語|げんご}とともにどう{暮|く}らしているのか、グループによって{言葉|ことば}がどう{違|ちが}うのか、そして{家族|かぞく}の{物語|ものがたり}がどう{組|く}み{立|た}てられるのかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['språk', 'flerspråkighet'])
