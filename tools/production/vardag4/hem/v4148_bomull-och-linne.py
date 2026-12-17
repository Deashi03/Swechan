import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Från växt till tröja', [
 'Mia har ett skolarbete om kläder. Hon vill veta var hennes t-shirt kommer ifrån. Det står ”100 % bomull” på lappen.',
 'Bomull och linne är naturfibrer. Bomull kommer från en planta som växer i varma länder, till exempel Indien och Egypten. Bomullsfälten behöver mycket vatten och sol.',
 'Linne kommer från lin, en växt med blå blommor. ”Förr odlade man mycket lin i Sverige”, berättar farmor. Hon har en gammal linneduk från sin mormor.',
 'Av bomull kan man tillverka många olika tyger. Jeans är av denim som man färgar blå. Farfars byxor är av manchester, och Leos pyjamas är av flanell. T-shirts är ofta av trikå, och tygkassar av canvas.',
 'Bomull finns också i badrummet: Aiko använder bomullsvadd varje kväll.',
 'Mia och farmor går till en tygaffär. Mia köper några tygbitar av olika bomullstyger och sätter dem i sitt skolarbete.'],
 [ch('q1', 'detail', 'Vad står det på lappen i Mias t-shirt?', ['100 % bomull', '100 % linne', '100 % ull', 'Bomull och linne'],
     'Det står ”100 % bomull” på lappen.', 'Tシャツのタグには「{綿|めん}100%」と{書|か}いてあります。'),
  tf('q2', 'inference', 'Bomull växer bra i ett kallt land.', False,
     'Bomull kommer från en planta som växer i varma länder, till exempel Indien och Egypten.', '{綿|わた}はインドやエジプトのような{暖|あたた}かい{国|くに}で{育|そだ}つ{植物|しょくぶつ}からとれるので、{寒|さむ}い{国|くに}には{向|む}きません。'),
  tf('q3', 'detail', 'Linne kommer från en växt med blå blommor.', True,
     'Linne kommer från lin, en växt med blå blommor.', 'リネンは{亜麻|あま}からとれます。{亜麻|あま}は{青|あお}い{花|はな}が{咲|さ}く{植物|しょくぶつ}です。'),
  ch('q4', 'usage', 'Vad betyder det att bomull och linne är naturfibrer?', ['De kommer från växter.', 'De är gjorda av olja.', 'De är mycket dyra.', 'De är alltid blå.'],
     'Bomull och linne är naturfibrer.', '「naturfiber」は{植物|しょくぶつ}や{動物|どうぶつ}からとれる{天然繊維|てんねんせんい}です。{綿|めん}もリネンも{植物|しょくぶつ}からとれます。'),
  ch('q5', 'detail', 'Vad köper Mia i tygaffären?', ['Några tygbitar', 'En linneduk', 'En t-shirt', 'Bomullsvadd'],
     'Mia köper några tygbitar av olika bomullstyger och sätter dem i sitt skolarbete.', 'ミアはいろいろな{綿|めん}の{生地|きじ}の{布切|ぬのき}れを{何枚|なんまい}か{買|か}って、{宿題|しゅくだい}に{貼|は}ります。')])
conv = ('Ni pratar om bomull och linne: var materialen kommer ifrån, vilka kläder och saker som är gjorda av dem, och vad ni föredrar.',
 ['Vad står det på lappen i tröjan du har på dig nu?', 'Har du kläder av linne?', 'Varför tror du att bomull är så vanligt?', 'Vilket tyg tycker du bäst om?'])
v4(148, 'bomull-och-linne', 'Bomull och linne', '{綿|めん}とリネン',
   'Lär dig var bomull och linne kommer ifrån, hur de blir tyg och hur man pratar om vanliga bomullstyger.',
   '{綿|めん}とリネンがどこから{来|く}るのか、どのように{布|ぬの}になるのか、そしてよくある{綿|めん}の{生地|きじ}について{話|はな}す{方法|ほうほう}を{学|まな}びます。',
   'B1', reading, conv, tags=['kläder', 'material'], factSources=[{'text': 'Bomull odlas i varma länder, till exempel Indien och Egypten, och odlingen kräver mycket vatten. Lin har odlats i Sverige i mycket lång tid och användes förr till linne i hemmen.', 'source': 'Nationalencyklopedin (bomull, lin); Länsstyrelsen Skåne, ”Spånadslin – slitstark fiber redo för revansch” (2022)', 'checked': '2026-11-28', 'recheck': 'aldrig'}])
