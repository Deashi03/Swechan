import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.glänsa.1', examples=[{'sv': 'Den nya bilen glänser i solen.', 'ja': '{新|あたら}しい{車|くるま}が{日|ひ}の{光|ひかり}でぴかぴか{光|ひか}っています。'}],
 explanation={
 'sv': 'Något som glänser är blankt, så att ljuset syns på ytan, till exempel en ny bil, en ring av guld eller blött hår. Man säger att något lyser när det själv ger ljus, men att det glänser när ljuset kommer tillbaka från ytan.',
 'ja': '「glänsa」は、{表面|ひょうめん}がつやつやして{光|ひかり}が{映|うつ}って{見|み}えることです。たとえば{新|あたら}しい{車|くるま}、{金|きん}の{指輪|ゆびわ}、ぬれた{髪|かみ}などに{使|つか}います。{自分|じぶん}で{光|ひかり}を{出|だ}すものには「lysa」を、{光|ひかり}を{反射|はんしゃ}するものには「glänsa」を{使|つか}います。'})
fix('s.blända.1', explanation={
 'sv': 'Att blända betyder att ett starkt ljus lyser någon i ögonen, så att den personen inte ser på en kort stund. Man säger att solen eller en bil bländar. När man kör bil på natten ska man inte blända den som kommer emot, och därför byter man från helljus till halvljus.',
 'ja': '「blända」は、{強|つよ}い{光|ひかり}が{人|ひと}の{目|め}に{入|はい}って、しばらく{見|み}えなくさせることです。{太陽|たいよう}や{車|くるま}がまぶしいときに{使|つか}います。{夜|よる}に{車|くるま}を{運転|うんてん}するときは、{対向車|たいこうしゃ}の{目|め}をくらませないように、ハイビームからロービームに{切|き}り{替|か}えます。'})
fix('s.blända.2', defSv='Göra så starkt intryck på någon att den inte kan tänka klart.')
reading = ('Blanka, matta och genomskinliga ytor', [
 'När ljus träffar en blank yta, som en spegel, kastas det tillbaka på ett ordnat sätt. Infallsvinkeln är alltid lika stor som reflektionsvinkeln. Därför ser vi en tydlig spegelbild.',
 'En matt yta, som papper eller en målad vägg, är ojämn när man ser den mycket nära. Där kastas ljuset tillbaka åt alla håll. Det kallas diffus reflektion, och man ser ingen spegelbild. En yta som glänser ligger någonstans mittemellan.',
 'En reflex fungerar på ett speciellt sätt. Den kastar tillbaka ljuset från en bils strålkastare nästan rakt tillbaka mot bilen. Därför ser den som kör bilen dig långt innan hon skulle ha sett dig utan reflex.',
 'Starkt ljus kan också vara ett problem. Om strålkastarna lyser rakt i ögonen, bländar de, och man ser dåligt en stund. Därför byter man till svagare ljus när en annan bil kommer emot.',
 'Ett genomskinligt material, som glas, släpper igenom det mesta av ljuset. Men även glas reflekterar lite. När det är mörkt ute och ljust inne, kan man därför se sin spegelbild i fönstret.'],
 [tf('q1', 'detail', 'Infallsvinkeln är alltid lika stor som reflektionsvinkeln.', True,
     'Infallsvinkeln är alltid lika stor som reflektionsvinkeln.', '{入射角|にゅうしゃかく}と{反射角|はんしゃかく}はいつも{同|おな}じ{大|おお}きさです。'),
  ch('q2', 'usage', 'Vilken sorts reflektion får man från ett matt papper?', ['Diffus reflektion', 'En tydlig spegelbild', 'Ingen reflektion alls', 'Samma som från en spegel'],
     'Det kallas diffus reflektion, och man ser ingen spegelbild.', 'つやのない{紙|かみ}では{光|ひかり}があらゆる{方向|ほうこう}にはね{返|かえ}る{乱反射|らんはんしゃ}が{起|お}こります。'),
  ch('q3', 'inference', 'Varför är en reflex bra när man går ute i mörkret?', ['Ljuset går tillbaka mot bilen', 'Den lyser av sig själv', 'Den bländar bilen', 'Den gör kläderna genomskinliga'],
     'Den kastar tillbaka ljuset från en bils strålkastare nästan rakt tillbaka mot bilen.', '{反射材|はんしゃざい}は{車|くるま}のライトをほぼまっすぐ{車|くるま}の{方|ほう}へ{返|かえ}すので、{運転|うんてん}する{人|ひと}に{見|み}えます。'),
  tf('q4', 'detail', 'Man byter till starkare ljus när en annan bil kommer emot.', False,
     'Därför byter man till svagare ljus när en annan bil kommer emot.', '{対向車|たいこうしゃ}が{来|く}たら、{弱|よわ}い{光|ひかり}に{切|き}り{替|か}えます。'),
  ch('q5', 'inference', 'Varför ser man sin spegelbild i fönstret på kvällen?', ['Glaset reflekterar lite ljus', 'Glaset är matt', 'Glaset bländar', 'Glaset släpper inte igenom ljus'],
     'Men även glas reflekterar lite.', 'ガラスも{少|すこ}し{光|ひかり}を{反射|はんしゃ}するので、{外|そと}が{暗|くら}いと{自分|じぶん}の{姿|すがた}が{映|うつ}って{見|み}えます。')])
conv = ('Ni pratar om ljus i trafiken och i hemmet.',
 ['Använder du reflex när du går ute på kvällen? Varför eller varför inte?', 'Har du blivit bländad av solen eller av en bil? Vad hände?',
  'Tycker du bäst om blanka eller matta ytor hemma, till exempel på väggar och möbler?', 'Är reflexer vanliga i Japan?'])
fo(110, 'blankt-matt-och-genomskinligt', 'Blankt, matt och genomskinligt', 'つやのあるもの、つや{消|け}し、{透明|とうめい}なもの',
   'Lär dig förklara hur ljus reflekteras mot blanka och matta ytor, hur en reflex fungerar och varför starkt ljus kan vara farligt i trafiken.',
   'つやのある{面|めん}とつやのない{面|めん}で{光|ひかり}がどう{反射|はんしゃ}するか、{反射材|はんしゃざい}がどうはたらくか、そしてなぜ{強|つよ}い{光|ひかり}が{交通|こうつう}で{危険|きけん}になりうるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'fysik', 'ljus'])
