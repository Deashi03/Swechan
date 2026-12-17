import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ståtlig.1', examples=[
 {'sv': 'Älgen är ett ståtligt djur med sina stora horn.', 'ja': 'ヘラジカは{大|おお}きな{角|つの}をもつ{堂々|どうどう}とした{動物|どうぶつ}です。'},
 {'sv': 'Älgen såg ståtlig ut där den stod vid skogskanten.', 'ja': 'ヘラジカは{森|もり}のはずれに{立|た}っていて、{堂々|どうどう}として{見|み}えました。'}],
 explanation={'sv': 'Ståtlig används om människor, djur och byggnader som ser stora, starka och vackra ut, så att man lägger märke till dem. Man säger till exempel en ståtlig älg, en ståtlig man eller en ståtlig herrgård. Ordet är positivt.',
  'ja': '「ståtlig」は、{大|おお}きく{強|つよ}く{美|うつく}しく{見|み}えて{目|め}を{引|ひ}く{人|ひと}や{動物|どうぶつ}、{建物|たてもの}に{使|つか}います。「en ståtlig älg（{堂々|どうどう}としたヘラジカ）」「en ståtlig man（{立派|りっぱ}な{男性|だんせい}）」「en ståtlig herrgård（{立派|りっぱ}な{屋敷|やしき}）」のように{言|い}います。よい{意味|いみ}の{言葉|ことば}です。'})
fix('s.människoapa.1', defSv='En stor apa utan svans, till exempel en orangutang.',
 defJa='オランウータンのような、{尾|お}のない{大型|おおがた}のサル。',
 examples=[
 {'sv': 'Orangutangen är en människoapa som lever i Asien.', 'ja': 'オランウータンはアジアにすむ{類人猿|るいじんえん}です。'},
 {'sv': 'Människoaporna har ingen svans.', 'ja': '{類人猿|るいじんえん}には{尾|お}がありません。'}],
 explanation={'sv': 'Till människoaporna hör orangutanger i Asien och flera arter i Afrika. Två av arterna i Afrika är våra närmaste släktingar. Människoaporna har ingen svans och är större än andra apor. I biologin räknas ofta också människan till samma grupp. Människan härstammar inte från någon nu levande människoapa, men vi har gemensamma förfäder.',
  'ja': '{類人猿|るいじんえん}には、アジアのオランウータンと、アフリカのいくつかの{種|しゅ}がいます。アフリカの{種|しゅ}のうち{二|ふた}つ（チンパンジーとボノボ）は、わたしたちにいちばん{近|ちか}い{親戚|しんせき}です。{類人猿|るいじんえん}には{尾|お}がなく、ほかのサルより{大|おお}きい{体|からだ}をしています。{生物学|せいぶつがく}では{人間|にんげん}も{同|おな}じグループに{入|はい}ることがよくあります。{人間|にんげん}は{今|いま}{生|い}きているどの{類人猿|るいじんえん}から{進化|しんか}したわけでもなく、{共通|きょうつう}の{祖先|そせん}をもっています。'})
fix('s.gorilla.1', defSv='En mycket stor och stark apa med svart hår. Den lever i regnskogen i Afrika.',
 defJa='{黒|くろ}い{毛|け}をした、とても{大|おお}きくて{力|ちから}の{強|つよ}いサル。アフリカの{熱帯雨林|ねったいうりん}にすむ。')
reading = ('Människans långa resa', [
 'Människan hör till en grupp djur som kallas människoapor. Hit hör också gorillan, som lever i Afrika, och orangutangen, som lever i Asien. En vuxen gorillahane är ett ståtligt djur som kan väga över 150 kilo. Men människan härstammar inte från gorillan. Vi har bara gemensamma förfäder, som levde i Afrika för ungefär sex till sju miljoner år sedan.',
 'De första arterna i människans släktlinje kallas förmänniskor. Det viktigaste som skilde dem från andra apor var att de gick upprätt på två ben. Då blev händerna fria att bära mat och barn. Den mest kända förmänniskan är Lucy från Etiopien, som levde för drygt tre miljoner år sedan.',
 'Forskarna kan lära sig mycket av en skalle. Genom att mäta insidan får de veta hjärnvolymen. Hos Lucys art var hjärnan ungefär lika stor som hos en människoapa. Senare växte den, och hos dagens människa är den nästan tre gånger så stor.',
 'Med en större hjärna kom nya kunskaper. Människorna började göra stenverktyg genom att slå på en sten så att den fick en vass kant. Med verktygen kunde de skära kött och arbeta med trä. De lärde sig också att använda eld.',
 'I Europa och västra Asien levde neandertalarna. De var korta och kraftiga och tålde kyla bra. För ungefär 300 000 år sedan uppstod vår egen art, homo sapiens, i Afrika. Därifrån spred den sig över hela jorden. När homo sapiens kom till Europa, levde de två arterna där samtidigt en tid. Neandertalarna dog ut, men många människor i dag bär lite av deras arvsmassa.'],
 [ch('q1', 'detail', 'Var levde människans och människoapornas gemensamma förfäder?', ['I Afrika', 'I Europa', 'I Asien', 'I Etiopien och Asien'],
     'Vi har bara gemensamma förfäder, som levde i Afrika för ungefär sex till sju miljoner år sedan.', 'わたしたちの{共通|きょうつう}の{祖先|そせん}は、{約|やく}600{万|まん}〜700{万年前|まんねんまえ}にアフリカに{住|す}んでいました。'),
  tf('q2', 'inference', 'Människan härstammar från gorillan.', False,
     'Men människan härstammar inte från gorillan.', '{人間|にんげん}はゴリラから{進化|しんか}したのではありません。{共通|きょうつう}の{祖先|そせん}がいるだけです。'),
  ch('q3', 'usage', 'Vad betyder det att förmänniskorna gick upprätt?', ['De gick rakt på två ben', 'De gick på fyra ben', 'De gick mycket långt', 'De gick i grupper'],
     'Det viktigaste som skilde dem från andra apor var att de gick upprätt på två ben.', '「upprätt」は、{体|からだ}をまっすぐにして{二本|にほん}の{足|あし}で{歩|ある}くことです。'),
  ch('q4', 'detail', 'Hur får forskarna veta hjärnvolymen hos en gammal art?', ['De mäter insidan av en skalle', 'De räknar stenverktygen', 'De studerar dagens apor', 'De mäter händerna'],
     'Genom att mäta insidan får de veta hjärnvolymen.', '{頭蓋骨|ずがいこつ}の{内側|うちがわ}を{測|はか}ることで、{脳|のう}の{容積|ようせき}がわかります。'),
  tf('q5', 'detail', 'Homo sapiens och neandertalare levde i Europa samtidigt en tid.', True,
     'När homo sapiens kom till Europa, levde de två arterna där samtidigt en tid.', 'ホモ・サピエンスがヨーロッパに{来|き}たとき、{二|ふた}つの{種|しゅ}はしばらく{同|おな}じ{時期|じき}にそこに{住|す}んでいました。')])
conv = ('Ni pratar om människans historia och om vad som gör oss till människor.',
 ['Har du sett en gorilla eller en orangutang på ett zoo? Hur kändes det?', 'Vad tror du var viktigast för människans utveckling: att gå upprätt, en större hjärna eller elden?',
  'Finns det museer om människans historia i Japan som du har besökt?', 'Vad tycker du att människor och människoapor har gemensamt?'])
fd(233, 'manniskans-evolution', 'Människans evolution', '{人類|じんるい}の{進化|しんか}',
   'Lär dig berätta hur människan utvecklades från tidiga förmänniskor till dagens art, och förklara vad fynd av skallar och verktyg kan visa.',
   '{人類|じんるい}が{初期|しょき}の{猿人|えんじん}から{今|いま}の{種|しゅ}へどのように{進化|しんか}したかを{話|はな}し、{頭蓋骨|ずがいこつ}や{道具|どうぐ}の{発見|はっけん}から{何|なに}がわかるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'evolution'])
