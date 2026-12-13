import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# andra betydelser: utan jordaxelns, årstiderna, affisch, doser
fix('s.lutning.1', examples=[{'sv': 'Taket har en stor lutning.', 'ja': '{屋根|やね}の{傾|かたむ}きが{大|おお}きいです。'}])
fix('s.grafiskt.2', defSv='När det gäller bilder, färger och former, till exempel i en bok eller på en skylt.',
    defJa='{本|ほん}や{看板|かんばん}などで、{絵|え}や{色|いろ}や{形|かたち}について{言|い}えば。',
    examples=[{'sv': 'Boken är grafiskt snygg men svår att läsa.', 'ja': 'その{本|ほん}はデザインはすてきですが、{読|よ}みにくいです。'}])
fix('s.intervall.1', defSv='Tiden mellan två saker som händer, till exempel mellan två gånger som man tar medicin.',
    examples=[{'sv': 'Ta medicinen med ett intervall på minst fyra timmar.', 'ja': '{少|すく}なくとも4{時間|じかん}の{間隔|かんかく}をあけて{薬|くすり}を{飲|の}んでください。'}])
reading = ('Lutning och skärningspunkt', [
 'Lutningen visar hur brant en linje är. Man går ett steg åt höger i x-led och ser hur många steg linjen går upp eller ner i y-led. Om linjen går upp tre steg i y-led för varje steg i x-led, är lutningen 3. I räta linjens ekvation är lutningen samma sak som k-värdet.',
 'En linje som går uppåt när man läser från vänster till höger är stigande. Den har en positiv lutning. En linje som går nedåt är fallande och har en negativ lutning. En vågrät linje har lutningen noll.',
 'Sara har ett sommarjobb i en affär. Hennes timlön är 150 kronor, alltså 150 kronor per timme. Om hon arbetar x timmar, får hon y = 150x kronor. Grafen är en stigande linje som går genom origo. Ali har ett annat jobb. Han får 300 kronor för att komma dit och sedan 100 kronor per timme: y = 100x + 300.',
 'När får de lika mycket? Man kan lösa uppgiften grafiskt. Då ritar man båda linjerna i samma koordinatsystem och letar upp skärningspunkten. Linjerna skär varandra i punkten (6, 900). Efter 6 timmar har båda alltså fått 900 kronor. I intervallet 0–6 timmar får Ali mest, men om de arbetar mer än 6 timmar får Sara mest.'],
 [ch('q1', 'inference', 'En linje går upp två steg i y-led för varje steg i x-led. Vilken lutning har den?', ['2', '1', '−2', '0'],
     'Om linjen går upp tre steg i y-led för varje steg i x-led, är lutningen 3.', 'x{方向|ほうこう}に1{進|すす}むごとにy{方向|ほうこう}に2{上|あ}がるので、{傾|かたむ}きは2です。'),
  tf('q2', 'detail', 'En fallande linje har en positiv lutning.', False,
     'En linje som går nedåt är fallande och har en negativ lutning.', '{右下|みぎさ}がりの{直線|ちょくせん}の{傾|かたむ}きは{負|ふ}です。'),
  ch('q3', 'detail', 'Hur mycket får Sara per timme?', ['150 kronor', '100 kronor', '300 kronor', '900 kronor'],
     'Hennes timlön är 150 kronor, alltså 150 kronor per timme.', 'サラの{時給|じきゅう}は150クローナです。'),
  ch('q4', 'inference', 'Vem får mest om båda arbetar 10 timmar?', ['Sara', 'Ali', 'De får lika mycket', 'Det går inte att veta'],
     'I intervallet 0–6 timmar får Ali mest, men om de arbetar mer än 6 timmar får Sara mest.', '10{時間|じかん}は6{時間|じかん}より{長|なが}いので、サラのほうが{多|おお}くもらえます（1 500クローナと1 300クローナ）。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Vi ritar två linjer och löser uppgiften …”', ['grafiskt', 'stigande', 'fallande', 'per'],
     'Man kan lösa uppgiften grafiskt.', 'グラフをかいて{解|と}くので「grafiskt（グラフで）」です。')])
conv = ('Ni pratar om lön och om hur man kan jämföra två jobb med grafer.',
 ['Har du haft ett jobb med timlön? Hur mycket fick man per timme?', 'Vilket jobb skulle du välja, Saras eller Alis? Varför?',
  'Vilka saker i vardagen är stigande eller fallande, till exempel priser?', 'Tycker du att det är lättare att lösa en uppgift grafiskt eller att räkna? Varför?'])
gk(233, 'lutning-och-skarning', 'Lutning och skärning', '{傾|かたむ}きと{交点|こうてん}',
   'Lär dig beskriva hur brant en linje är, skilja mellan stigande och fallande linjer och jämföra två samband genom att hitta var deras grafer möts.',
   '{直線|ちょくせん}の{傾|かたむ}きを{説明|せつめい}し、{右上|みぎあ}がりと{右下|みぎさ}がりの{直線|ちょくせん}を{区別|くべつ}し、2つのグラフが{交|まじ}わる{点|てん}を{見|み}つけて{関係|かんけい}を{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['matematik', 'funktioner'])
