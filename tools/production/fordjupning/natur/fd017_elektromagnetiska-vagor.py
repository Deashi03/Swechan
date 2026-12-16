import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.synligt-ljus.1', explanation={
 'sv': 'Synligt ljus är de elektromagnetiska vågor som våra ögon kan se, från rött till lila. Det är en mycket liten del av alla elektromagnetiska vågor. Strålning med längre vågor, som värmestrålning, och med kortare vågor, som UV-strålning, kan vi inte se. Vissa djur, till exempel bin, kan se UV-strålning.',
 'ja': '「synligt ljus（{可視光|かしこう}）」は、{私|わたし}たちの{目|め}に{見|み}える{電磁波|でんじは}で、{赤|あか}から{紫|むらさき}までです。すべての{電磁波|でんじは}の{中|なか}では、ごく{一部|いちぶ}です。{熱|ねつ}の{放射|ほうしゃ}のように{波|なみ}が{長|なが}いものや、{紫外線|しがいせん}のように{短|みじか}いものは{見|み}えません。ミツバチなど、{紫外線|しがいせん}が{見|み}える{動物|どうぶつ}もいます。'})
fix('s.mikrovåg.1', explanation={
 'sv': 'Mikrovågor är elektromagnetiska vågor som är ungefär en millimeter till några decimeter långa. I en mikrovågsugn får mikrovågorna vattnet i maten att röra sig, och då blir maten varm. Mikrovågor används också för radar och för att skicka information mellan jorden och rymden.',
 'ja': '「mikrovåg（マイクロ{波|は}）」は、{長|なが}さが{約|やく}1ミリメートルから{数十|すうじゅう}センチメートルの{電磁波|でんじは}です。{電子|でんし}レンジの{中|なか}では、マイクロ{波|は}が{食|た}べ{物|もの}の{中|なか}の{水|みず}を{動|うご}かし、そのために{食|た}べ{物|もの}が{温|あたた}まります。レーダーや、{地上|ちじょう}と{宇宙|うちゅう}の{間|あいだ}の{通信|つうしん}にも{使|つか}われます。'})
reading = ('Ljus som vi inte ser', [
 'Ljus är en sorts elektromagnetisk våg, men det finns många fler. All sådan strålning går lika snabbt i vakuum, med ljusets hastighet. Vågorna skiljer sig bara i hur långa de är. Synligt ljus, från rött till lila, är bara en liten del av allt.',
 'Strålning med lite längre vågor än rött ljus kallas infraröd. Vi kan inte se den, men vi känner den som värme. Alla varma saker skickar ut infraröd strålning, även vår kropp. En värmekamera visar strålningen som färger: på skärmen blir varma händer gula och röda, och kalla fönster blir blå.',
 'Kroppen förlorar alltså hela tiden värme. Djur med mycket hår håller värmen bra, eftersom luften mellan varje hårstrå inte kan röra sig. En dunjacka fungerar på samma sätt, eftersom den är full av luft. Med en värmekamera ser man tydligt hur bra en dunjacka är: jackan är nästan lika kall som luften runt den, medan ansiktet lyser rött.',
 'Vågor som är längre än infraröd strålning kallas mikrovågor. I en mikrovågsugn får de vattnet i maten att röra sig snabbt, och då blir maten varm. Mikrovågor används också i radar.',
 'Radiovågor är ännu längre. En sändare på ett högt torn skickar ut radiovågor, och radion i köket är en mottagare som tar emot dem. En mobil är både sändare och mottagare. Även flygplan använder radiovågor för att tala med marken. Utan sändare och mottagare skulle det snabbt bli kaos i luften.'],
 [ch('q1', 'detail', 'Hur skiljer sig olika elektromagnetiska vågor från varandra?', ['I hur långa de är', 'I hur snabbt de går i vakuum', 'I hur varma de är', 'I hur tunga de är'],
     'Vågorna skiljer sig bara i hur långa de är.', '{電磁波|でんじは}どうしの{違|ちが}いは、{波|なみ}の{長|なが}さだけです。'),
  tf('q2', 'detail', 'Vår kropp skickar ut infraröd strålning.', True,
     'Alla varma saker skickar ut infraröd strålning, även vår kropp.', '{温|あたた}かいものはすべて{赤外線|せきがいせん}を{出|だ}しています。{私|わたし}たちの{体|からだ}もそうです。'),
  ch('q3', 'inference', 'Varför syns en dunjacka nästan lika kall som luften i en värmekamera?', ['Den släpper ut lite av kroppens värme', 'Den är gjord av metall', 'Den skickar ut mikrovågor', 'Den är våt'],
     'Med en värmekamera ser man tydligt hur bra en dunjacka är: jackan är nästan lika kall som luften runt den, medan ansiktet lyser rött.', 'ダウンジャケットは{体|からだ}の{熱|ねつ}をほとんど{外|そと}に{出|だ}さないので、サーモグラフィーカメラでは{周|まわ}りの{空気|くうき}と{同|おな}じくらい{冷|つめ}たく{見|み}えます。'),
  ch('q4', 'usage', 'Radion i köket tar emot radiovågor. Vad är den?', ['En mottagare', 'En sändare', 'En värmekamera', 'En mikrovåg'],
     'En sändare på ett högt torn skickar ut radiovågor, och radion i köket är en mottagare som tar emot dem.', '{電波|でんぱ}を{受|う}け{取|と}るラジオは「mottagare（{受信機|じゅしんき}）」です。'),
  tf('q5', 'inference', 'Flygplan klarar sig bra utan radiovågor.', False,
     'Utan sändare och mottagare skulle det snabbt bli kaos i luften.', '{送信機|そうしんき}と{受信機|じゅしんき}がなければ、{空|そら}はすぐに{大混乱|だいこんらん}になってしまいます。')])
conv = ('Ni pratar om elektromagnetiska vågor i vardagen.',
 ['Vilka saker hemma skickar eller tar emot radiovågor?', 'Vad skulle du vilja titta på med en värmekamera?',
  'Vad har du på dig för att hålla värmen på vintern?', 'Vad skulle hända om alla mobiler slutade fungera en dag?'])
fd(17, 'elektromagnetiska-vagor', 'Elektromagnetiska vågor', '{電磁波|でんじは}',
   'Lär dig förklara att ljus, värmestrålning, mikrovågor och radiovågor är samma sorts vågor med olika längd, och hur de används i vardagen.',
   '{光|ひかり}、{熱|ねつ}の{放射|ほうしゃ}、マイクロ{波|は}、{電波|でんぱ}が{長|なが}さの{違|ちが}う{同|おな}じ{種類|しゅるい}の{波|なみ}であること、そして{日常生活|にちじょうせいかつ}でどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'optik'])
