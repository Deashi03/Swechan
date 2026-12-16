import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Vilken människa vill du vara?', [
 'Utilitarismen säger att vi ska välja det som ger största möjliga lycka åt så många som möjligt. Jeremy Bentham ville till och med väga njutning mot lidande, nästan som i en räkning. Målet är att maximera lyckan i världen.',
 'Men många tycker att det är farligt att bara se på målet. Om ändamålet helgar medlen, kan man ju göra nästan vad som helst, bara resultatet blir bra. Därför finns det en annan väg i etiken.',
 'Dygdetiken kommer från filosofen Aristoteles, som levde i Grekland för mer än 2 300 år sedan. Den frågar inte i första hand vad man ska göra, utan vilken sorts människa man vill vara. En dygd är en god egenskap som man kan träna upp, ungefär som en idrottare tränar sin kropp. Den som gör modiga saker många gånger blir till slut modig.',
 'Enligt Aristoteles ligger dygden ofta mitt emellan två fel. Generositet ligger mellan att vara snål och att slösa bort allt man har. Måttlighet betyder att man inte äter, dricker eller köper för mycket, men inte heller för lite. Klokhet hjälper oss att se vad som är rätt i varje situation.',
 'Hur blir man då en god människa? Aristoteles menade att vi lär oss av en förebild, till exempel en rättrådig person som gör det som är rätt även när det kostar något. Karaktären formas varje dag, av allt vi gör.',
 ], [
 ch('q1', 'detail', 'Vad ville Bentham väga mot lidande?', ['Njutning', 'Klokhet', 'Generositet', 'Måttlighet'],
    'Jeremy Bentham ville till och med väga njutning mot lidande, nästan som i en räkning.',
    'ベンサムは{快楽|かいらく}と{苦|くる}しみを{比|くら}べようとしました。'),
 ch('q2', 'usage', 'Vad menar man med uttrycket ändamålet helgar medlen?', ['Att man får göra vad som helst om målet är gott', 'Att målet inte är viktigt', 'Att man alltid ska följa lagen', 'Att man ska ge bort allt man har'],
    'Om ändamålet helgar medlen, kan man ju göra nästan vad som helst, bara resultatet blir bra.',
    '「{目的|もくてき}は{手段|しゅだん}を{正当化|せいとうか}する」とは、{目的|もくてき}がよければ{何|なに}をしてもよい、という{意味|いみ}です。'),
 tf('q3', 'detail', 'Dygdetiken kommer från Aristoteles.', True,
    'Dygdetiken kommer från filosofen Aristoteles, som levde i Grekland för mer än 2 300 år sedan.',
    '{徳倫理学|とくりんりがく}はアリストテレスから{来|き}ています。'),
 ch('q4', 'inference', 'Är den som ger bort alla sina pengar generös enligt Aristoteles?', ['Nej, hon slösar', 'Ja, mycket generös', 'Ja, om hon är klok', 'Nej, hon är snål'],
    'Generositet ligger mellan att vara snål och att slösa bort allt man har.',
    'アリストテレスによれば、{気前|きまえ}のよさはけちと{浪費|ろうひ}の{間|あいだ}にあります。すべてを{与|あた}えるのは{浪費|ろうひ}です。'),
 tf('q5', 'inference', 'Enligt texten blir man en god människa genom att läsa en enda bok.', False,
    'Karaktären formas varje dag, av allt vi gör.',
    '{性格|せいかく}は、{毎日|まいにち}の{行|おこな}いによって{形|かたち}づくられます。'),
 ])
conv = ('Ni pratar om dygder och om vilken sorts människa ni vill vara.',
 ['Vilken dygd tycker du är viktigast?', 'Vem är en förebild för dig, och varför?',
  'Kan man träna upp mod och tålamod?', 'Finns det situationer där ändamålet helgar medlen?'])
fo(232, 'dygder-och-karaktar', 'Dygder och karaktär', '{徳|とく}と{人格|じんかく}',
   'Lär dig tala om dygdetiken och jämföra den med utilitarismen.',
   '{徳倫理学|とくりんりがく}について{話|はな}し、{功利主義|こうりしゅぎ}と{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['filosofi', 'etik'],
   factSources=[
    ('Aristoteles var en grekisk filosof (384–322 f.Kr.). I Nikomachiska etiken beskriver han dygden som en mitt mellan två ytterligheter, till exempel frikostighet mellan snålhet och slöseri. Dygder förvärvas genom vana och övning.', 'Nationalencyklopedin, uppslagsorden Aristoteles och dygdetik', 'aldrig'),
    ('Jeremy Bentham (1748–1832) formulerade principen om största möjliga lycka åt största möjliga antal och ville väga lust mot olust.', 'Nationalencyklopedin, uppslagsordet Bentham, Jeremy', 'aldrig')])
