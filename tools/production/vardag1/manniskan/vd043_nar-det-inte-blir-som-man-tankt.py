import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.snopen.1', defSv='Förvånad och lite besviken när något tråkigt händer som man inte trodde skulle hända.',
    examples=[
    {'sv': 'Han blev snopen när affären var stängd.', 'ja': '{店|みせ}が{閉|し}まっていて、{彼|かれ}はあてが{外|はず}れました。'},
    {'sv': 'Han såg snopen ut när ingen skrattade åt skämtet.', 'ja': '{誰|だれ}も{冗談|じょうだん}に{笑|わら}わなかったので、{彼|かれ}はがっかりした{顔|かお}をしました。'}],
    usageNote={'sv': 'Snopen är man en kort stund när något tråkigt händer som man inte trodde. Besviken och besvikelse används om större saker.',
               'ja': '「snopen」は、{思|おも}いがけず{残念|ざんねん}なことが{起|お}きたときの、{短|みじか}い{間|あいだ}の{気持|きも}ちです。「besviken」や「besvikelse」はもっと{大|おお}きなことに{使|つか}います。'},
    synonyms=[{'senseId': 's.missräkning.1', 'relation': 'related'}])
fix('s.förebrå.1', usageNote={'sv': 'Förebrå är något man gör: man säger eller tänker att någon har gjort fel. Ångerfull beskriver den som själv tycker att den har gjort fel.',
               'ja': '「förebrå」は{行為|こうい}です。{誰|だれ}かが{間違|まちが}ったことをしたと{言|い}ったり{思|おも}ったりします。「ångerfull」は、{自分|じぶん}が{間違|まちが}ったことをしたと{思|おも}っている{人|ひと}を{表|あらわ}します。'})
fix('s.ångerfull.1', defSv='Som tycker att det var fel att göra något, och visar det.',
    examples=[
    {'sv': 'Han såg ångerfull ut när han sa förlåt.', 'ja': '{彼|かれ}は{謝|あやま}るとき、{後悔|こうかい}している{様子|ようす}でした。'},
    {'sv': 'Hon skrev ett ångerfullt brev till sin mamma.', 'ja': '{彼女|かのじょ}は{母親|ははおや}に{後悔|こうかい}の{気持|きも}ちをこめた{手紙|てがみ}を{書|か}きました。'}],
    explanation={'sv': 'Den som är ångerfull tycker att det var fel att göra något och visar det, till exempel genom att säga förlåt eller se ledsen ut. Ordet beskriver ofta hur någon ser ut eller beter sig: en ångerfull blick, ett ångerfullt brev. Det används också om barn som har gjort något dumt.',
                 'ja': '「ångerfull」は、{自分|じぶん}がしたことを{後悔|こうかい}していて、{謝|あやま}ったり{悲|かな}しそうな{顔|かお}をしたりしてそれを{示|しめ}している{様子|ようす}です。「{後悔|こうかい}している{目|め}つき」「{反省|はんせい}の{手紙|てがみ}」のように、{人|ひと}の{見|み}た{目|め}やふるまいを{表|あらわ}すことが{多|おお}いです。ばかなことをした{子|こ}どもについてもよく{使|つか}います。'},
    usageNote={'sv': 'Den som är ångerfull tycker själv att den har gjort fel. Förebrå betyder att säga eller tänka att någon har gjort fel, och man kan förebrå sig själv när man är ångerfull.',
               'ja': '「ångerfull」な{人|ひと}は、{自分|じぶん}が{間違|まちが}ったことをしたと{思|おも}っています。「förebrå」は{誰|だれ}かが{間違|まちが}ったことをしたと{言|い}ったり{思|おも}ったりすることで、{後悔|こうかい}しているときには「förebrå sig själv（{自分|じぶん}を{責|せ}める）」こともあります。'})
fix('s.dyster.1', explanation={'sv': 'Dyster betyder ledsen och utan hopp, och kan beskriva både människor och saker. En dyster person ser allvarlig ut och skrattar inte. Man kan också säga att vädret, nyheterna eller framtiden ser dyster ut. Ordet är starkare än ledsen och ger en känsla av mörker.',
    'ja': '「dyster」は、{悲|かな}しく{希望|きぼう}がない{様子|ようす}を{表|あらわ}し、{人|ひと}にも{物事|ものごと}にも{使|つか}います。「dyster」な{人|ひと}は、{深刻|しんこく}な{顔|かお}をしていて{笑|わら}いません。{天気|てんき}・ニュース・{将来|しょうらい}が「{暗|くら}い」と{言|い}うこともできます。「ledsen」より{強|つよ}く、{暗|くら}さを{感|かん}じさせる{言葉|ことば}です。'})
fix('s.tillit.1', explanation={'sv': 'Tillit är en djup och personlig känsla av att man kan lita på någon. Man talar om tillit mellan människor, i en familj eller i ett samhälle. Forskare säger ofta att Sverige är ett land med hög tillit mellan människor.',
    'ja': '「tillit」は、{誰|だれ}かを{信|しん}じられるという、{深|ふか}く{個人的|こじんてき}な{気持|きも}ちです。{人|ひと}と{人|ひと}の{間|あいだ}、{家族|かぞく}、{社会|しゃかい}の{信頼|しんらい}について{話|はな}すときに{使|つか}います。スウェーデンは{人|ひと}どうしの{信頼|しんらい}が{高|たか}い{国|くに}だと、{研究者|けんきゅうしゃ}はよく{言|い}います。'},
    synonyms=[{'senseId': 's.förtroende.1', 'relation': 'near'}])
reading = ('Lägenheten', [
 'Erik och Aiko har letat efter en större lägenhet i ett år. Förra veckan hittade de en perfekt lägenhet nära parken. Deras förväntningar var höga.',
 'Men de svarade inte på mejlet i tid, och en annan familj fick lägenheten. Det var en stor besvikelse. Erik blev väldigt besviken och lite snopen.',
 '– Vi missade chansen, säger Erik. Det var ett felbeslut att vänta. Han börjar förebrå sig själv. Han är ångerfull och dyster hela helgen.',
 'Aiko är också ledsen, men hon säger: – Gjort är gjort. Det är tråkigt, men det är inte slutet på världen.',
 '– Jag lovade dig en större lägenhet i år, säger Erik. – Du har inte gjort något fel, säger Aiko. Jag har full tillit till dig. Vi ska inte tappa sugen. Vi letar vidare.'],
 [ch('q1', 'detail', 'Vad letar Erik och Aiko efter?', ['En större lägenhet', 'Ett nytt jobb', 'En bil', 'En hund'],
     'Erik och Aiko har letat efter en större lägenhet i ett år.', 'エリックとアイコは1{年前|ねんまえ}からもっと{広|ひろ}いアパートを{探|さが}しています。'),
  tf('q2', 'detail', 'De fick lägenheten nära parken.', False,
     'Men de svarade inte på mejlet i tid, och en annan familj fick lägenheten.', 'メールに{返事|へんじ}するのが{遅|おそ}れて、ほかの{家族|かぞく}がそのアパートを{借|か}りました。'),
  ch('q3', 'usage', 'Erik säger: ”Vi missade chansen.” Vad menar han?', ['De tog inte möjligheten när de hade den', 'De kom för sent till tåget', 'De tyckte inte om lägenheten', 'De glömde att betala hyran'],
     '– Vi missade chansen, säger Erik.', '「missa chansen」は、{機会|きかい}があるときにそれをつかまないことです。'),
  ch('q4', 'detail', 'Hur mår Erik under helgen?', ['Han är ångerfull och dyster', 'Han är glad', 'Han är arg på Aiko', 'Han är trött på jobbet'],
     'Han är ångerfull och dyster hela helgen.', 'エリックは{週末|しゅうまつ}の{間|あいだ}ずっと{後悔|こうかい}していて、{落|お}ち{込|こ}んでいます。'),
  tf('q5', 'inference', 'Aiko är arg på Erik.', False,
     '– Du har inte gjort något fel, säger Aiko.', 'アイコはエリックが{悪|わる}いとは{思|おも}っていません。{信頼|しんらい}していると{言|い}っています。')])
conv = ('Ni pratar om besvikelser och om att göra fel val.',
 ['När blev du senast besviken? Vad hände?', 'Har du missat en chans som du fortfarande tänker på?', 'Förebrår du dig själv ofta? Hur slutar man?', 'Vad gör du för att inte tappa sugen?'])
vd(43, 'nar-det-inte-blir-som-man-tankt', 'När det inte blir som man tänkt', '{思|おも}いどおりにならないとき',
   'Lär dig prata om besvikelse och om att ångra ett beslut, och säga något som tröstar.',
   'がっかりしたことや{決定|けってい}を{後悔|こうかい}していることについて{話|はな}し、なぐさめの{言葉|ことば}をかけられるようになります。',
   'B1', reading, conv, tags=['känslor', 'besvikelse'])
