import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.späckhuggare.1', defSv='En stor, svart och vit val som jagar fisk och andra djur i havet, även andra valar.',
    defJa='{魚|さかな}や{海|うみ}のほかの{動物|どうぶつ}、ほかのクジラまで{狩|か}る、{黒|くろ}と{白|しろ}の{大|おお}きなクジラ。')

reading = ('Svamp i skogen och valar på tv', [
 'En lördag i september gör Sara och Kenji en svamptur i skogen utanför staden. Det är jaktsäsong, så båda har jackor med stark orange färg. – Då ser jägarna att vi är människor och inte djur, säger Sara.',
 'Under en stor björk hittar de flera gula svampar. – Björken är svampens värdträd, förklarar Sara. Svampen och trädet hjälper varandra. Det sker ett utbyte: trädet ger svampen socker, och svampen ger trädet vatten och näring från marken.',
 'Hemma lägger Kenji en svamphatt på ett vitt papper. Nästa morgon har det blivit ett brunt sporavtryck. – Ungefär så går sporspridningen till i naturen också, säger Sara. Sporerna faller ner, och vinden tar dem till nya platser. I en svampbok tittar de på en bild av svampen i genomskärning, så att de ser hur den ser ut inuti.',
 'Till middag lagar de svampstuvning och äter den på rostat bröd. Kenji tycker att det är det godaste han har ätit på länge.',
 'På kvällen tittar de på ett program om livet i havet. De ser delfiner som hoppar ur vattnet och en grupp späckhuggare som jagar fisk tillsammans. – I morgon vill jag se havet i stället för skogen, skrattar Kenji.',
 ],
 [
  ch('q1', 'detail', 'Varför har Sara och Kenji orange jackor?', ['Det är jaktsäsong', 'Det regnar', 'Det är kallt i skogen', 'De vill synas på foton'],
     'Det är jaktsäsong, så båda har jackor med stark orange färg.', '{狩猟|しゅりょう}シーズンなので、{二人|ふたり}とも{目立|めだ}つオレンジ{色|いろ}の{上着|うわぎ}を{着|き}ています。'),
  ch('q2', 'usage', 'Vad betyder utbyte i texten?', ['Trädet och svampen ger varandra något', 'Kenji och Sara byter jackor', 'Svampen tar allt från trädet', 'De köper svamp i en affär'],
     'Det sker ett utbyte: trädet ger svampen socker, och svampen ger trädet vatten och näring från marken.', '{木|き}はきのこに{糖|とう}を、きのこは{木|き}に{水|みず}と{栄養|えいよう}をあげます。お{互|たが}いに{与|あた}え{合|あ}うのが utbyte です。'),
  tf('q3', 'detail', 'Sporavtrycket på papperet är vitt.', False,
     'Nästa morgon har det blivit ett brunt sporavtryck.', '{胞子紋|ほうしもん}は{茶色|ちゃいろ}です。'),
  ch('q4', 'inference', 'Vad vill Kenji göra nästa dag?', ['Åka till havet', 'Gå på en ny svamptur', 'Laga svampstuvning igen', 'Läsa svampboken'],
     '– I morgon vill jag se havet i stället för skogen, skrattar Kenji.', 'ケンジは{明日|あした}、{森|もり}ではなく{海|うみ}を{見|み}たいと{言|い}っています。'),
  tf('q5', 'inference', 'Kenji tyckte om maten.', True,
     'Kenji tycker att det är det godaste han har ätit på länge.', 'ケンジは、{久|ひさ}しぶりにいちばんおいしいものを{食|た}べたと{思|おも}っています。'),
 ])
conv = ('Ni pratar om att plocka svamp och om djur i skogen och havet.',
 ['Har du plockat svamp någon gång? Var och med vem?', 'Vilken svamprätt tycker du bäst om?', 'Har du sett delfiner eller valar i verkligheten?', 'Vad ska man tänka på i skogen när det är jaktsäsong?'])
v4(140, 'svamp-i-skogen-och-valar-i-havet', 'Svamp i skogen och valar i havet', '{森|もり}のきのこと{海|うみ}のクジラ',
   'Lär dig berätta om en svamptur, förstå hur svampar och träd lever tillsammans och hur sporerna sprids, och prata om djur som lever i havet.',
   'きのこ{狩|が}りについて{話|はな}し、きのこと{木|き}がどのように{一緒|いっしょ}に{生|い}きているか、{胞子|ほうし}がどう{広|ひろ}がるかを{理解|りかい}し、{海|うみ}にすむ{動物|どうぶつ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['natur', 'svamp', 'djur'])
