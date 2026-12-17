import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.köra.3', defSv='Låta datorn göra det som står i koden.', defJa='コードに{書|か}かれていることをコンピューターにさせる。',
    examples=[{'sv': 'Kör koden en gång till.', 'ja': 'コードをもう{一度|いちど}{実行|じっこう}してください。'}])
fix('s.räknare.2', defSv='Något som räknar hur många gånger något händer, till exempel en variabel i koden.',
    defJa='{何|なに}かが{何回|なんかい}{起|お}こったかを{数|かぞ}えるもの。たとえばコードの{中|なか}の{変数|へんすう}。',
    examples=[{'sv': 'Räknaren visar att loopen har gått runt fem gånger.', 'ja': 'カウンターは、ループが5{回|かい}{回|まわ}ったことを{示|しめ}しています。'}],
    explanation={'sv': 'En räknare håller reda på hur många gånger något har hänt. I koden är räknaren ofta en variabel som ökar med ett varje gång loopen går runt.',
                 'ja': 'カウンターは、{何|なに}かが{何回|なんかい}{起|お}こったかを{記録|きろく}します。コードでは、たいていループが{一回|いっかい}{回|まわ}るごとに1つ{増|ふ}える{変数|へんすう}です。'})
fix('s.räknare.1', defSv='En liten maskin som räknar ut tal åt en.')
fix('s.gå-igenom.2', frame={'subject': 'Hon', 'complement': 'läxan'})
fix('s.repetitiv.1', examples=[{'sv': 'Arbetet i fabriken var repetitivt.', 'ja': '{工場|こうじょう}の{仕事|しごと}は{単調|たんちょう}な{繰|く}り{返|かえ}しでした。'},
                               {'sv': 'Datorer är bra på repetitiva uppgifter.', 'ja': 'コンピューターは{繰|く}り{返|かえ}しの{多|おお}い{作業|さぎょう}が{得意|とくい}です。'}])
fix('s.automatisera.1', defSv='Låta en maskin eller en dator göra ett arbete som människor gjorde förut.',
    defJa='{以前|いぜん}は{人|ひと}がしていた{仕事|しごと}を、{機械|きかい}やコンピューターにさせる。',
    explanation={'sv': 'Att automatisera betyder att en dator eller en maskin tar över ett arbete, ofta ett arbete som är tråkigt och som man gör om och om igen. Med en loop kan man till exempel automatisera att skicka samma mejl till hundra kunder. När man diskuterar datorer och jobb frågar många vilka yrken som kommer att automatiseras.',
                 'ja': '「automatisera」は、コンピューターや{機械|きかい}が{仕事|しごと}を{引|ひ}き{受|う}けることです。たいていは、{退屈|たいくつ}で{繰|く}り{返|かえ}しの{多|おお}い{仕事|しごと}です。たとえば、ループを{使|つか}えば、100{人|にん}の{客|きゃく}に{同|おな}じメールを{送|おく}る{作業|さぎょう}を{自動化|じどうか}できます。コンピューターと{仕事|しごと}について{話|はな}し{合|あ}うとき、どの{職業|しょくぎょう}が{自動化|じどうか}されるのかがよく{問|と}われます。'})

reading = ('Låt datorn göra jobbet', [
 'Många uppgifter är repetitiva. Man gör samma sak om och om igen, till exempel skickar samma mejl till hundra kunder. Sådana uppgifter är tråkiga för människor men lätta för en dator. Med en loop kan man automatisera dem, alltså låta datorn göra arbetet.',
 'En loop fortsätter så länge ett villkor är sant. Ofta använder man en räknare, en variabel som håller reda på hur många gånger loopen har gått runt. Räknaren börjar på noll och ökar med ett varje gång. När räknaren når hundra blir villkoret falskt, och loopen slutar.',
 'En räknare kan också minska. Tänk dig en klocka som räknar ner från tio till noll. Då börjar räknaren på tio och minskar med ett varje sekund.',
 'Ibland vill man inte göra samma sak för alla. Om en kund inte har beställt något kan loopen hoppa över den kunden och gå vidare till nästa. Och om något går fel kan koden avbryta arbetet innan det är klart.',
 'Innan man kör koden är det klokt att gå igenom den rad för rad. Ett litet fel kan göra att loopen aldrig slutar. Då fortsätter datorn tills någon stoppar den.'],
 [ch('q1', 'detail', 'Vad gör en räknare i en loop?', ['Håller reda på hur många gånger loopen har gått runt', 'Skickar mejl till kunderna', 'Stänger av datorn', 'Skriver ny kod'],
     'Ofta använder man en räknare, en variabel som håller reda på hur många gånger loopen har gått runt.', 'カウンターは、ループが{何回|なんかい}{回|まわ}ったかを{記録|きろく}する{変数|へんすう}です。'),
  tf('q2', 'detail', 'En räknare kan bara öka.', False,
     'En räknare kan också minska.', 'カウンターは{減|へ}ることもあります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Kunden har inte beställt något, så loopen … den kunden.”', ['hoppar över', 'kör', 'ökar', 'går igenom'],
     'Om en kund inte har beställt något kan loopen hoppa över den kunden och gå vidare till nästa.', '{何|なに}も{注文|ちゅうもん}していない{客|きゃく}は「hoppa över（とばす）」して、{次|つぎ}に{進|すす}みます。'),
  tf('q4', 'inference', 'Om villkoret är ”räknaren är mindre än hundra”, slutar loopen när räknaren når hundra.', True,
     'När räknaren når hundra blir villkoret falskt, och loopen slutar.', 'カウンターが100になると{条件|じょうけん}が{偽|ぎ}になり、ループは{終|お}わります。'),
  ch('q5', 'inference', 'Varför är det klokt att gå igenom koden innan man kör den?', ['Ett litet fel kan göra att loopen aldrig slutar', 'Datorn kan inte läsa kod annars', 'Räknaren måste börja på tio', 'Loopen blir annars för snabb'],
     'Ett litet fel kan göra att loopen aldrig slutar.', '{小|ちい}さな{間違|まちが}いのせいで、ループが{終|お}わらなくなることがあるからです。')])
conv = ('Ni pratar om tråkiga och repetitiva uppgifter och om vad datorer kan göra åt oss.',
 ['Vilka repetitiva uppgifter gör du varje vecka?', 'Vilka av dem skulle du vilja automatisera?',
  'Vilka yrken tror du att datorer kommer att ta över? Vilka kommer de aldrig att ta över?', 'Hoppar du ibland över saker som du borde göra? Vilka?'])
gk(79, 'att-automatisera-med-loopar', 'Att automatisera med loopar', 'ループによる{自動化|じどうか}',
   'Lär dig förklara hur en loop låter datorn göra samma arbete många gånger, hur en räknare styr loopen och hur man hoppar över eller stoppar ett steg.',
   'ループでコンピューターに{同|おな}じ{作業|さぎょう}を{何度|なんど}もさせるしくみ、カウンターがループをどう{制御|せいぎょ}するか、そして{手順|てじゅん}をとばしたり{止|と}めたりする{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['programmering', 'teknik', 'datorer'])
