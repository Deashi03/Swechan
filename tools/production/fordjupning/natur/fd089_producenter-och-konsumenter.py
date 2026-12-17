import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.producent.2', explanation={
 'sv': 'I biologin är producenterna de växter som gör sin egen mat genom fotosyntes. De är alltid först i en näringskedja, och alla djur är beroende av dem. Ordet producent används också i ekonomi om företag som tillverkar varor.',
 'ja': '{生物学|せいぶつがく}では、「producent（{生産者|せいさんしゃ}）」は{光合成|こうごうせい}で{自分|じぶん}の{栄養|えいよう}をつくる{植物|しょくぶつ}のことです。いつも{食物連鎖|しょくもつれんさ}の{最初|さいしょ}にいて、すべての{動物|どうぶつ}がそれに{頼|たよ}っています。{経済|けいざい}では、{商品|しょうひん}をつくる{会社|かいしゃ}のことも「producent」と{言|い}います。'})
fix('s.konsument.2', explanation={
 'sv': 'I biologin är en konsument ett djur som inte kan göra sin egen mat och därför måste äta något annat som lever eller har levt. Växtätare och köttätare är konsumenter, och det är också djur som äter både växter och kött. I vardagen betyder konsument annars en person som köper varor.',
 'ja': '{生物学|せいぶつがく}では、「konsument（{消費者|しょうひしゃ}）」は{自分|じぶん}で{栄養|えいよう}をつくれないので、ほかの{生|い}き{物|もの}を{食|た}べなければならない{動物|どうぶつ}のことです。{草食動物|そうしょくどうぶつ}も{肉食動物|にくしょくどうぶつ}も、{植物|しょくぶつ}と{肉|にく}の{両方|りょうほう}を{食|た}べる{動物|どうぶつ}も、みな{消費者|しょうひしゃ}です。ふだんの{言葉|ことば}では、{物|もの}を{買|か}う{人|ひと}のことを「konsument」と{言|い}います。'})
fix('s.primärkonsument.1', defSv='Ett djur som äter producenter, alltså växter på land eller i vatten.',
 defJa='{生産者|せいさんしゃ}、つまり{陸|りく}や{水|みず}の{中|なか}の{植物|しょくぶつ}を{食|た}べる{動物|どうぶつ}。')
fix('s.djurplankton.1', explanation={
 'sv': 'Djurplankton är små djur som driver omkring i vattnet, till exempel små kräftdjur och mycket unga fiskar. De är primärkonsumenter i hav och sjöar, eftersom de äter växtplankton. Själva blir de mat för fiskar och till och med för stora valar.',
 'ja': '「djurplankton（{動物|どうぶつ}プランクトン）」は、{水|みず}の{中|なか}をただよう{小|ちい}さな{動物|どうぶつ}で、{小|ちい}さな{甲殻類|こうかくるい}やとても{若|わか}い{魚|さかな}などがいます。{植物|しょくぶつ}プランクトンを{食|た}べるので、{海|うみ}や{湖|みずうみ}の{一次消費者|いちじしょうひしゃ}です。{自分|じぶん}たちは{魚|さかな}や、さらには{大|おお}きなクジラのえさになります。'})
reading = ('Energin börjar med solen', [
 'Alla ekosystem behöver energi, och nästan all energi kommer från solljus. Växter fångar ljuset med klorofyll, det gröna ämnet i bladen. Med hjälp av ljuset gör de socker av vatten och koldioxid. Det kallas fotosyntes.',
 'Eftersom växterna själva gör sin mat, kallas de producenter. Alla djur är beroende av dem. Ett djur som får sin energi genom att äta något annat som lever kallas en konsument.',
 'En ko som betar på en äng är en primärkonsument, eftersom den äter producenter. Ett djur som äter primärkonsumenter är en sekundärkonsument. En räv som äter en hare är ett exempel. Samma djur kan ha olika roller: när räven äter bär är den en primärkonsument.',
 'I hav och sjöar är de viktigaste producenterna inte stora växter utan alger. Många av dem är så små att man inte kan se dem. Sådana små alger som flyter i vattnet kallas växtplankton. De gör en stor del av allt syre på jorden.',
 'Växtplankton blir mat för djurplankton, mycket små djur som också flyter i vattnet. Djurplankton är alltså primärkonsumenter. Små fiskar som äter djurplankton är sekundärkonsumenter. På våren, när solljuset blir starkare, växer det mycket växtplankton, och snart blir det också mer djurplankton och fisk.'],
 [ch('q1', 'detail', 'Vad gör att bladen är gröna?', ['Klorofyll', 'Solljus', 'Socker', 'Syre'],
     'Växter fångar ljuset med klorofyll, det gröna ämnet i bladen.', '{葉|は}が{緑色|みどりいろ}なのは、{葉緑素|ようりょくそ}という{緑|みどり}の{物質|ぶっしつ}があるからです。'),
  ch('q2', 'usage', 'Vad är en ko som betar på en äng?', ['En primärkonsument', 'En producent', 'En sekundärkonsument', 'En alg'],
     'En ko som betar på en äng är en primärkonsument, eftersom den äter producenter.', '{草|くさ}を{食|は}むウシは、{生産者|せいさんしゃ}を{食|た}べるので{一次消費者|いちじしょうひしゃ}です。'),
  tf('q3', 'inference', 'Räven kan vara både primärkonsument och sekundärkonsument.', True,
     'Samma djur kan ha olika roller: när räven äter bär är den en primärkonsument.', 'キツネはノウサギを{食|た}べるときは{二次消費者|にじしょうひしゃ}、ベリーを{食|た}べるときは{一次消費者|いちじしょうひしゃ}です。'),
  tf('q4', 'detail', 'Alla alger är så stora att man kan se dem.', False,
     'Många av dem är så små att man inte kan se dem.', '{藻|も}の{多|おお}くは、{目|め}に{見|み}えないほど{小|ちい}さいです。'),
  ch('q5', 'inference', 'Varför blir det mer fisk i sjön efter våren?', ['Mer solljus ger mer växtplankton och mer mat', 'Fiskarna äter klorofyll', 'Djurplankton försvinner', 'Korna betar vid sjön'],
     'På våren, när solljuset blir starkare, växer det mycket växtplankton, och snart blir det också mer djurplankton och fisk.', '{春|はる}に{日光|にっこう}が{強|つよ}くなると{植物|しょくぶつ}プランクトンが{増|ふ}え、それを{食|た}べる{動物|どうぶつ}プランクトンや{魚|さかな}も{増|ふ}えます。')])
conv = ('Ni pratar om producenter och konsumenter i naturen.',
 ['Vilka producenter och konsumenter kan du se i en park?', 'Är du själv en primärkonsument, en sekundärkonsument eller båda?',
  'Har du sett en sjö som har blivit grön av alger?', 'Varför tror du att växtplankton är viktiga för oss människor?'])
fd(89, 'producenter-och-konsumenter', 'Producenter och konsumenter', '{生産者|せいさんしゃ}と{消費者|しょうひしゃ}',
   'Lär dig förklara hur energin från solen går från växter till djur, både på land och i vatten, och vilka roller olika växter och djur har.',
   '{太陽|たいよう}のエネルギーが、{陸|りく}でも{水|みず}の{中|なか}でも{植物|しょくぶつ}から{動物|どうぶつ}へどう{移|うつ}るか、そしていろいろな{生|い}き{物|もの}がどんな{役割|やくわり}をもっているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
