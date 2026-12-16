import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.blekmedel.1', examples=[
 {'sv': 'Använd inte blekmedel på färgade kläder.', 'ja': '{色物|いろもの}の{服|ふく}に{漂白剤|ひょうはくざい}を{使|つか}わないでください。'},
 {'sv': 'Hon tvättar vita handdukar med lite blekmedel.', 'ja': '{彼女|かのじょ}は{白|しろ}いタオルを{少|すこ}しの{漂白剤|ひょうはくざい}で{洗|あら}います。'}])
fix('s.hårt-vatten.1', defSv='Vatten med mycket av ett vitt ämne från marken, som kan fastna i maskiner.',
 defJa='{土|つち}から{来|く}る{白|しろ}い{物質|ぶっしつ}をたくさん{含|ふく}み、{機械|きかい}にこびりつくことがある{水|みず}。',
 explanation={'sv': 'Hårt vatten innehåller mycket av ett vitt ämne från marken. Det gör att tvättmedel fungerar sämre och att det blir vita fläckar i vattenkokare och dusch. I vissa delar av Sverige är vattnet hårt.',
  'ja': '「hårt vatten」（{硬水|こうすい}）は、{土|つち}から{来|く}る{白|しろ}い{物質|ぶっしつ}をたくさん{含|ふく}む{水|みず}です。{洗剤|せんざい}の{効|き}きが{悪|わる}くなり、ポットやシャワーに{白|しろ}い{汚|よご}れがつきます。スウェーデンの{一部|いちぶ}は{硬水|こうすい}です。'})
fix('s.fällning.1', defSv='Ett svårlösligt ämne som bildas när man blandar två vätskor. Det gör att vätskan inte längre är klar, och sedan sjunker det till botten.',
 explanation={'sv': 'En fällning bildas när joner från två olika lösningar möts och bildar ett ämne som är svårlösligt i vatten. Då är vätskan plötsligt inte klar längre, och efter en stund ligger fällningen som ett lager på botten. En sådan reaktion kallas fällningsreaktion. Man använder fällning till exempel när man gör vatten rent.',
  'ja': '{沈殿|ちんでん}は、{二|ふた}つの{違|ちが}う{溶液|ようえき}のイオンが{出会|であ}って、{水|みず}に{溶|と}けにくい{物質|ぶっしつ}ができるときに{生|しょう}じます。すると{液体|えきたい}が{急|きゅう}に{濁|にご}り、しばらくすると{沈殿|ちんでん}が{底|そこ}に{層|そう}になってたまります。このような{反応|はんのう}を「fällningsreaktion（{沈殿反応|ちんでんはんのう}）」と{言|い}います。{沈殿|ちんでん}は、たとえば{水|みず}をきれいにするときに{利用|りよう}されます。'})
fix('s.fällning.2', defSv='När man sågar ner träd.')
reading = ('Kalk i vattnet', [
 'I vissa delar av Sverige, till exempel på Gotland och Öland, består berggrunden av kalksten. När regnvatten rinner genom marken, löser det upp lite av stenen. Vattnet får då mycket kalk, och man säger att det är hårt vatten.',
 'Hårt vatten ser lika klart ut som annat vatten, eftersom kalken finns där som joner. Men när man värmer vattnet, bildas ett ämne som är svårlösligt. Det blir små fasta korn som sjunker till botten. Därför får man ett vitt lager i vattenkokaren, och tvättmedel fungerar sämre.',
 'Man kan avkalka vattenkokaren med en syra, till exempel saft från citroner. Syran löser upp kalken, och efter en stund är vattenkokaren ren igen. Man ska däremot aldrig blanda syra med blekmedel, eftersom det kan bildas en giftig gas.',
 'När ett svårlösligt ämne bildas i en vätska kallas det en fällning. I skolan kan man blanda två klara lösningar och se hur det plötsligt bildas små vita korn som långsamt sjunker. Båda ämnena löser sig i vatten var för sig, men tillsammans bildar de ett ämne som är svårlösligt.',
 'Också i köket händer det kemi. Olja och nötter blir härskna när fettet reagerar med syre. Därför har man ofta antioxidanter i mat, till exempel vitamin C eller E, som gör att oxidationen går långsammare.'],
 [ch('q1', 'detail', 'Varför har man hårt vatten på Gotland?', ['Berggrunden består av kalksten', 'Det regnar mycket där', 'Havet ligger nära', 'Vattnet kommer från sjöar'],
     'I vissa delar av Sverige, till exempel på Gotland och Öland, består berggrunden av kalksten.', 'ゴットランド{島|とう}の{岩盤|がんばん}は{石灰岩|せっかいがん}でできているからです。'),
  ch('q2', 'usage', 'Vad är en fällning?', ['Ett svårlösligt ämne som bildas i en vätska', 'En vätska som är helt klar', 'En syra från citroner', 'Ett medel som tar bort färg'],
     'När ett svårlösligt ämne bildas i en vätska kallas det en fällning.', '{液体|えきたい}の{中|なか}に{溶|と}けにくい{物質|ぶっしつ}ができたものを{沈殿|ちんでん}と{言|い}います。'),
  tf('q3', 'detail', 'Man kan avkalka en vattenkokare med saft från citroner.', True,
     'Man kan avkalka vattenkokaren med en syra, till exempel saft från citroner.', 'レモン{汁|じる}のような{酸|さん}で{電気|でんき}ケトルの{水垢|みずあか}を{取|と}ることができます。'),
  tf('q4', 'inference', 'Det är en bra idé att blanda citronsaft med blekmedel när man städar.', False,
     'Man ska däremot aldrig blanda syra med blekmedel, eftersom det kan bildas en giftig gas.', '{酸|さん}と{漂白剤|ひょうはくざい}を{混|ま}ぜると{有毒|ゆうどく}なガスが{出|で}ることがあるので、{混|ま}ぜてはいけません。'),
  ch('q5', 'detail', 'Varför har man antioxidanter i mat?', ['Så att oxidationen går långsammare', 'Så att maten blir sötare', 'Så att vattnet blir hårt', 'Så att det bildas en fällning'],
     'Därför har man ofta antioxidanter i mat, till exempel vitamin C eller E, som gör att oxidationen går långsammare.', '{抗酸化物質|こうさんかぶっしつ}は{酸化|さんか}を{遅|おそ}くするために{食品|しょくひん}に{入|い}れられます。')])
conv = ('Ni pratar om vatten, städning och mat som blir gammal.',
 ['Är vattnet hårt där du bor? Hur märker du det?', 'Hur avkalkar du vattenkokaren eller kaffebryggaren?',
  'Hur förvarar du nötter och olja så att de inte blir härskna?', 'Använder du blekmedel när du tvättar? Varför eller varför inte?'])
fo(254, 'kalk-och-fallningar', 'Kalk och fällningar', '{石灰|せっかい}と{沈殿|ちんでん}',
   'Lär dig förklara varför det bildas kalk i vattenkokaren, hur man tar bort den och vad som händer i en fällningsreaktion.',
   'なぜ{電気|でんき}ケトルに{水垢|みずあか}がつくのか、それをどう{取|と}るのか、そして{沈殿反応|ちんでんはんのう}で{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'reaktioner'])
