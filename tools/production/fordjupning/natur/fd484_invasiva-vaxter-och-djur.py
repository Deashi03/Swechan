import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.införa.2', explanation={
    'sv': 'Införa betyder här att människor tar med en art till ett nytt land, med flit eller av misstag. Signalkräftan är en art som har införts till Sverige från Nordamerika.',
    'ja': 'ここでの「införa」は、{人間|にんげん}が、わざと、または{偶然|ぐうぜん}に、ある{種|しゅ}を{新|あたら}しい{国|くに}へ{持|も}ち{込|こ}むことです。シグナルザリガニは、{北|きた}アメリカからスウェーデンに{持|も}ち{込|こ}まれた{種|しゅ}です。'})
fix('s.invasiv.1', examples=[
    {'sv': 'Många främmande växter är invasiva.', 'ja': '{多|おお}くの{外来|がいらい}{植物|しょくぶつ}は{侵略的|しんりゃくてき}です。'},
    {'sv': 'Signalkräftan räknas som invasiv i Sverige.', 'ja': 'シグナルザリガニはスウェーデンでは{侵略的|しんりゃくてき}な{種|しゅ}とされています。'}])
fix('s.konkurrera-ut.1', examples=[
    {'sv': 'Den höga växten konkurrerar ut de små ängsblommorna.', 'ja': 'その{背|せ}の{高|たか}い{植物|しょくぶつ}は、{小|ちい}さな{草地|くさち}の{花|はな}を{追|お}い{出|だ}してしまいます。'},
    {'sv': 'Signalkräftan har konkurrerat ut flodkräftan i många sjöar.', 'ja': 'シグナルザリガニは、{多|おお}くの{湖|みずうみ}でヨーロッパザリガニを{追|お}い{出|だ}してしまいました。'}])
fix('s.naturlig-fiende.1', examples=[
    {'sv': 'Nyckelpigan är en naturlig fiende till bladlössen.', 'ja': 'テントウムシはアブラムシの{天敵|てんてき}です。'},
    {'sv': 'Många invasiva växter saknar naturliga fiender i Sverige.', 'ja': '{多|おお}くの{侵略的|しんりゃくてき}な{植物|しょくぶつ}には、スウェーデンでは{天敵|てんてき}がいません。'}])
fix('s.bekämpa.1', examples=[
    {'sv': 'Kommunen bekämpar den invasiva växten längs ån.', 'ja': '{市|し}は{川沿|かわぞ}いの{侵略的|しんりゃくてき}な{植物|しょくぶつ}を{駆除|くじょ}しています。'},
    {'sv': 'Växten måste bekämpas i flera år innan den försvinner.', 'ja': 'その{植物|しょくぶつ}は、なくなるまで{何年|なんねん}も{駆除|くじょ}し{続|つづ}けなければなりません。'}])
fix('s.parkslide.1', defSv='En hög växt från Japan med stora blad och ihåliga stammar, som sprider sig mycket och är svår att bli av med.')
reading = ('Arter som tar över', [
 'När människor reser och handlar över hela jorden, följer djur och växter med. Vissa har man infört med flit, till exempel som vackra växter i trädgården. Andra har kommit av misstag. De flesta av dem klarar sig inte i det nya landet, men några sprider sig snabbt och gör skada. De kallas invasiva arter.',
 'En invasiv art saknar ofta naturliga fiender i sitt nya land. I hemlandet finns det djur, svampar och sjukdomar som håller nere antalet, men här finns de inte. Därför kan arten öka mycket snabbt och konkurrera ut inhemska arter, som inte hinner anpassa sig.',
 'Lupinen är ett känt exempel. Den kommer från Nordamerika och sattes förr i trädgårdar och längs vägar. I dag gör den vägkanterna lila och rosa varje sommar. Men lupinen gör jorden rikare på näring, och då försvinner små ängsblommor som behöver fattig jord.',
 'Parkslide kommer från Japan och planterades förr i parker. En liten bit av roten räcker för att en ny planta ska växa. Jätteloka är ännu farligare: om man får dess saft på huden och sedan är i solen, kan man få svåra sår. Båda sprids ofta när någon slänger trädgårdsavfall i skogen. Därför ska sådana växter lämnas på kommunens återvinningscentral, inte läggas i komposten.',
 'I havet kommer nya arter ofta med barlastvatten. Stora fartyg tar in vatten i en hamn och släpper ut det i en annan, och med vattnet följer små djur och ägg. Kommuner och länsstyrelser försöker bekämpa de värsta arterna, men det är svårt att få bort en art när den väl har spridit sig. Bäst är att stoppa den tidigt.'],
 [ch('q1', 'detail', 'Varför kan en invasiv art öka mycket snabbt?', ['Den saknar naturliga fiender i det nya landet', 'Den är mindre än de inhemska arterna', 'Den lever bara i trädgårdar', 'Den är vacker'],
     'En invasiv art saknar ofta naturliga fiender i sitt nya land.', '{侵略的|しんりゃくてき}な{種|しゅ}には、{新|あたら}しい{国|くに}では{天敵|てんてき}がいないことが{多|おお}いからです。'),
  ch('q2', 'inference', 'Varför försvinner små ängsblommor där lupinen växer?', ['Lupinen gör jorden rikare på näring', 'Lupinen äter upp dem', 'Lupinen gör jorden torrare', 'Lupinen sprider en sjukdom'],
     'Men lupinen gör jorden rikare på näring, och då försvinner små ängsblommor som behöver fattig jord.', 'ルピナスが{土|つち}を{肥|こ}やすので、やせた{土|つち}を{必要|ひつよう}とする{小|ちい}さな{草地|くさち}の{花|はな}がなくなります。'),
  tf('q3', 'usage', 'Man kan lägga parkslide och jätteloka i komposten hemma.', False,
     'Därför ska sådana växter lämnas på kommunens återvinningscentral, inte läggas i komposten.', 'そのような{植物|しょくぶつ}は{堆肥|たいひ}に{入|い}れず、{市|し}のリサイクルセンターに{持|も}っていくべきです。'),
  ch('q4', 'detail', 'Hur kommer nya arter ofta till havet?', ['Med barlastvatten', 'Med trädgårdsavfall', 'Med lupiner', 'Med vinden'],
     'I havet kommer nya arter ofta med barlastvatten.', '{海|うみ}では、{新|あたら}しい{種|しゅ}はバラスト{水|すい}といっしょに{来|く}ることがよくあります。'),
  tf('q5', 'detail', 'Det är lättast att stoppa en invasiv art tidigt.', True,
     'Bäst är att stoppa den tidigt.', '{早|はや}いうちに{止|と}めるのがいちばんです。')])
conv = ('Ni pratar om främmande växter och djur som sprider sig.',
 ['Finns det invasiva arter där du bor? Vilka?', 'Parkslide kommer från Japan. Vilka arter har kommit till Japan från andra länder?',
  'Tycker du att lupinerna längs vägarna är vackra eller ett problem?', 'Vad kan man göra i sin egen trädgård för att inte sprida invasiva arter?'])
fd(484, 'invasiva-vaxter-och-djur', 'Invasiva växter och djur', '{侵略的|しんりゃくてき}な{外来|がいらい}の{動植物|どうしょくぶつ}',
   'Lär dig förklara hur främmande arter kommer till ett nytt land, varför en del av dem sprider sig och gör skada, och hur man kan stoppa dem.',
   '{外来種|がいらいしゅ}がどのように{新|あたら}しい{国|くに}に{来|く}るか、なぜその{一部|いちぶ}が{広|ひろ}がって{害|がい}をもたらすのか、そしてどう{止|と}められるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['ekologi', 'naturvård'])
