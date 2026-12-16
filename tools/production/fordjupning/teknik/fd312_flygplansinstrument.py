import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från flygfält till flyghöjd', [
 'Ett flygfält är ett område där flygplan kan starta och landa. Det är ofta mindre än en flygplats och har kanske bara en landningsbana. På ett litet fält kan banan vara av gräs, medan stora flygplatser har långa banor av asfalt.',
 'Innan ett plan kan lyfta måste det ta sig från sin plats till banan. Det kallas att taxa: planet rullar långsamt på sina hjul med hjälp av motorn, men lyfter inte. Efter landningen taxar planet tillbaka. Alla flygplan behöver dock inte en bana. Ett sjöflygplan startar och landar på vatten, och en helikopter kan lyfta rakt upp från en liten plats, till exempel taket på ett sjukhus.',
 'När planet är i luften läser piloten av instrumentpanelen. Där sitter mätarna som visar hur planet flyger. En av de viktigaste är höjdmätaren, som visar planets flyghöjd. Den mäter lufttrycket, som blir lägre ju högre upp man kommer. Därför måste piloten ställa in den efter dagens lufttryck före starten.',
 'Ett stort passagerarplan har ofta en flyghöjd på omkring tio kilometer, medan ett litet plan flyger mycket lägre. På en flygdag kan publiken se konstflygning, där piloter gör loopar och låter planet snurra runt. Då håller piloten noga koll på höjden, så att det alltid finns plats kvar till marken.',
 'Piloter övar mycket i en simulator. Det är en maskin där allt ser ut och känns som i ett riktigt plan, men där man står kvar på marken. Där kan man öva på svåra lägen, som en motor som stannar, utan att någon kommer till skada.'],
 [ch('q1', 'detail', 'Vad är landningsbanan ofta gjord av på ett litet flygfält?', ['Gräs', 'Asfalt', 'Sten', 'Sand'],
     'På ett litet fält kan banan vara av gräs, medan stora flygplatser har långa banor av asfalt.', '{小|ちい}さな{飛行場|ひこうじょう}では、{滑走路|かっそうろ}が{草地|くさち}のことがあります。'),
  ch('q2', 'usage', 'Vad gör ett plan som taxar?', ['Rullar långsamt på marken', 'Landar på vatten', 'Flyger upp och ner', 'Står stilla i luften'],
     'Det kallas att taxa: planet rullar långsamt på sina hjul med hjälp av motorn, men lyfter inte.', '「taxa」とは、{飛行機|ひこうき}がエンジンの{力|ちから}で{地上|ちじょう}をゆっくり{走|はし}ることです。'),
  tf('q3', 'detail', 'Höjdmätaren mäter lufttrycket.', True,
     'Den mäter lufttrycket, som blir lägre ju högre upp man kommer.', '{高度計|こうどけい}は{気圧|きあつ}を{測|はか}ります。{気圧|きあつ}は{高|たか}いところほど{低|ひく}くなります。'),
  tf('q4', 'inference', 'Höjdmätaren visar alltid rätt höjd, vad piloten än gör.', False,
     'Därför måste piloten ställa in den efter dagens lufttryck före starten.', '{離陸前|りりくまえ}にその{日|ひ}の{気圧|きあつ}に{合|あ}わせて{設定|せってい}しないと、{正|ただ}しい{高度|こうど}を{示|しめ}しません。'),
  ch('q5', 'inference', 'Varför övar piloter svåra lägen i en simulator?', ['Ingen kommer till skada där', 'Det går fortare att flyga där', 'Det finns inga mätare där', 'Den lär ut konstflygning'],
     'Där kan man öva på svåra lägen, som en motor som stannar, utan att någon kommer till skada.', 'シミュレーターなら、{危|あぶ}ない{場面|ばめん}を{練習|れんしゅう}しても{誰|だれ}もけがをしないからです。')])
conv = ('Ni pratar om att flyga och om de olika sorters flygplan ni har sett.',
 ['Har du åkt helikopter eller sjöflygplan? Vill du göra det?', 'Vad tror du är svårast för en pilot: att starta, att flyga eller att landa?',
  'Skulle du våga prova en flygsimulator? Varför?', 'Vad tycker du om flygdagar med konstflygning?'])
fd(312, 'flygplansinstrument', 'Flygplansinstrument', '{航空機|こうくうき}の{計器|けいき}',
   'Lär dig förklara hur ett plan tar sig från flygfältet upp i luften och vad piloten läser av på instrumentpanelen.',
   '{飛行機|ひこうき}が{飛行場|ひこうじょう}からどのように{空|そら}へ{上|あ}がるか、そしてパイロットが{計器盤|けいきばん}で{何|なに}を{読|よ}み{取|と}るかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['flyg', 'teknik'])
