import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Grundformen "vinkel" och "varv" är okända här: definitionerna skrivs utan dem.
fix('s.vinkelspets.1', defSv='Den punkt där två linjer möts och bildar en spets, som i bokstaven V.',
    defJa='{二本|にほん}の{線|せん}が{出会|であ}って、Vの{字|じ}のような{先|さき}をつくる{点|てん}。',
    explanation={'sv': 'Vinkelspetsen är den punkt där vinkeln börjar. Därifrån går två linjer ut åt olika håll. När man mäter vinkeln, lägger man alltid gradskivans mitt på vinkelspetsen. I en figur med flera hörn säger man oftare bara hörn.',
                 'ja': 'vinkelspetsは{角|かく}が{始|はじ}まる{点|てん}で、そこから{二本|にほん}の{線|せん}が{別々|べつべつ}の{方向|ほうこう}に{出|で}ています。{角度|かくど}を{測|はか}るときは、いつも{分度器|ぶんどき}の{中心|ちゅうしん}をここに{合|あ}わせます。{角|かど}がいくつもある{図形|ずけい}では、ふつうhörn（{頂点|ちょうてん}、{角|かど}）と{言|い}います。'})
fix('s.vinkelben.1', defSv='En av de två linjerna som går ut från vinkelspetsen.',
    defJa='{角|かく}の{頂点|ちょうてん}から{出|で}ている{二本|にほん}の{線|せん}のうちの{一本|いっぽん}。',
    explanation={'sv': 'Det finns alltid två vinkelben. Hur långa de är spelar ingen roll för hur stor vinkeln är. Det är bara hur mycket de går isär som räknas. Därför kan man förlänga vinkelbenen när man mäter.',
                 'ja': '{角|かく}には{辺|へん}がいつも{二本|にほん}あります。{辺|へん}の{長|なが}さは{角度|かくど}の{大|おお}きさに{関係|かんけい}がなく、どれだけ{開|ひら}いているかだけが{大切|たいせつ}です。ですから{測|はか}るときに{辺|へん}を{延長|えんちょう}してもかまいません。'})
fix('s.rät-vinkel.1', defSv='Ett hörn mellan två linjer som är precis 90 grader, som hörnet på ett papper.',
    defJa='{紙|かみ}の{角|かど}のような、{二本|にほん}の{線|せん}がつくるちょうど90{度|ど}の{角|かく}。')
fix('s.spetsig-vinkel.1', defSv='Ett hörn mellan två linjer som är mindre än en rät vinkel, alltså under 90 grader.',
    defJa='{直角|ちょっかく}より{小|ちい}さい、つまり90{度|ど}より{小|ちい}さい{角|かく}。')
fix('s.trubbig-vinkel.1', defSv='Ett hörn mellan två linjer som är större än en rät vinkel men mindre än 180 grader.',
    defJa='{直角|ちょっかく}より{大|おお}きく、180{度|ど}より{小|ちい}さい{角|かく}。')
fix('s.rak-vinkel.1', defSv='Två räta vinklar bredvid varandra, alltså 180 grader. Vinkelbenen bildar då en rät linje.',
    defJa='{隣|とな}り{合|あ}う{二|ふた}つの{直角|ちょっかく}、つまり180{度|ど}の{角|かく}。{二本|にほん}の{辺|へん}が{一本|いっぽん}の{直線|ちょくせん}になる。')
fix('s.full-vinkel.1', defSv='Fyra räta vinklar tillsammans, alltså 360 grader, så att man har gått runt hela vägen.',
    defJa='{直角|ちょっかく}4つ{分|ぶん}、つまり360{度|ど}で、ちょうど{一周|いっしゅう}した{角|かく}。',
    examples=[{'sv': 'När den långa visaren har gått runt hela klockan, har den vridit sig en full vinkel.', 'ja': '{長|なが}い{針|はり}が{時計|とけい}を1{周|しゅう}すると、{周角|しゅうかく}だけ{回|まわ}ったことになります。'},
              {'sv': 'Fyra räta vinklar blir tillsammans en full vinkel.', 'ja': '{直角|ちょっかく}4つを{合|あ}わせると{周角|しゅうかく}になります。'}],
    explanation={'sv': 'En full vinkel är 360 grader. Vinkelbenen ligger då på varandra igen, precis som när man har vänt sig runt hela vägen och står som förut.',
                 'ja': '{周角|しゅうかく}は360{度|ど}です。{一周|いっしゅう}{回|まわ}って{元|もと}の{向|む}きに{戻|もど}ったときのように、{二本|にほん}の{辺|へん}がまた{重|かさ}なります。'})
reading = ('Från spetsig vinkel till full vinkel', [
 'Rita två linjer som börjar i samma punkt, ungefär som bokstaven V. Punkten där de möts kallas vinkelspets, och de två linjerna kallas vinkelben. Vinkeln visar hur mycket vinkelbenen går isär. Hur långa vinkelbenen är spelar ingen roll.',
 'Vinklar mäter man i grader med en gradskiva. Man lägger gradskivans mitt på vinkelspetsen och det ena vinkelbenet längs noll. Sedan läser man siffran där det andra vinkelbenet går. Om vinkelbenen är korta, kan man först förlänga dem med en streckad linje. Då ser man att den linjen inte är en del av figuren.',
 'Hörnet på ett papper är en rät vinkel, alltså precis 90 grader. Ett golv är vågrätt, och en vägg står vinkelrätt mot det. En spetsig vinkel är mindre än 90 grader, som i spetsen på en pizzabit. En trubbig vinkel är större än 90 grader men mindre än 180 grader, som när man öppnar en bok en bit.',
 'När klockan är sex, pekar visarna åt helt olika håll. De bildar en rak vinkel på 180 grader, och det ser ut som en rät linje. Två räta vinklar bredvid varandra blir alltså en rak vinkel. Om man vrider sig runt hela vägen tills man står som förut, har man vridit sig en full vinkel, alltså 360 grader.',
 'Man ska inte blanda ihop rät vinkel och rak vinkel, trots att orden låter lika. En rät vinkel är 90 grader, men en rak vinkel är 180 grader.'],
 [ch('q1', 'detail', 'Var lägger man gradskivans mitt när man mäter?', ['På vinkelspetsen', 'På det andra vinkelbenet', 'Mitt på papperet', 'Längst ut på en streckad linje'],
     'Man lägger gradskivans mitt på vinkelspetsen och det ena vinkelbenet längs noll.', '{分度器|ぶんどき}の{中心|ちゅうしん}を{角|かく}の{頂点|ちょうてん}に{合|あ}わせます。'),
  ch('q2', 'detail', 'Vad heter vinklar som är mindre än 90 grader?', ['Spetsiga vinklar', 'Trubbiga vinklar', 'Räta vinklar', 'Raka vinklar'],
     'En spetsig vinkel är mindre än 90 grader, som i spetsen på en pizzabit.', '90{度|ど}より{小|ちい}さい{角|かく}は{鋭角|えいかく}です。'),
  ch('q3', 'inference', 'Hur många räta vinklar blir tillsammans en full vinkel?', ['Fyra', 'Två', 'Tre', 'Sex'],
     'Om man vrider sig runt hela vägen tills man står som förut, har man vridit sig en full vinkel, alltså 360 grader.', '360 ÷ 90 = 4なので、{直角|ちょっかく}4つで{周角|しゅうかく}になります。'),
  tf('q4', 'inference', 'Om man gör vinkelbenen längre, blir vinkeln större.', False,
     'Hur långa vinkelbenen är spelar ingen roll.', '{辺|へん}の{長|なが}さは{角|かく}の{大|おお}きさに{関係|かんけい}ありません。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Ett golv ska vara …”', ['vågrätt', 'streckat', 'runt', 'lodrätt'],
     'Ett golv är vågrätt, och en vägg står vinkelrätt mot det.', '{床|ゆか}は{水平|すいへい}なので「vågrätt」です。')])
conv = ('Ni letar efter olika sorters vinklar runt omkring er.',
 ['Vilka räta vinklar kan du se i rummet just nu?', 'Var i vardagen ser du spetsiga eller trubbiga vinklar?',
  'Använde du gradskiva i skolan? Vad mätte ni då?', 'Hur många grader vrider du dig när du vänder dig om och går tillbaka?'])
gk(165, 'vinklar-och-vinkeltyper', 'Vinklar och vinkeltyper', '{角|かく}と{角|かく}の{種類|しゅるい}',
   'Lär dig vad en vinkel består av, hur man mäter den och vilka namn vinklar har beroende på hur stora de är.',
   '{角|かく}が{何|なに}からできているか、どのように{測|はか}るか、そして{大|おお}きさによって{角|かく}がどんな{名前|なまえ}で{呼|よ}ばれるかを{学|まな}びます。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
