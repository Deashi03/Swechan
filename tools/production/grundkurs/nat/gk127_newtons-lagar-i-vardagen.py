import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.resulterande-kraft.1', explanation={
    'sv': 'Den resulterande kraften är summan av alla krafter, där man räknar med både storlek och riktning. Krafter åt samma håll läggs ihop, och krafter åt motsatt håll tar ut varandra. Det är den resulterande kraften som bestämmer hur föremålets fart och riktning ändras.',
    'ja': '「resulterande kraft（{合力|ごうりょく}）」は、{大|おお}きさと{向|む}きの{両方|りょうほう}を{考|かんが}えて、すべての{力|ちから}を{足|た}し{合|あ}わせたものです。{同|おな}じ{向|む}きの{力|ちから}は{足|た}され、{反対|はんたい}{向|む}きの{力|ちから}は{打|う}ち{消|け}し{合|あ}います。{物|もの}の{速|はや}さや{向|む}きがどのように{変|か}わるかを{決|き}めるのは、この{合力|ごうりょく}です。'})
fix('s.fjäder.2', examples=[{'sv': 'Sängen har många fjädrar inuti.', 'ja': 'そのベッドの{中|なか}には、たくさんのばねが{入|はい}っています。'}])
fix('s.dynamometer.1', explanation={
    'sv': 'En dynamometer kallas också kraftmätare. Den består av en fjäder i ett rör med en skala. Ju större kraft som drar i kroken, desto längre blir fjädern, och man kan läsa av kraften i newton. Dynamometrar är vanliga på lektioner i fysik.',
    'ja': '「dynamometer」は「kraftmätare」とも{呼|よ}ばれます。{目盛|めも}りのついた{筒|つつ}の{中|なか}にばねが{入|はい}っています。フックを{引|ひ}く{力|ちから}が{大|おお}きいほどばねが{長|なが}く{伸|の}び、{力|ちから}をニュートンで{読|よ}み{取|と}れます。{物理|ぶつり}の{授業|じゅぎょう}でよく{使|つか}われます。'})
fix('s.fallskärm.1', examples=[{'sv': 'Han hoppade ut från flygplanet med fallskärm.', 'ja': '{彼|かれ}はパラシュートをつけて{飛行機|ひこうき}から{飛|と}び{降|お}りました。'}])
fix('s.tyngdlöshet.1',
    defSv='När man inte känner sin tyngd och flyter fritt i luften, till exempel i ett laboratorium som kretsar runt jorden.',
    defJa='{自分|じぶん}の{重|おも}さを{感|かん}じず、{空中|くうちゅう}にふわふわ{浮|う}いている{状態|じょうたい}。{地球|ちきゅう}のまわりを{回|まわ}る{研究所|けんきゅうじょ}などで{起|お}こる。',
    examples=[{'sv': 'I laboratoriet som kretsar runt jorden lever man i tyngdlöshet i flera månader.', 'ja': '{地球|ちきゅう}のまわりを{回|まわ}る{研究所|けんきゅうじょ}では、{何|なん}か{月|げつ}も{無重力|むじゅうりょく}{状態|じょうたい}で{暮|く}らします。'},
              {'sv': 'I tyngdlöshet flyter små droppar av vatten runt i luften.', 'ja': '{無重力|むじゅうりょく}{状態|じょうたい}では、{小|ちい}さな{水|みず}の{粒|つぶ}が{空中|くうちゅう}をふわふわ{漂|ただよ}います。'}],
    explanation={'sv': 'Tyngdlöshet betyder att man inte känner någon tyngd. I ett laboratorium som kretsar runt jorden finns det fortfarande tyngdkraft, men laboratoriet och allt i det faller hela tiden runt jorden. Därför flyter människorna där fritt i luften. Man kan känna något liknande en kort stund när man hoppar från en hög sten ner i vattnet.',
                 'ja': '「tyngdlöshet」は{重|おも}さを{感|かん}じない{状態|じょうたい}です。{地球|ちきゅう}のまわりを{回|まわ}る{研究所|けんきゅうじょ}にも{重力|じゅうりょく}はありますが、{研究所|けんきゅうじょ}も{中|なか}のものも{地球|ちきゅう}のまわりを{落|お}ち{続|つづ}けているので、{中|なか}の{人|ひと}は{空中|くうちゅう}に{浮|う}いています。{高|たか}い{岩|いわ}から{水|みず}に{飛|と}び{込|こ}むときにも、{一瞬|いっしゅん}{似|に}たような{感覚|かんかく}を{味|あじ}わえます。'})
fix('s.proportionell.2', examples=[
    {'sv': 'Priset är proportionellt mot vikten.', 'ja': '{値段|ねだん}は{重|おも}さに{比例|ひれい}しています。'},
    {'sv': 'Om farten är konstant, är sträckan proportionell mot tiden.', 'ja': '{速|はや}さが{一定|いってい}なら、{進|すす}む{距離|きょり}は{時間|じかん}に{比例|ひれい}します。'}])
fix('s.proportionell.1', defSv='Om ett valsystem: där partierna får lika stor del av platserna i parlamentet som av rösterna.',
    defJa='{選挙制度|せんきょせいど}について：{各政党|かくせいとう}が{得票|とくひょう}の{割合|わりあい}と{同|おな}じ{割合|わりあい}で{議会|ぎかい}の{議席|ぎせき}を{得|え}る。')
fix('s.naturlag.1', explanation={
    'sv': 'En naturlag är inte en lag som människor har bestämt, utan en beskrivning av hur naturen fungerar. Den gäller alltid och överallt, till exempel att saker faller mot jorden. På 1600-talet började forskare tro att allt i naturen, även planeterna, följer naturlagar som man kan beskriva med matematik.',
    'ja': '「naturlag」は、{人間|にんげん}が{決|き}めた{法律|ほうりつ}ではなく、{自然|しぜん}がどのように{働|はたら}くかを{表|あらわ}したものです。{物|もの}が{地球|ちきゅう}に{向|む}かって{落|お}ちることのように、いつでもどこでも{成|な}り{立|た}ちます。1600{年代|ねんだい}に、{科学者|かがくしゃ}たちは、{惑星|わくせい}も{含|ふく}めて{自然|しぜん}のすべてが、{数学|すうがく}で{表|あらわ}せる{自然法則|しぜんほうそく}に{従|したが}っていると{考|かんが}えるようになりました。'})
fix('s.tröghet.1', explanation={
    'sv': 'Tröghet är en egenskap hos allt som har massa. Ju större massa, desto större tröghet: det är svårare att sätta en full kundvagn i rörelse än en tom, och det är också svårare att stanna den. Newtons första lag kallas därför också tröghetslagen.',
    'ja': '「tröghet」は、{質量|しつりょう}をもつすべての{物|もの}がもっている{性質|せいしつ}です。{質量|しつりょう}が{大|おお}きいほど{慣性|かんせい}も{大|おお}きく、{空|から}のショッピングカートより、いっぱいのカートのほうが{動|うご}かしにくく、また{止|と}めにくいです。そのため、ニュートンの{第一法則|だいいちほうそく}は「tröghetslagen（{慣性|かんせい}の{法則|ほうそく}）」とも{呼|よ}ばれます。'})
reading = ('Krafter som vi kan känna', [
 'Isaac Newton var en engelsk forskare som levde för mer än 300 år sedan. Han beskrev tre naturlagar för hur föremål rör sig, och vi kan se dem varje dag.',
 'Den första lagen handlar om tröghet. Ett föremål som ligger still ligger kvar, och ett föremål som rör sig fortsätter rakt fram med samma fart, om ingen kraft påverkar det. När bussen bromsar plötsligt, fortsätter kroppen framåt. På is är friktionen mot marken liten, så man halkar lätt.',
 'Den andra lagen handlar om den resulterande kraften, alltså summan av alla krafter på ett föremål. Accelerationen är proportionell mot den resulterande kraften: dubbelt så stor kraft ger dubbelt så stor acceleration. Men ju större massa, desto mindre acceleration. Man skriver lagen som F = m · a.',
 'Kraft mäter man i newton med en dynamometer. Den har en fjäder som blir längre när man drar i den. Många vågar fungerar på liknande sätt. De mäter hur hårt du trycker mot golvet, men visar resultatet i kilogram.',
 'En fallskärm visar hur krafter kan ta ut varandra. Tyngdkraften drar personen nedåt, och luften bromsar. Efter en stund är krafterna lika stora, och den resulterande kraften är noll. Då faller man med samma fart resten av vägen. I ett laboratorium som kretsar runt jorden finns det fortfarande tyngdkraft, men laboratoriet och allt i det faller tillsammans. Därför känner man ingen tyngd, och det kallas tyngdlöshet.'],
 [ch('q1', 'detail', 'Vad finns inuti en dynamometer?', ['En fjäder', 'En våg', 'En liten fallskärm', 'En magnet'],
     'Den har en fjäder som blir längre när man drar i den.', 'ばねばかりの{中|なか}にはばねがあり、{引|ひ}くと{長|なが}く{伸|の}びます。'),
  tf('q2', 'inference', 'Med fallskärm faller man fortare och fortare hela vägen ner.', False,
     'Då faller man med samma fart resten av vägen.', '{力|ちから}がつり{合|あ}うと、そのあとは{同|おな}じ{速|はや}さで{落|お}ちていきます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Dubbelt så stor kraft ger dubbelt så stor acceleration. Accelerationen är … mot kraften.”', ['proportionell', 'konstant', 'snabb', 'tom'],
     'Accelerationen är proportionell mot den resulterande kraften: dubbelt så stor kraft ger dubbelt så stor acceleration.', '{力|ちから}が2{倍|ばい}になると{加速度|かそくど}も2{倍|ばい}になるので、「proportionell mot（〜に{比例|ひれい}する）」を{使|つか}います。'),
  ch('q4', 'detail', 'Varför halkar man lätt på is?', ['Friktionen är liten', 'Tyngdkraften är stor', 'Kroppen har ingen tröghet', 'Luften bromsar'],
     'På is är friktionen mot marken liten, så man halkar lätt.', '{氷|こおり}の{上|うえ}では{摩擦|まさつ}が{小|ちい}さいので、{滑|すべ}りやすいです。'),
  tf('q5', 'inference', 'I ett laboratorium som kretsar runt jorden finns det ingen tyngdkraft.', False,
     'I ett laboratorium som kretsar runt jorden finns det fortfarande tyngdkraft, men laboratoriet och allt i det faller tillsammans.', '{重力|じゅうりょく}はありますが、{研究所|けんきゅうじょ}も{中|なか}のものもいっしょに{落|お}ちているので、{重|おも}さを{感|かん}じません。')])
conv = ('Ni pratar om krafter som ni känner i vardagen.',
 ['När har du märkt trögheten på en buss eller ett tåg?', 'Har du halkat på is någon gång? Vad hände?',
  'Skulle du vilja hoppa med fallskärm? Varför eller varför inte?', 'Hur tror du att det känns att leva i tyngdlöshet i flera månader?'])
facts = [
 {'text': 'Isaac Newton publicerade de tre rörelselagarna år 1687 i verket Philosophiæ Naturalis Principia Mathematica.', 'source': 'Nationalencyklopedin, uppslaget ”Newton, Isaac”; Encyclopædia Britannica, ”Newton’s laws of motion”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 {'text': 'Newtons andra lag: F = m · a. Accelerationen är proportionell mot den resulterande kraften och omvänt proportionell mot massan.', 'source': 'Nationalencyklopedin, uppslaget ”Newtons rörelselagar”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 {'text': 'Vid fallskärmshopp ökar luftmotståndet med farten tills det är lika stort som tyngdkraften; då är farten konstant (gränshastighet). Tyngdlöshet i en rymdstation beror på att stationen är i fritt fall runt jorden, inte på att tyngdkraften saknas.', 'source': 'Nationalencyklopedin, uppslagen ”fritt fall” och ”tyngdlöshet”', 'checked': '2026-12-12', 'recheck': 'aldrig'},
]
gk(127, 'newtons-lagar-i-vardagen', 'Newtons lagar i vardagen', 'ニュートンの{法則|ほうそく}と{日常|にちじょう}',
   'Lär dig hur Newtons lagar förklarar rörelse i vardagen, hur man mäter kraft och varför krafter ibland tar ut varandra.',
   'ニュートンの{法則|ほうそく}が{日常|にちじょう}の{動|うご}きをどう{説明|せつめい}するか、{力|ちから}をどう{測|はか}るか、そして{力|ちから}がつり{合|あ}うのはどんなときかを{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'mekanik'], factSources=facts)
