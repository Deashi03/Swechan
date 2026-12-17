import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sluka.1', examples=[
 {'sv': 'Ormen slukar musen hel.', 'ja': 'ヘビはネズミを{丸飲|まるの}みにします。'}],
 frame={'subject': 'Ormen', 'complement': 'musen'})
fix('s.kamouflage.1', explanation={
 'sv': 'Kamouflage är färger, mönster eller saker som gör att man inte syns. Soldaternas gröna och bruna kläder är ett slags kamouflage, och man kan också lägga grenar och nät över en kanon eller en bil. Många djur har ett eget kamouflage i sina färger och mönster.',
 'ja': '「kamouflage」は、{姿|すがた}が{見|み}えないようにする{色|いろ}、{模様|もよう}、{物|もの}のことです。{兵士|へいし}の{緑|みどり}や{茶色|ちゃいろ}の{服|ふく}は{一種|いっしゅ}の{迷彩|めいさい}で、{大砲|たいほう}や{車|くるま}の{上|うえ}に{枝|えだ}や{網|あみ}をかけることもあります。{多|おお}くの{動物|どうぶつ}も、{体|からだ}の{色|いろ}や{模様|もよう}という{自分|じぶん}の{迷彩|めいさい}を{持|も}っています。'})
reading = ('Att hitta mat och att inte bli mat', [
 'Alla djur måste äta, och de har olika sätt att hitta sin mat. Inom biologin kallar man det födosök. Rovdjuren jagar andra djur, men de gör det på olika sätt.',
 'Vissa rovdjur väntar. En krokodil kan ligga på lur i vattnet i flera timmar, med bara ögonen ovanför ytan. När ett djur kommer för att dricka, kan krokodilen plötsligt kasta sig över det. Andra rovdjur använder näsan. En varg kan vädra ett byte på långt håll och sedan följa lukten. Rovfåglar använder i stället ögonen. En falk kan störtdyka mot en fågel i över 300 kilometer i timmen.',
 'Många rovdjur äter bytet i bitar, men ormar slukar sina byten hela. En orm kan sluka en mus som är mycket större än ormens eget huvud, eftersom käkarna kan öppnas mycket brett.',
 'Alla djur jagar inte. Vildsvin rotar i jorden med trynet efter rötter, maskar och svamp. Ekorrar och möss hamstrar mat på hösten. De gömmer nötter och frön på olika ställen och äter dem under vintern.',
 'De djur som riskerar att bli mat har i stället sätt att skydda sig. Det viktigaste är ofta kamouflage, alltså färger och mönster som gör att djuret smälter in i naturen. Men kamouflage hjälper bara om djuret är orörligt, eftersom ett rovdjur lätt ser något som rör sig. Vissa djur går ännu längre och spelar död. Många rovdjur vill nämligen bara äta byten som de själva har dödat.'],
 [ch('q1', 'detail', 'Hur fångar krokodilen sitt byte?', ['Den ligger på lur och kastar sig över bytet', 'Den följer lukten på långt håll', 'Den störtdyker från luften', 'Den rotar i jorden'],
     'När ett djur kommer för att dricka, kan krokodilen plötsligt kasta sig över det.', 'ワニは{水|みず}の{中|なか}で{待|ま}ち{伏|ぶ}せし、{動物|どうぶつ}が{水|みず}を{飲|の}みに{来|く}ると{飛|と}びかかります。'),
  ch('q2', 'usage', 'Vad betyder det att en varg vädrar ett byte?', ['Den känner lukten av bytet', 'Den ser bytet på långt håll', 'Den hör bytet', 'Den gömmer bytet'],
     'En varg kan vädra ett byte på långt håll och sedan följa lukten.', '「vädra」は、{遠|とお}くから{獲物|えもの}のにおいを{嗅|か}ぎつけることです。'),
  tf('q3', 'detail', 'En orm kan bara sluka byten som är mindre än dess huvud.', False,
     'En orm kan sluka en mus som är mycket större än ormens eget huvud, eftersom käkarna kan öppnas mycket brett.', 'ヘビはあごを{大|おお}きく{開|ひら}けるので、{自分|じぶん}の{頭|あたま}よりずっと{大|おお}きいネズミも{丸飲|まるの}みにできます。'),
  tf('q4', 'detail', 'Ekorrar gömmer nötter på hösten för att äta dem på vintern.', True,
     'De gömmer nötter och frön på olika ställen och äter dem under vintern.', 'リスやネズミは{秋|あき}に{木|き}の{実|み}や{種|たね}を{隠|かく}し、{冬|ふゆ}に{食|た}べます。'),
  ch('q5', 'inference', 'Varför fungerar det att spela död?', ['Många rovdjur vill bara äta byten som de själva har dödat', 'Rovdjuren kan inte se djur som ligger ner', 'Döda djur luktar inte', 'Rovdjuren blir rädda'],
     'Många rovdjur vill nämligen bara äta byten som de själva har dödat.', '{多|おお}くの{肉食動物|にくしょくどうぶつ}は、{自分|じぶん}で{殺|ころ}した{獲物|えもの}しか{食|た}べないからです。')])
conv = ('Ni pratar om hur djur hittar mat och skyddar sig.',
 ['Vilket rovdjur tycker du har det smartaste sättet att jaga?', 'Har du sett vildsvin, ekorrar eller andra djur leta mat i naturen?',
  'Vilka djur i Japan har ett bra kamouflage?', 'Hamstrar du något hemma, till exempel mat inför vintern?'])
fd(268, 'jakt-och-fodosok', 'Jakt och födosök', '{狩|か}りと{採食|さいしょく}',
   'Lär dig beskriva hur olika djur hittar och fångar sin mat och hur bytesdjur skyddar sig mot rovdjur.',
   'いろいろな{動物|どうぶつ}が{食|た}べ{物|もの}をどうやって{見|み}つけて{捕|と}らえるか、そして{獲物|えもの}になる{動物|どうぶつ}が{肉食動物|にくしょくどうぶつ}からどう{身|み}を{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'djur'])
