import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.prisma.2', explanation={'sv': 'Inom fysiken är ett prisma en bit genomskinligt glas, oftast med tre sidor. När vitt ljus går genom ett prisma bryts det två gånger. Varje färg bryts lite olika mycket, och därför delas ljuset upp i alla färger, som i en regnbåge. I geometrin betyder prisma en kropp med två likadana sidor som botten och topp.',
 'ja': '{物理|ぶつり}の「prisma」は、ふつう{三|みっ}つの{面|めん}をもつ{透明|とうめい}なガラスです。{白|しろ}い{光|ひかり}がプリズムを{通|とお}ると、{二回|にかい}{屈折|くっせつ}します。{色|いろ}ごとに{屈折|くっせつ}のしかたが{少|すこ}しずつ{違|ちが}うので、{光|ひかり}は{虹|にじ}のようにすべての{色|いろ}に{分|わ}かれます。{幾何学|きかがく}では「prisma」は{角柱|かくちゅう}を{意味|いみ}します。'})
fix('s.spektrum.1', defSv='Alla färger som finns i ljuset, i en rad från rött till blått.',
 defJa='{光|ひかり}にふくまれるすべての{色|いろ}を、{赤|あか}から{青|あお}まで{順|じゅん}に{並|なら}べたもの。',
 explanation={'sv': 'Ett spektrum är alla färger i ljuset, ordnade i en rad: rött, orange, gult, grönt och blått. Man kan se spektrumet när vitt ljus går genom ett prisma eller i en regnbåge. I vardagen används ordet också om en stor bredd: ett brett spektrum av åsikter.',
  'ja': '「spektrum（スペクトル）」は、{光|ひかり}の{色|いろ}を{赤|あか}、だいだい、{黄|き}、{緑|みどり}、{青|あお}の{順|じゅん}に{並|なら}べたものです。{白|しろ}い{光|ひかり}がプリズムを{通|とお}ったときや、{虹|にじ}で{見|み}ることができます。ふだんの{言葉|ことば}では「{幅広|はばひろ}さ」の{意味|いみ}にもなります：「ett brett spektrum av åsikter（{幅広|はばひろ}い{意見|いけん}）」。'})
reading = ('Ljusets färger', [
 'Vanligt solljus ser vitt ut, men det är en blandning av många färger. Det visade den engelske forskaren Isaac Newton redan på 1660-talet. Han lät solljus gå genom ett prisma av glas och fick fram en rad med färger på väggen. Varje färg bryts olika mycket i glaset, och därför delas vitt ljus upp. Raden av färger kallas ett spektrum.',
 'Samma sak händer i naturen när man ser en regnbåge. Då har man solen bakom sig och regn framför sig. Varje regndroppe fungerar som ett litet prisma. Ljuset bryts när det går in i droppen, studsar mot baksidan och bryts igen när det kommer ut. Rött syns i bågens yttre kant och lila i den inre.',
 'Mellan de stora färgerna i spektrumet finns det många nyanser. Ögat kan skilja på ungefär en miljon nyanser, men det har bara tre sorters celler för färg. De reagerar mest på rött, grönt och blått ljus.',
 'Därför kallas rött, grönt och blått för ljusets tre primärfärger. En skärm har små lampor i just de färgerna. Om alla tre lyser lika starkt, ser vi vitt.',
 'Ett föremål får sin färg av det ljus som det inte tar upp. En grön växt absorberar mest rött och blått ljus och kastar tillbaka det gröna. Ett färgfilter fungerar på liknande sätt. Ett rött färgfilter absorberar de andra färgerna och släpper bara igenom det röda ljuset.'],
 [ch('q1', 'detail', 'Vad visade Newton med ett prisma?', ['Att vitt ljus är en blandning av många färger', 'Att ljus inte kan gå genom glas', 'Att regnbågen bara har tre färger', 'Att solljus är rött'],
     'Vanligt solljus ser vitt ut, men det är en blandning av många färger. Det visade den engelske forskaren Isaac Newton redan på 1660-talet.', 'ニュートンは、{白|しろ}い{光|ひかり}がたくさんの{色|いろ}の{混|ま}ざったものであることを{示|しめ}しました。'),
  tf('q2', 'detail', 'I en regnbåge syns lila i bågens yttre kant.', False,
     'Rött syns i bågens yttre kant och lila i den inre.', '{虹|にじ}のいちばん{外側|そとがわ}は{赤|あか}で、{紫|むらさき}は{内側|うちがわ}です。'),
  ch('q3', 'usage', 'Vad gör ett rött färgfilter?', ['Det absorberar de andra färgerna och släpper igenom rött', 'Det gör allt ljus vitt', 'Det delar upp ljuset i ett spektrum', 'Det absorberar bara rött ljus'],
     'Ett rött färgfilter absorberar de andra färgerna och släpper bara igenom det röda ljuset.', '{赤|あか}いカラーフィルターは{他|ほか}の{色|いろ}を{吸収|きゅうしゅう}し、{赤|あか}い{光|ひかり}だけを{通|とお}します。'),
  ch('q4', 'inference', 'Varför ser en växt grön ut?', ['Den kastar tillbaka det gröna ljuset', 'Den absorberar allt grönt ljus', 'Den lyser som en lampa', 'Den består av små prismor'],
     'En grön växt absorberar mest rött och blått ljus och kastar tillbaka det gröna.', '{植物|しょくぶつ}は{赤|あか}と{青|あお}の{光|ひかり}を{吸収|きゅうしゅう}し、{緑|みどり}の{光|ひかり}をはね{返|かえ}すので、{緑|みどり}に{見|み}えます。'),
  tf('q5', 'inference', 'Den som vill se en regnbåge ska ha solen framför sig.', False,
     'Då har man solen bakom sig och regn framför sig.', '{虹|にじ}を{見|み}るときは、{太陽|たいよう}が{後|うし}ろにあり、{前|まえ}に{雨|あめ}があります。')])
conv = ('Ni pratar om färger och ljus i naturen och hemma.',
 ['När såg du en regnbåge senast? Var var du?', 'Vilken färg tycker du bäst om, och vilken nyans av den?',
  'Varför tror du att många har ljusa kläder på sommaren?', 'Har du sett ett prisma eller ett färgfilter i skolan eller på jobbet?'])
fo(270, 'farger-och-spektrum', 'Färger och spektrum', '{色|いろ}とスペクトル',
   'Lär dig förklara hur vitt ljus delas upp i ett spektrum, hur en regnbåge bildas och varför saker har olika färger.',
   '{白色光|はくしょくこう}がどのようにスペクトルに{分|わ}かれるか、{虹|にじ}がどうできるか、そしてなぜ{物|もの}に{色|いろ}があるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'fysik', 'ljus'])
