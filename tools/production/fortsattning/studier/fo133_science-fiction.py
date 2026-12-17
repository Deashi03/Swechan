import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.science-fiction.1', defSv='Berättelser om hur framtiden, tekniken eller livet bland stjärnorna skulle kunna bli.')
fix('s.rymdskepp.1', defSv='En farkost som kan resa från jorden ut bland stjärnorna med människor eller saker.')
fix('s.galax.1', defSv='En mycket stor grupp av miljarder stjärnor som hör ihop och rör sig tillsammans.',
    defJa='まとまって{一緒|いっしょ}に{動|うご}く、{何十億|なんじゅうおく}もの{星|ほし}の{巨大|きょだい}な{集|あつ}まり。',
    examples=[{'sv': 'Forskarna tror att det finns flera hundra miljarder galaxer.',
               'ja': '{科学者|かがくしゃ}たちは、{銀河|ぎんが}は{何千億|なんぜんおく}もあると{考|かんが}えています。'}])
fix('s.ljusår.1', defSv='Den sträcka som ljuset går på ett år; ett mått på mycket långa avstånd, till exempel mellan stjärnor.',
    defJa='{光|ひかり}が{一年|いちねん}で{進|すす}む{距離|きょり}。{星|ほし}と{星|ほし}の{間|あいだ}のような、とても{長|なが}い{距離|きょり}の{単位|たんい}。')
fix('s.utomjording.1', explanation={
    'sv': 'Ordet betyder ”en som är utanför jorden”. Forskare letar också efter liv på andra planeter, men än så länge har ingen hittat något.',
    'ja': '{文字通|もじどお}りには「{地球|ちきゅう}の{外|そと}の{者|もの}」という{意味|いみ}です。{科学者|かがくしゃ}もほかの{惑星|わくせい}に{生命|せいめい}がないか{探|さが}していますが、{今|いま}のところ{何|なに}も{見|み}つかっていません。'})
reading = ('Vad är science fiction?', [
 'Science fiction är berättelser om hur framtiden kan bli. Författaren tar något som forskare vet i dag och frågar: vad händer om tekniken går mycket längre? Därför handlar många böcker och filmer om resor till andra planeter.',
 'Avstånden i sådana berättelser är enorma. Ljuset från den närmaste stjärnan efter solen behöver drygt fyra år för att nå jorden. Stjärnan ligger alltså drygt fyra ljusår bort. Vår egen galax är omkring 100 000 ljusår bred. Ett rymdskepp i en bok måste därför ofta resa snabbare än ljuset, något som är omöjligt i verkligheten.',
 'En känd svensk berättelse om ett rymdskepp är Aniara av Harry Martinson från 1956. Den handlar om människor som lämnar jorden, som har blivit farlig att leva på, men kommer ur kurs och försvinner bort bland stjärnorna.',
 'Andra berättelser handlar om möten med en utomjording. Ibland är besökaren farlig, ibland klokare än människorna. Lika vanligt är maskiner som tänker själva. En robot med artificiell intelligens kan i boken bli en vän, men också en fara.',
 'Science fiction ställer också svåra frågor om människan. Är en klon samma person som originalet? Sedan forskare 1996 gjorde en klon av ett får som fick namnet Dolly är frågan inte bara fantasi.',
 'Många serier och böcker slutar varje kapitel med en cliffhanger, ett spännande slut som gör att man genast vill läsa vidare.'],
 [ch('q1', 'detail', 'Hur långt bort ligger den närmaste stjärnan efter solen?', ['Drygt fyra ljusår', 'Omkring 100 000 ljusår', 'Ett ljusår', 'Drygt fyra år med rymdskepp'],
     'Stjärnan ligger alltså drygt fyra ljusår bort.', 'その{星|ほし}は4{光年|こうねん}{余|あま}り{離|はな}れています。'),
  tf('q2', 'detail', 'Aniara är skriven av Harry Martinson.', True,
     'En känd svensk berättelse om ett rymdskepp är Aniara av Harry Martinson från 1956.', '{宇宙船|うちゅうせん}についての{有名|ゆうめい}なスウェーデンの{物語|ものがたり}に、ハリー・マーティンソンの『アニアーラ』（1956{年|ねん}）があります。'),
  ch('q3', 'usage', 'Vilket ord passar? Ett spännande slut på ett kapitel som gör att man vill läsa vidare kallas …', ['en cliffhanger', 'en klon', 'en galax', 'en robot'],
     'Många serier och böcker slutar varje kapitel med en cliffhanger, ett spännande slut som gör att man genast vill läsa vidare.', '「cliffhanger」は、すぐに{続|つづ}きを{読|よ}みたくなるような、はらはらする{章|しょう}の{終|お}わり{方|かた}です。'),
  tf('q4', 'inference', 'Enligt texten kan ett rymdskepp i verkligheten resa snabbare än ljuset.', False,
     'Ett rymdskepp i en bok måste därför ofta resa snabbare än ljuset, något som är omöjligt i verkligheten.', '{光|ひかり}より{速|はや}く{進|すす}むことは、{現実|げんじつ}には{不可能|ふかのう}です。'),
  ch('q5', 'inference', 'Varför är frågan om kloner inte bara fantasi?', ['Eftersom man redan har gjort en klon av ett djur', 'Eftersom en robot kan tänka själv', 'Eftersom Aniara handlar om kloner', 'Eftersom forskare har hittat en utomjording'],
     'Sedan forskare 1996 gjorde en klon av ett får som fick namnet Dolly är frågan inte bara fantasi.', '1996{年|ねん}に{科学者|かがくしゃ}がドリーという{羊|ひつじ}のクローンを{作|つく}ってから、この{問|と}いはただの{空想|くうそう}ではなくなりました。')])
conv = ('Ni pratar om science fiction i böcker, filmer och serier.',
 ['Vilken science fiction-film eller bok minns du bäst? Vad handlar den om?', 'Skulle du vilja resa med ett rymdskepp till en annan planet? Varför eller varför inte?',
  'Tror du att robotar med artificiell intelligens blir en vän eller en fara i framtiden?', 'Finns det känd science fiction från Japan, till exempel anime eller manga? Berätta.'])
fo(133, 'science-fiction', 'Science fiction', 'SF（サイエンス・フィクション）',
   'Lär dig tala om science fiction: rymdskepp, planeter, robotar och stora frågor om framtiden.',
   'SFについて{話|はな}せるようになります。{宇宙船|うちゅうせん}、{惑星|わくせい}、ロボット、そして{未来|みらい}についての{大|おお}きな{問|と}いです。',
   'B1', reading, conv, tags=['litteratur', 'böcker', 'framtid'])
