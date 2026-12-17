import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kajman.1', defSv='Ett djur som liknar en liten krokodil och lever i floder i Sydamerika.',
    defJa='{小|ちい}さなワニに{似|に}た{動物|どうぶつ}で、{南|みなみ}アメリカの{川|かわ}にすむ。',
    explanation={'sv': 'Kajmaner hör till samma grupp som krokodilerna, men de flesta kajmaner är mindre. De lever i floder och sjöar i Sydamerika och äter fisk, fåglar och mindre djur. Den största kajmanen kan ändå bli flera meter lång.',
                 'ja': 'カイマンはクロコダイルと{同|おな}じグループに{属|ぞく}しますが、ほとんどのカイマンはもっと{小|ちい}さいです。{南|みなみ}アメリカの{川|かわ}や{湖|みずうみ}にすみ、{魚|さかな}や{鳥|とり}、{小|ちい}さな{動物|どうぶつ}を{食|た}べます。それでも、いちばん{大|おお}きなカイマンは{数|すう}メートルにもなります。'})
fix('s.krokodildjur.1', defSv='Den grupp av stora kräldjur som krokodiler, kajmaner och gavialer hör till.',
    defJa='クロコダイル、カイマン、ガビアルなどが{属|ぞく}する、{大|おお}きな{爬虫類|はちゅうるい}のグループ。',
    explanation={'sv': 'Krokodildjur är ett gemensamt namn för krokodiler, kajmaner, gavialer och några andra liknande djur. Alla är stora kräldjur som lever i och vid vatten i varma länder. De har lång nos, starka käkar, hård hud på ryggen och en kraftig svans som de simmar med.',
                 'ja': '「krokodildjur」は、クロコダイル、カイマン、ガビアルなど、よく{似|に}た{動物|どうぶつ}をまとめた{呼|よ}び{名|な}です。どれも{暖|あたた}かい{国|くに}の{水|みず}の{中|なか}や{水辺|みずべ}にすむ{大|おお}きな{爬虫類|はちゅうるい}です。{長|なが}い{鼻先|はなさき}、{強|つよ}いあご、{背中|せなか}の{硬|かた}い{皮|かわ}、そして{泳|およ}ぐときに{使|つか}う{太|ふと}いしっぽをもっています。'})
reading = ('Ett naturprogram om krokodiler', [
 'Ida och hennes pappa Johan tittar på ett naturprogram om krokodildjur. Krokodiler, kajmaner och gavialer hör alla till den gruppen. De flesta lever i floder och sjöar i varma länder.',
 'Först visar programmet en krokodil i Afrika. Den ligger stilla i vattnet, och bara ögonen och nosen syns. – Den väntar på att ett djur ska komma och dricka, säger Johan. Krokodilens rygg är täckt av ett hårt pansar.',
 'Sedan kommer en kajman i Sydamerika. Den är mindre än krokodilen. En hona vaktar sitt bo på stranden, och ingen får komma nära. Efter det visar programmet en gavial i Indien. Den har en lång och smal nos och fångar fisk med den.',
 '– Finns det krokodiler i Sverige? frågar Ida. – Nej, det är för kallt här, säger Johan. Men vi har ormar. De kan ringla sig på en varm sten i solen. Och kopparödlan ser ut som en orm, men den är en benlös ödla.',
 'Till sist visar programmet havet. En blåval simmar förbi. – Den är världens största djur, säger Johan. Den är mycket större än alla krokodiler! Ida skrattar. Hon vill se programmet en gång till.'],
 [ch('q1', 'detail', 'Vad syns av krokodilen när den ligger i vattnet?', ['Bara ögonen och nosen', 'Hela kroppen', 'Bara svansen', 'Bara ryggen'],
     'Den ligger stilla i vattnet, och bara ögonen och nosen syns.', 'ワニは{水|みず}の{中|なか}でじっとしていて、{目|め}と{鼻先|はなさき}だけが{見|み}えます。'),
  tf('q2', 'detail', 'Kajmanen är större än krokodilen.', False,
     'Den är mindre än krokodilen.', 'カイマンはクロコダイルより{小|ちい}さいです。'),
  ch('q3', 'usage', 'Vad gör honan när hon vaktar sitt bo?', ['Hon stannar nära och ser till att ingen kommer fram.', 'Hon bygger ett nytt bo.', 'Hon lämnar boet en stund.', 'Hon letar efter mat i floden.'],
     'En hona vaktar sitt bo på stranden, och ingen får komma nära.', '「vakta」は、そばにいて{誰|だれ}も{近|ちか}づかないように{守|まも}ることです。'),
  tf('q4', 'inference', 'Det lever inga krokodiler i naturen i Sverige.', True,
     'Nej, det är för kallt här, säger Johan.', 'ヨハンによると、スウェーデンは{寒|さむ}すぎるのでワニはいません。'),
  ch('q5', 'inference', 'Varför är kopparödlan inte en orm?', ['Den är en ödla, fast den inte har några ben.', 'Den har fyra långa ben.', 'Den lever i havet.', 'Den är större än en orm.'],
     'Och kopparödlan ser ut som en orm, men den är en benlös ödla.', 'ヒメアシナシトカゲはヘビのように{見|み}えますが、{脚|あし}のないトカゲです。')])
conv = ('Ni pratar om djur som ni har sett i naturen, på zoo eller på tv.',
 ['Vilket djur skulle du helst vilja se i verkligheten?', 'Är du rädd för något djur? Vilket?',
  'Vilka djur kan man se i naturen i Japan som inte finns i Sverige?', 'Tittar du på naturprogram? Vad tycker du om dem?'])
v3(193, 'krokodildjur', 'Krokodiler, ormar och valar', 'ワニ、ヘビ、クジラ',
   'Lär dig berätta om krokodiler och några andra djur: hur de ser ut, var de lever och vad de gör, till exempel när du tittar på ett naturprogram.',
   'ワニやほかのいくつかの{動物|どうぶつ}について、{姿|すがた}、すむ{場所|ばしょ}、{行動|こうどう}を、たとえば{自然|しぜん}{番組|ばんぐみ}を{見|み}ながら{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'djur', 'natur'])
