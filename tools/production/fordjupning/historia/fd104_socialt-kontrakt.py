import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett kontrakt som ingen har skrivit under', [
 'Varför ska vi lyda överheten? Förr sa man att kungen hade fått sin makt från Gud. Men på 1600-talet kom en ny idé: staten bygger på en överenskommelse mellan människorna, ett socialt kontrakt eller samhällskontrakt.',
 'Thomas Hobbes bad oss tänka oss ett naturtillstånd utan stat. Där råder laglöshet, och självbevarelsedriften gör att alla är rädda för alla. Livet blir, skrev han i Leviathan 1651, ensamt, fattigt, hårt och kort. För att få trygghet avstår människorna från en del av sin frihet och överlåter makten till en stark ledare. Därför ansåg Hobbes att enväldet var den bästa formen av stat.',
 'John Locke var mer positiv. För honom bygger staten på folkets samtycke, och kontraktet är ömsesidigt: medborgarna har en förpliktelse att följa lagen, men staten har också en förpliktelse att skydda deras rättigheter. Medborgarna åtnjuter rättigheter som de kan åberopa mot staten, och om staten bryter kontraktet får folket göra uppror.',
 'Jean-Jacques Rousseau skrev 1762 att lagarna ska följa allmänviljan, det som är bäst för alla som helhet. Då är man fri, eftersom man följer lagar som man själv har varit med om att stifta. Ur sådana tankar kom idén om folksuveränitet: den högsta makten ligger hos folket. Den svenska grundlagen börjar fortfarande med att all offentlig makt utgår från folket.',
 'Ingen av oss har skrivit under något kontrakt. Därför ser många filosofer det sociala kontraktet som hypotetiskt: vilka regler skulle kloka människor välja? År 1971 föreslog John Rawls att vi ska välja bakom okunnighetens slöja, utan att veta vem vi själva kommer att bli. Ett rättvist anspråk är då ett krav som alla skulle kunna godta.',
 ], [
  ch('q1', 'detail', 'Hur beskrev Hobbes livet i naturtillståndet?', ['Ensamt, fattigt och kort', 'Lyckligt och fritt', 'Lugnt och rättvist', 'Rikt och tryggt'],
     'Livet blir, skrev han i Leviathan 1651, ensamt, fattigt, hårt och kort.', '{孤独|こどく}で{貧|まず}しく、{短|みじか}いものだと{書|か}きました。', correct=3),
  ch('q2', 'inference', 'Varför avstår människorna från en del av sin frihet enligt Hobbes?', ['För att få trygghet', 'För att få pengar', 'För att Gud vill det', 'För att de är lata'],
     'För att få trygghet avstår människorna från en del av sin frihet och överlåter makten till en stark ledare.', '{安全|あんぜん}を{得|え}るためです。', correct=0),
  ch('q3', 'detail', 'Vad får folket göra enligt Locke om staten bryter kontraktet?', ['Göra uppror', 'Lämna landet', 'Betala mer skatt', 'Välja en ny kung själva'],
     'Medborgarna åtnjuter rättigheter som de kan åberopa mot staten, och om staten bryter kontraktet får folket göra uppror.', '{反乱|はんらん}を{起|お}こしてもよいとされました。', correct=2),
  tf('q4', 'inference', 'Hobbes och Locke hade samma syn på enväldet.', False,
     'Därför ansåg Hobbes att enväldet var den bästa formen av stat.', 'ホッブズは{専制君主制|せんせいくんしゅせい}が{最|もっと}もよい{国家|こっか}の{形|かたち}だと{考|かんが}えましたが、ロックの{考|かんが}えは{違|ちが}いました。'),
  tf('q5', 'usage', 'Det sociala kontraktet är enligt texten ett papper som alla medborgare har skrivit under.', False,
     'Ingen av oss har skrivit under något kontrakt.', '{本当|ほんとう}に{署名|しょめい}した{人|ひと}は{誰|だれ}もいません。'),
 ])
conv = ('Ni diskuterar idén om ett socialt kontrakt mellan medborgarna och staten.',
 ['Hur tror du att människor skulle leva utan stat?', 'Vilken frihet skulle du avstå från för att få mer trygghet?', 'Vad lovar staten dig, och vad lovar du staten?', 'Vilka regler skulle du välja bakom okunnighetens slöja?'])
fd(104, 'socialt-kontrakt', 'Socialt kontrakt', '{社会契約|しゃかいけいやく}',
   'Lär dig hur Hobbes, Locke och Rousseau förklarade varför människor lever i en stat, och vad ett socialt kontrakt är.',
   'ホッブズ、ロック、ルソーが、なぜ{人々|ひとびと}は{国家|こっか}の{中|なか}で{生|い}きるのかをどう{説明|せつめい}したか、そして{社会契約|しゃかいけいやく}とは{何|なに}かを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'politisk filosofi', 'socialt kontrakt'])
