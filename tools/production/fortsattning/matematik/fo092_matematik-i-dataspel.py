import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.medurs.1', explanation={
 'sv': 'Medurs betyder åt samma håll som klockans visare går. Man använder ordet om skruvar, lock och rattar, men också i matematik. En rotation medurs skrivs ofta med ett minustecken, till exempel −90 grader.',
 'ja': '「medurs」は、{時計|とけい}の{針|はり}と{同|おな}じ{方向|ほうこう}にという{意味|いみ}です。ねじやふた、ハンドルについて{使|つか}うほか、{数学|すうがく}でも{使|つか}います。{時計回|とけいまわ}りの{回転|かいてん}は、−90{度|ど}のようにマイナスの{記号|きごう}をつけて{書|か}くことがよくあります。'})
fix('s.datorgrafik.1', explanation={
 'sv': 'Datorgrafik är bilder, filmer och spelvärldar som skapas med datorer. När en figur i ett spel vrids, flyttas eller blir större räknar datorn med matriser, ofta miljoner gånger per sekund. Därför är matriser mycket viktiga inom datorgrafik.',
 'ja': '「datorgrafik」は、コンピューターで{作|つく}る{画像|がぞう}、{映像|えいぞう}、ゲームの{世界|せかい}です。ゲームのキャラクターが{回|まわ}ったり、{動|うご}いたり、{大|おお}きくなったりするとき、コンピューターは{行列|ぎょうれつ}を{使|つか}って、{一秒|いちびょう}に{何百万回|なんびゃくまんかい}も{計算|けいさん}します。そのため、{行列|ぎょうれつ}はコンピューターグラフィックスでとても{大切|たいせつ}です。'})
fix('s.slumpförsök.1',
 examples=[{'sv': 'Att kasta ett mynt är ett enkelt slumpförsök.', 'ja': 'コインを{投|な}げるのは、{簡単|かんたん}な{確率|かくりつ}の{試行|しこう}です。'},
  {'sv': 'I slumpförsöket drar man en kula ur en påse utan att titta.', 'ja': 'その{試行|しこう}では、{見|み}ないで{袋|ふくろ}から{玉|たま}を1つ{取|と}り{出|だ}します。'}],
 explanation={
 'sv': 'Ett slumpförsök är ett försök som man kan göra många gånger, men där man inte kan veta resultatet i förväg. Att kasta en tärning, kasta ett mynt eller dra ett kort ur en kortlek är vanliga exempel. Varje möjligt resultat kallas ett utfall.',
 'ja': '「slumpförsök」は、{何度|なんど}もくり{返|かえ}せるけれど、{結果|けっか}を{前|まえ}もって{知|し}ることのできない{実験|じっけん}です。サイコロを{振|ふ}る、コインを{投|な}げる、トランプから1{枚|まい}{引|ひ}くなどがよくある{例|れい}です。{起|お}こりうる{一|ひと}つ{一|ひと}つの{結果|けっか}を「utfall」と{言|い}います。'})
fix('s.utfallsrum.1', examples=[
 {'sv': 'Utfallsrummet för en tärning är talen 1 till 6.', 'ja': 'サイコロの{標本空間|ひょうほんくうかん}は、1から6までの{数|かず}です。'},
 {'sv': 'När man kastar ett mynt två gånger har utfallsrummet fyra utfall.', 'ja': 'コインを2{回|かい}{投|な}げるとき、{標本空間|ひょうほんくうかん}には4つの{結果|けっか}があります。'}])
fix('s.krona-eller-klave.1',
 defSv='De två sidorna på ett mynt, när man kastar myntet för att bestämma något.',
 usageNote={'sv': 'Man frågar ofta bara ”Krona eller klave?” innan man kastar myntet.', 'ja': 'コインを{投|な}げる{前|まえ}に、「Krona eller klave?（{表|おもて}か{裏|うら}か）」とだけ{聞|き}くことがよくあります。'},
 explanation={
 'sv': 'Krona eller klave är de två sidorna på ett mynt. Innan man kastar myntet väljer var och en sin sida. Den som har valt sidan som hamnar uppåt vinner.',
 'ja': '「krona eller klave」は、コインの{両面|りょうめん}のことです。コインを{投|な}げる{前|まえ}に、それぞれが{片方|かたほう}の{面|めん}を{選|えら}びます。{上|うえ}を{向|む}いた{面|めん}を{選|えら}んでいた{人|ひと}が{勝|か}ちです。'})
reading = ('Matematik i dataspel', [
 'Datorgrafik i spel bygger på matematik. När en figur i ett spel vrider sig, flyttas eller blir större, räknar datorn med matriser. Varje sådan ändring är en transformation som flyttar alla punkter enligt samma regel.',
 'När figuren svänger gör datorn en rotation. I matematik vrider man oftast moturs, och en rotation på 90 grader moturs gör att en pil som pekar åt höger i stället pekar uppåt. Om figuren ska vända tillbaka vrider datorn lika många grader medurs.',
 'En skjuvning gör att figuren lutar, till exempel när den springer snabbt. En kvadrat blir då en parallellogram, men arean ändras inte. Figurens skugga på marken räknas fram med en projektion. Man kan inte gå tillbaka från skuggan till figuren, eftersom skuggan inte visar hur hög figuren är.',
 'Många spel innehåller också sådant som ingen kan veta i förväg. Varje gång spelaren snurrar ett lyckohjul eller gör ett tärningskast i spelet är det ett slumpförsök: resultatet kan bli olika varje gång. Alla möjliga utfall tillsammans kallas utfallsrummet. För en vanlig tärning är det talen 1 till 6.',
 'Ett enkelt exempel är krona eller klave, där utfallsrummet bara har två utfall. Datorn kan inte kasta ett riktigt mynt, så den räknar fram tal som är svåra att gissa.'],
 [ch('q1', 'detail', 'Vad räknar datorn med när en figur vrider sig eller blir större?', ['Matriser', 'Tärningar', 'Lyckohjul', 'Skuggor'],
     'När en figur i ett spel vrider sig, flyttas eller blir större, räknar datorn med matriser.', 'キャラクターが{回|まわ}ったり{大|おお}きくなったりするとき、コンピューターは{行列|ぎょうれつ}で{計算|けいさん}します。'),
  ch('q2', 'usage', 'Åt vilket håll vrider datorn figuren för att vända tillbaka efter en rotation moturs?', ['Medurs', 'Moturs', 'Uppåt', 'Den vrider den inte alls'],
     'Om figuren ska vända tillbaka vrider datorn lika många grader medurs.', '{元|もと}に{戻|もど}すには、{同|おな}じ{角度|かくど}だけ{時計回|とけいまわ}りに{回|まわ}します。'),
  tf('q3', 'detail', 'En skjuvning ändrar arean på en kvadrat.', False,
     'En kvadrat blir då en parallellogram, men arean ändras inte.', 'せん{断|だん}{変換|へんかん}では{形|かたち}は{変|か}わりますが、{面積|めんせき}は{変|か}わりません。'),
  tf('q4', 'inference', 'Man kan inte se hur hög figuren är bara från dess skugga.', True,
     'Man kan inte gå tillbaka från skuggan till figuren, eftersom skuggan inte visar hur hög figuren är.', '{影|かげ}には{高|たか}さの{情報|じょうほう}がないので、{影|かげ}から{元|もと}の{形|かたち}に{戻|もど}すことはできません。'),
  ch('q5', 'detail', 'Hur många utfall har utfallsrummet för krona eller klave?', ['Två', 'Ett', 'Sex', 'Fyra'],
     'Ett enkelt exempel är krona eller klave, där utfallsrummet bara har två utfall.', 'コインの{表|おもて}か{裏|うら}かでは、{結果|けっか}は2つだけです。')])
conv = ('Ni pratar om spel och om matematiken bakom dem.',
 ['Vilka spel tycker du om, och vad i dem bygger på slump?', 'Har du någon gång bestämt något med krona eller klave?',
  'Hur skulle du förklara skillnaden mellan medurs och moturs för ett barn?', 'Tycker du att datorgrafiken i spel har blivit bättre de senaste åren? På vilket sätt?'])
fo(92, 'matematik-i-dataspel', 'Matematik i dataspel', 'ゲームの{中|なか}の{数学|すうがく}',
   'Lär dig beskriva hur figurer vrids, lutas och får skugga med hjälp av matematik, och förklara vad ett slumpförsök och dess möjliga utfall är.',
   '{数学|すうがく}を{使|つか}って{図形|ずけい}を{回|まわ}したり、{傾|かたむ}けたり、{影|かげ}をつけたりする{方法|ほうほう}を{説明|せつめい}し、{確率|かくりつ}の{試行|しこう}とその{結果|けっか}とは{何|なに}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'geometri', 'sannolikhet'])
