import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.avgrund.1', explanation={
    'sv': 'En avgrund är något som är så djupt att man inte kan se botten, och som känns farligt. Ordet används också i bildlig betydelse: Landet stod vid avgrundens rand betyder att något mycket dåligt nästan hade hänt.',
    'ja': '「avgrund」は、{底|そこ}が{見|み}えないほど{深|ふか}く、{危|あぶ}ない{感|かん}じがする{所|ところ}です。たとえとしても{使|つか}われ、「Landet stod vid avgrundens rand（{国|くに}は{破滅|はめつ}の{淵|ふち}に{立|た}っていた）」は、とても{悪|わる}いことが{起|お}こる{寸前|すんぜん}だったという{意味|いみ}です。'})
fix('s.rauk.1', examples=[
    {'sv': 'När solen går ner ser raukarna ut som stora figurer.', 'ja': '{日|ひ}が{沈|しず}むころ、ラウクは{大|おお}きな{人|ひと}の{姿|すがた}のように{見|み}えます。'},
    {'sv': 'På Fårö står raukarna i långa rader längs stranden.', 'ja': 'フォーレー{島|とう}では、ラウクが{浜|はま}に{沿|そ}って{長|なが}く{並|なら}んでいます。'}],
    explanation={
    'sv': 'En rauk är en hög pelare av sten vid havet. Vågorna har under tusentals år ätit bort stenen runt omkring, och kvar står höga pelare med konstiga former. Raukar är kända från Gotland och Fårö.',
    'ja': '「rauk（ラウク）」は{海辺|うみべ}に{立|た}つ{高|たか}い{石|いし}の{柱|はしら}です。{何千年|なんぜんねん}もの{間|あいだ}に{波|なみ}がまわりの{岩|いわ}を{削|けず}り、{不思議|ふしぎ}な{形|かたち}の{高|たか}い{柱|はしら}だけが{残|のこ}りました。ゴットランド{島|とう}やフォーレー{島|とう}のものが{有名|ゆうめい}です。'})
reading = ('En resa längs kusten', [
 'Lena och Jonas är ett par från Stockholm. I somras körde de längs Västkusten, från Skåne i söder till Bohuslän i norr. Kusten ändrar sig hela tiden: ibland går en liten vik in i landet, ibland en stor och öppen bukt.',
 'I Halland är stranden ofta lång och platt, med fin sand. Lena gick i strandkanten och kände det kalla vattnet mot fötterna, medan Jonas läste en bok i solen.',
 'På Kullaberg i Skåne var det helt annorlunda. Där går en hög bergvägg rakt ner i havet. Lena och Jonas gick på en smal väg nära stupet. – Gå inte för nära kanten! sa Lena. Jonas tittade ner. – Det ser ut som en avgrund, sa han. Nere vid vattnet var det skuggigt och svalt.',
 'Längre norrut, i Bohuslän, är kusten klippig. Där finns nästan ingen sand. Lena och Jonas låg på en varm, slät häll och lyssnade på vågorna.',
 'Hemma igen pratade de om nästa resa. – Jag vill se raukarna på Gotland, sa Jonas. Det är höga pelare av sten som havet har format. – Då åker vi dit nästa sommar, sa Lena.'],
 [ch('q1', 'detail', 'Hur är stranden ofta i Halland?', ['Lång och platt, med fin sand', 'Klippig, med släta hällar', 'Brant, med en hög bergvägg', 'Smal och full av stenar'],
     'I Halland är stranden ofta lång och platt, med fin sand.', 'ハッランドの{浜|はま}は{長|なが}くて{平|たい}らで、{細|こま}かい{砂|すな}があることが{多|おお}いです。'),
  ch('q2', 'inference', 'Varför sa Lena att Jonas inte skulle gå för nära kanten?', ['Marken gick rakt ner, så han kunde falla', 'Det var för varmt i solen', 'Vattnet var för kallt', 'Det fanns för mycket sand'],
     'Lena och Jonas gick på en smal väg nära stupet.', '{二人|ふたり}は{崖|がけ}の{近|ちか}くの{細|ほそ}い{道|みち}を{歩|ある}いていたので、{落|お}ちる{危険|きけん}がありました。'),
  ch('q3', 'usage', 'Vad är en häll?', ['En stor, slät och platt yta av berg', 'En hög pelare av sten', 'En stor del av havet', 'Ett djupt hål i marken'],
     'Lena och Jonas låg på en varm, slät häll och lyssnade på vågorna.', '{平|たい}らでなめらかな{岩|いわ}の{面|めん}です。'),
  tf('q4', 'detail', 'I Bohuslän finns det mycket sand.', False,
     'Där finns nästan ingen sand.', 'ブーヒュースレーンの{海岸|かいがん}は{岩|いわ}が{多|おお}く、{砂|すな}はほとんどありません。'),
  tf('q5', 'inference', 'Jonas har redan sett raukarna på Gotland.', False,
     '– Jag vill se raukarna på Gotland, sa Jonas.', 'まだ{見|み}たことがないので、{見|み}たいと{言|い}っています。')])
conv = ('Ni pratar om kuster, stränder och klippor.',
 ['Tycker du mest om sandstränder eller klippor?', 'Hur ser kusten ut där du kommer ifrån?',
  'Har du stått nära ett stup? Hur kändes det?', 'Vilken kust i världen skulle du vilja resa längs?'])
vd(170, 'kuster-och-klippor', 'Kuster och klippor', '{海岸|かいがん}と{崖|がけ}',
   'Lär dig beskriva hur kusten kan se ut, från långa sandstränder till branta klippor, och berätta om en resa längs Västkusten.',
   '{長|なが}い{砂浜|すなはま}から{険|けわ}しい{崖|がけ}まで、{海岸|かいがん}のさまざまな{姿|すがた}の{描写|びょうしゃ}のしかたを{学|まな}び、{西海岸|にしかいがん}に{沿|そ}った{旅|たび}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'landskap'],
   factSources=[
    {'text': 'Hallands kust har långa sandstränder; Bohusläns kust är klippig, med släta hällar av granit.', 'source': 'Nationalencyklopedin, ”Halland”, ”Bohuslän”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
    {'text': 'Kullaberg i nordvästra Skåne har branta klippor som går rakt ner i havet.', 'source': 'Nationalencyklopedin, ”Kullaberg”; Länsstyrelsen i Skåne, naturreservatet Kullaberg', 'checked': '2026-12-02', 'recheck': 'aldrig'},
    {'text': 'Raukar är pelare av kalksten som havets vågor har format; de är kända från Gotland och Fårö.', 'source': 'Nationalencyklopedin, ”rauk”; SGU', 'checked': '2026-12-02', 'recheck': 'aldrig'}])
