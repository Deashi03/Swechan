import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En jobbig morgon', [
 'Det är måndag morgon hemma hos Ali och Sofia. Deras dotter Ida är tre år och mitt i trotsåldern. Hon är trotsig och vill inte ta på sig skorna. – Nej! skriker hon. Jag vill inte!',
 'Ali ger henne en lugn tillsägelse. – Ida, vi måste gå nu. Men hon blir bara argare. Hon kastar sig på golvet och får ett raseriutbrott. Hon har glömt sin snuttefilt, och utan den vill hon inte gå till förskolan.',
 'Ali vill inte skälla på henne. Han vet att det inte hjälper. Han skulle kunna muta henne med godis, men det vill han inte heller. Han sätter sig bredvid henne och väntar. Till slut hittar Sofia snuttefilten under soffan, och Ida blir lugn.',
 '– Hon är inte olydig, säger Sofia. Hon är tre år. Det är normalt. Alis mamma, som bor i Göteborg, tycker att de är för snälla. – Ni är curlingföräldrar, skrattar hon. Men Ali och Sofia vill uppfostra Ida med lugn och tydliga gränser.',
 'När Alis mamma var liten var aga vanligt i många länder. I Sverige är aga förbjuden sedan 1979. Sverige var det första landet i världen med en sådan lag.',
 ], [
  ch('q1', 'detail', 'Vad vill Ida inte göra?', ['Ta på sig skorna', 'Äta frukost', 'Sova', 'Leka med pappa'],
     'Hon är trotsig och vill inte ta på sig skorna.', 'イーダは{靴|くつ}をはきたくありません。'),
  ch('q2', 'detail', 'Varför vill Ida inte gå till förskolan?', ['Hon har glömt sin snuttefilt.', 'Hon är sjuk.', 'Hon vill ha godis.', 'Hon är rädd för fröken.'],
     'Hon har glömt sin snuttefilt, och utan den vill hon inte gå till förskolan.', '{安心毛布|あんしんもうふ}を{忘|わす}れたからです。'),
  tf('q3', 'usage', 'Ali mutar Ida med godis.', False,
     'Han skulle kunna muta henne med godis, men det vill han inte heller.', 'お{菓子|かし}でつることもできますが、アリはそうしたくありません。'),
  tf('q4', 'inference', 'Alis mamma tycker att Ali och Sofia hjälper Ida för mycket.', True,
     '– Ni är curlingföräldrar, skrattar hon.', '「curlingförälder」は{過保護|かほご}な{親|おや}のことなので、{甘|あま}すぎると{思|おも}っています。'),
  ch('q5', 'detail', 'Sedan när är aga förbjuden i Sverige?', ['Sedan 1979', 'Sedan 2020', 'Sedan 1950', 'Den är inte förbjuden'],
     'I Sverige är aga förbjuden sedan 1979.', 'スウェーデンでは1979{年|ねん}から{体罰|たいばつ}が{禁止|きんし}されています。'),
 ])
conv = ('Ni pratar om att uppfostra barn och sätta gränser.',
 ['Hur uppfostrades du när du var liten?', 'Vad gör man bäst när ett barn får ett raseriutbrott?', 'Vad tycker du om att muta barn med godis?', 'Hur ser man på uppfostran i Japan och i Sverige?'])
v3(201, 'uppfostran-och-granser', 'Uppfostran och gränser', 'しつけと{限度|げんど}',
   'Lär dig prata om hur man uppfostrar barn och sätter gränser, beskriva ett barn som är argt eller säger nej, och förstå hur man ser på uppfostran i Sverige.',
   '{子|こ}どものしつけや{限度|げんど}の{決|き}め{方|かた}について{話|はな}し、{怒|おこ}ったり「いや」と{言|い}ったりする{子|こ}どもを{表現|ひょうげん}し、スウェーデンでのしつけの{考|かんが}え{方|かた}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['familj', 'barn', 'uppfostran'],
   factSources=[('Sverige förbjöd aga 1979 och var det första landet i världen med ett sådant förbud.', 'Regeringen och Barnombudsmannen (agaförbudet 1979); Nationalencyklopedin', 'aldrig')])
