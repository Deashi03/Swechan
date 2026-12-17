import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vattenmassa.1', examples=[
 {'sv': 'Vattenmassorna förstörde bron.', 'ja': '{大量|たいりょう}の{水|みず}が{橋|はし}を{壊|こわ}しました。'},
 {'sv': 'Efter regnet rann stora vattenmassor genom byn.', 'ja': '{雨|あめ}のあと、{大量|たいりょう}の{水|みず}が{村|むら}を{流|なが}れました。'}],
 explanation={'sv': 'Vattenmassor betyder mycket stora mängder vatten, till exempel vid en översvämning eller i en stor flod. Ordet används ofta i plural och visar att vattnet har stor kraft. Man kan säga att vattenmassorna tog med sig allt på vägen.',
  'ja': '「vattenmassa」は、{洪水|こうずい}や{大|おお}きな{川|かわ}のような、とても{大量|たいりょう}の{水|みず}のことです。よく{複数形|ふくすうけい}の「vattenmassor」で{使|つか}い、{水|みず}に{大|おお}きな{力|ちから}があることを{表|あらわ}します。「{大量|たいりょう}の{水|みず}がすべてを{押|お}し{流|なが}した」のように{言|い}います。'})
reading = ('När vatten och vind blir farliga', [
 'De flesta översvämningar i Sverige kommer på våren, när snön smälter, eller efter flera dagar med kraftigt regn. Då stiger vattennivån i sjöar och älvar. När vattnet står mycket högre än vanligt talar man om högvatten.',
 'Om vattnet fortsätter att stiga kan en å eller en älv svämma över. Vattnet rinner ut över kanten och kan översvämma åkrar, vägar och hus. Stora vattenmassor har mycket kraft och kan ta med sig bilar och förstöra broar.',
 'I städerna kan också ett kort men kraftigt skyfall ge problem. Asfalten släpper inte igenom vattnet, och efter en timme kan hela gator stå under vatten. Källare blir lätt översvämmade, och därför ska man inte förvara viktiga saker där.',
 'Ett annat farligt väder är tromber. I mitten av USA finns människor som kallas stormjägare. De kör efter kraftiga oväder för att filma tromber eller hjälpa forskare. Det är farligt, eftersom en tromb plötsligt kan ändra riktning.',
 'Vinden i en kraftig tromb kan slita loss tak och kasta bilar i luften. Om man hör en varning ska man ta skydd inne i ett hus, gärna i ett fönsterlöst rum mitt i huset eller i källaren. Där kan inget glas gå sönder. Man ska aldrig stanna i en bil, och man ska hålla sig borta från fönster tills ovädret har passerat.'],
 [ch('q1', 'detail', 'När kommer de flesta översvämningar i Sverige?', ['På våren när snön smälter eller efter mycket regn', 'Mitt i vintern', 'Bara på sommaren', 'När det blåser mycket'],
     'De flesta översvämningar i Sverige kommer på våren, när snön smälter, eller efter flera dagar med kraftigt regn.', 'スウェーデンの{洪水|こうずい}の{多|おお}くは、{春|はる}の{雪解|ゆきど}けのときか、{何日|なんにち}も{大雨|おおあめ}が{続|つづ}いたあとに{起|お}こります。'),
  ch('q2', 'usage', 'Vad betyder det att en å svämmar över?', ['Vattnet rinner ut över kanten', 'Vattnet blir kallare', 'Ån blir torr', 'Ån fryser till is'],
     'Vattnet rinner ut över kanten och kan översvämma åkrar, vägar och hus.', '「svämma över」は、{水|みず}が{縁|ふち}からあふれ{出|で}ることです。'),
  tf('q3', 'inference', 'Asfalt gör att regnvatten lätt försvinner ner i marken.', False,
     'Asfalten släpper inte igenom vattnet, och efter en timme kan hela gator stå under vatten.', 'アスファルトは{水|みず}を{通|とお}さないので、{通|とお}りがすぐ{冠水|かんすい}します。'),
  tf('q4', 'detail', 'Stormjägare kör efter oväder för att filma tromber.', True,
     'De kör efter kraftiga oväder för att filma tromber eller hjälpa forskare.', 'ストームチェイサーは{竜巻|たつまき}を{撮影|さつえい}したり{研究者|けんきゅうしゃ}を{助|たす}けたりするために{嵐|あらし}を{追|お}いかけます。'),
  ch('q5', 'inference', 'Varför är ett fönsterlöst rum bra vid en tromb?', ['Inget glas kan gå sönder där', 'Det är varmare där', 'Man kan se tromben därifrån', 'Det finns vatten där'],
     'Där kan inget glas gå sönder.', '{窓|まど}がないので、ガラスが{割|わ}れることがありません。')])
conv = ('Ni pratar om översvämningar, stormar och säkerhet.',
 ['Har du varit med om en översvämning eller ett kraftigt skyfall?', 'Vad skulle du ta med dig om du måste lämna ditt hem snabbt?',
  'Vad tycker du om stormjägare? Skulle du vilja följa med en gång?', 'Hur varnar man människor för tyfoner och översvämningar i Japan?'])
fd(447, 'oversvamningar-och-stormar', 'Översvämningar och stormar', '{洪水|こうずい}と{嵐|あらし}',
   'Lär dig beskriva hur översvämningar och tromber uppstår och vad man ska göra för att vara säker.',
   '{洪水|こうずい}や{竜巻|たつまき}がどのように{起|お}こるか、そして{安全|あんぜん}でいるために{何|なに}をすればよいかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'])
