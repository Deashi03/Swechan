import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.slöjd.1', usageNote={
    'sv': 'Man skiljer ofta mellan träslöjd och slöjd med tyg. Ordet slöjd kan också betyda saker som man gör för hand av trä eller tyg.',
    'ja': '{木工|もっこう}（träslöjd）と{布|ぬの}を{使|つか}う{手芸|しゅげい}に{分|わ}けることがよくあります。「slöjd」は{手作|てづく}りの{工芸|こうげい}という{意味|いみ}でも{使|つか}われます。'})
fix('s.prestationsångest.1', defSv='Rädsla och oro för att inte klara något när man måste göra sitt bästa.',
    defJa='{全力|ぜんりょく}を{出|だ}さなければならないときに、うまくできないのではという{恐|おそ}れと{不安|ふあん}。',
    explanation={'sv': 'Prestationsångest är en stark oro för att misslyckas när man ska göra något viktigt, till exempel ett prov, ett tal inför andra eller en match. Hjärtat kan slå snabbt, man svettas och har svårt att tänka. Lite nervositet är normalt, men stark prestationsångest kan göra att resultatet blir sämre.',
                 'ja': '「prestationsångest」は、テスト・{人前|ひとまえ}でのスピーチ・スポーツの{試合|しあい}など、{大切|たいせつ}なことをするときに{失敗|しっぱい}するのではという{強|つよ}い{不安|ふあん}です。{心臓|しんぞう}がどきどきする、{汗|あせ}をかく、{考|かんが}えられなくなる、などが{起|お}こります。{少|すこ}しの{緊張|きんちょう}はふつうですが、{強|つよ}い{不安|ふあん}があると、かえって{結果|けっか}が{悪|わる}くなることがあります。'})
reading = ('En skoldag i Sverige', [
 'En skoldag i en svensk grundskola börjar ofta klockan åtta. På första lektionen kontrollerar läraren närvaron och skriver in den i datorn. Om en elev inte är där kan föräldrarna få ett meddelande samma dag.',
 'För att alla ska kunna lära sig behövs arbetsro i klassrummet. Ibland börjar lektionen med ett läxförhör, ett litet prov där läraren kontrollerar att eleverna har gjort läxan. Många elever känner stress inför prov, och en del får prestationsångest, alltså en stark rädsla för att misslyckas.',
 'Mellan lektionerna har eleverna rast. De yngre eleverna går ut på skolgården, där en rastvakt ser till att alla har det bra. Äldre elever kan ha en håltimme, en tid utan lektion mitt på dagen. Då kan de göra läxor eller vila. Böcker och jackor lägger de i sitt elevskåp.',
 'Vissa ämnen är typiska för Sverige. I slöjd gör eleverna saker av trä, metall eller tyg, till exempel en smörkniv eller en mössa. Ämnet har funnits i den svenska skolan i mer än hundra år.',
 'En sak som många japaner lägger märke till är kläderna. I Japan har de flesta elever på högstadiet skoluniform, men i Sverige har eleverna sina egna kläder. Det är också vanligt att elever säger du till sina lärare och använder deras förnamn.'],
 [ch('q1', 'detail', 'Vad gör rastvakten?', ['Ser till att alla har det bra på skolgården', 'Har läxförhör med eleverna', 'Skriver in närvaron i datorn', 'Låser elevernas skåp'],
     'De yngre eleverna går ut på skolgården, där en rastvakt ser till att alla har det bra.', '{見守|みまも}り{当番|とうばん}は、{校庭|こうてい}でみんなが{安全|あんぜん}に{過|す}ごせるように{見守|みまも}ります。'),
  tf('q2', 'detail', 'I Sverige har de flesta elever skoluniform.', False,
     'I Japan har de flesta elever på högstadiet skoluniform, men i Sverige har eleverna sina egna kläder.', 'スウェーデンでは、{生徒|せいと}は{制服|せいふく}ではなく{自分|じぶん}の{服|ふく}を{着|き}ています。'),
  ch('q3', 'usage', 'Vilket ord passar? En tid utan lektion mitt på skoldagen kallas …', ['en håltimme', 'ett läxförhör', 'ett elevskåp', 'en rastvakt'],
     'Äldre elever kan ha en håltimme, en tid utan lektion mitt på dagen.', '{一日|いちにち}の{途中|とちゅう}の{授業|じゅぎょう}がない{時間|じかん}は「håltimme（{空|あ}き{時間|じかん}）」です。'),
  tf('q4', 'inference', 'Föräldrarna kan få veta samma dag om deras barn inte är i skolan.', True,
     'Om en elev inte är där kan föräldrarna få ett meddelande samma dag.', '{生徒|せいと}が{来|き}ていないと、{保護者|ほごしゃ}はその{日|ひ}のうちに{連絡|れんらく}を{受|う}け{取|と}ることがあります。'),
  ch('q5', 'inference', 'Varför kan ett läxförhör vara svårt för en del elever?', ['De kan få prestationsångest', 'De har ingen rast', 'De har glömt sitt elevskåp', 'De har slöjd samma dag'],
     'Många elever känner stress inför prov, och en del får prestationsångest, alltså en stark rädsla för att misslyckas.', 'テストの{前|まえ}にストレスを{感|かん}じ、{失敗|しっぱい}への{強|つよ}い{不安|ふあん}を{持|も}つ{生徒|せいと}もいるからです。')])
conv = ('Ni pratar om en vanlig skoldag i Sverige och i Japan.',
 ['Vilket ämne tyckte du bäst om i skolan?', 'Vad gjorde du på rasterna när du var liten?',
  'Vad tycker du om skoluniform? Är det bra eller dåligt?', 'Vad kan en lärare göra för att få arbetsro i klassrummet?'])
fo(64, 'lektioner-och-raster', 'Lektioner och raster', '{授業|じゅぎょう}と{休|やす}み{時間|じかん}',
   'Lär dig följa och berätta om en vanlig skoldag i Sverige och jämföra den med en skoldag i Japan.',
   'スウェーデンのふつうの{学校|がっこう}の{一日|いちにち}について{理解|りかい}して{話|はな}し、{日本|にほん}の{学校|がっこう}の{一日|いちにち}と{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['skola', 'utbildning', 'vardag'])
