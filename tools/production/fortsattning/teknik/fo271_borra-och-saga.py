import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.cirkelsåg.1', explanation={
 'sv': 'Cirkelsågen sågar snabbt och rakt genom tjocka brädor och skivor. Det runda bladet har många vassa tänder och snurrar mycket fort. Den är kraftfull och farlig, så man använder alltid skyddsglasögon och hörselskydd. En sticksåg är bättre för kurvor.',
 'ja': '{丸|まる}のこは{厚|あつ}い{板|いた}でも{速|はや}くまっすぐ{切|き}れます。{丸|まる}い{刃|は}には{鋭|するど}い{歯|は}がたくさんあり、とても{速|はや}く{回|まわ}ります。{力|ちから}が{強|つよ}く{危険|きけん}なので、いつも{保護|ほご}メガネと{耳|みみ}あてを{使|つか}います。{曲線|きょくせん}にはジグソー（sticksåg）のほうが{向|む}いています。'})
reading = ('Att såga och borra i trä', [
 'Att såga och borra är två av de vanligaste arbetena i en verkstad. För varje arbete finns det verktyg som passar bättre eller sämre.',
 'Att såga betyder att dela trä eller något annat hårt med en såg. När man sågar av en bräda rakt över, så att den blir kortare, säger man att man kapar den. För långa, raka snitt använder man ofta en cirkelsåg, en elektrisk såg med ett runt blad. Den är snabb men farlig, så man ska alltid ha skyddsglasögon och hörselskydd. Om man vill såga kurvor eller ett hål mitt i en skiva, passar en sticksåg bättre. Dess korta blad rör sig upp och ner. För metall och plast använder man en bågfil, som trots namnet är en såg.',
 'Innan man sågar ska brädan sitta fast. Man sätter fast den mot arbetsbänken med en eller två tvingar. Efteråt ligger det sågspån överallt, och det är bra att städa bort det direkt.',
 'När man ska skruva i hårt trä eller nära en kant, kan träet spricka. Därför brukar man förborra: man gör ett litet hål med en tunn borr innan man skruvar.',
 'Om skruvens huvud inte ska sticka upp, kan man också försänka hålet. Då gör man en liten grop överst, så att huvudet hamnar jämnt med träet.'],
 [ch('q1', 'detail', 'Vilken såg passar bäst för kurvor?', ['En sticksåg', 'En cirkelsåg', 'En bågfil', 'En tving'],
     'Om man vill såga kurvor eller ett hål mitt i en skiva, passar en sticksåg bättre.', '{曲線|きょくせん}を{切|き}るにはジグソーが{向|む}いています。'),
  tf('q2', 'detail', 'En bågfil är en sorts fil.', False,
     'För metall och plast använder man en bågfil, som trots namnet är en såg.', '「bågfil（{弓|ゆみ}のこ）」は{名前|なまえ}に「fil（やすり）」とありますが、のこぎりです。'),
  ch('q3', 'usage', 'Vad gör man när man kapar en bräda?', ['Sågar av den rakt över så att den blir kortare', 'Gör ett litet hål i den', 'Sätter fast den med en tving', 'Gör en grop för skruvens huvud'],
     'När man sågar av en bräda rakt över, så att den blir kortare, säger man att man kapar den.', '{板|いた}をまっすぐ{切|き}って{短|みじか}くすることを「kapa」と{言|い}います。'),
  tf('q4', 'inference', 'Om man förborrar, är det mindre risk att träet spricker.', True,
     'Därför brukar man förborra: man gör ett litet hål med en tunn borr innan man skruvar.', '{下穴|したあな}をあけておくと、{木|き}が{割|わ}れにくくなります。'),
  ch('q5', 'inference', 'Varför försänker man ett hål?', ['Så att skruvens huvud inte sticker upp', 'Så att brädan blir kortare', 'Så att det blir mindre sågspån', 'Så att man kan såga kurvor'],
     'Om skruvens huvud inte ska sticka upp, kan man också försänka hålet.', 'ねじの{頭|あたま}が{出|で}っぱらないように、{皿|さら}もみをします。')])
conv = ('Ni pratar om att arbeta med trä.',
 ['Har du sågat eller borrat själv? Vad gjorde du?', 'Vilket verktyg tycker du är farligast? Varför?',
  'Varför tror du att många svenskar bygger saker själva?', 'Vad skulle du vilja lära dig att göra i en verkstad?'])
fo(271, 'borra-och-saga', 'Borrning och sågning', '{穴|あな}あけと{切断|せつだん}',
   'Lär dig välja rätt såg för olika arbeten och förklara hur man borrar och skruvar i trä utan att det spricker.',
   'いろいろな{作業|さぎょう}に{合|あ}ったのこぎりを{選|えら}び、{木|き}を{割|わ}らずに{穴|あな}をあけたりねじを{締|し}めたりする{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'verktyg', 'trä'])
