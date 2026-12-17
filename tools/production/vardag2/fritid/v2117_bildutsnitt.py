import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tredjedelsregel.1', examples=[
    {'sv': 'Enligt tredjedelsregeln ska linjen mellan himmel och hav inte gå mitt i bilden.', 'ja': '{三分割法|さんぶんかつほう}では、{空|そら}と{海|うみ}の{境目|さかいめ}の{線|せん}を{写真|しゃしん}の{真|ま}ん{中|なか}に{置|お}かないようにします。'},
    {'sv': 'Hon bröt medvetet mot tredjedelsregeln och lade ansiktet mitt i bilden.', 'ja': '{彼女|かのじょ}はわざと{三分割法|さんぶんかつほう}を{破|やぶ}り、{顔|かお}を{写真|しゃしん}の{真|ま}ん{中|なか}に{置|お}きました。'}])
fix('s.inramning.3', examples=[{'sv': 'Den gamla kyrkan blev en vacker inramning till bröllopet.', 'ja': '{古|ふる}い{教会|きょうかい}が、{結婚式|けっこんしき}の{美|うつく}しい{舞台|ぶたい}になりました。'}])

reading = ('Min stad', [
 'Hiroshi är med i en fotoklubb i Malmö. Den här månaden ska alla i klubben visa sina bästa bilder, och temat är ”Min stad”. Hiroshi har tagit många bilder, men han är inte nöjd. – Mina bilder blir så tråkiga, säger han till Karin, som leder klubben.',
 'Karin tittar på bilderna. – Du centrerar alltid motivet. Prova tredjedelsregeln i stället: lägg det viktigaste en bit från mitten. Och låt inte linjen mellan himmel och hav gå mitt i bilden.',
 'Hon pratar också om bildutsnitt. – Fråga dig själv vad som ska vara med. En översiktsbild av torget visar hela platsen. En helbild visar en person från huvudet till fötterna. En närbild av en hand eller en liten detalj kan säga mer än tusen ord.',
 'Hiroshi går ut igen. Han tar en bild av ett högt hus på höjden, så att hela huset kommer med. Han fotograferar en musiker på gatan underifrån, så att hon ser stor och stark ut, och en marknad ovanifrån från en bro. Genom en gammal port får han en fin inramning av en cyklist.',
 'Hemma provar han olika format. Bilden av havet blir bäst på bredden, men bilden av porten blir finast kvadratisk. Till sist väljer han tre bilder som han ska visa för klubben.',
 ], [
  ch('q1', 'detail', 'Vad är temat den här månaden?', ['Min stad', 'Naturen', 'Familjen', 'Havet'],
     'Den här månaden ska alla i klubben visa sina bästa bilder, och temat är ”Min stad”.', '{今月|こんげつ}のテーマは「{私|わたし}の{町|まち}」です。'),
  ch('q2', 'detail', 'Vad gör Hiroshi alltid enligt Karin?', ['Han centrerar motivet', 'Han tar för få bilder', 'Han tar bilderna på höjden', 'Han använder blixt'],
     '– Du centrerar alltid motivet.', 'カリンによると、ヒロシはいつも{被写体|ひしゃたい}を{真|ま}ん{中|なか}に{置|お}いています。'),
  ch('q3', 'usage', 'Vad visar en helbild?', ['En person från huvudet till fötterna', 'Bara ett ansikte', 'En hel stad', 'En liten detalj'],
     'En helbild visar en person från huvudet till fötterna.', '{全身|ぜんしん}{写真|しゃしん}は、{人|ひと}を{頭|あたま}から{足|あし}まで{写|うつ}します。'),
  tf('q4', 'detail', 'Hiroshi fotograferar musikern ovanifrån.', False,
     'Han fotograferar en musiker på gatan underifrån, så att hon ser stor och stark ut, och en marknad ovanifrån från en bro.', 'ミュージシャンは{下|した}から、{市場|いちば}は{橋|はし}の{上|うえ}から{撮|と}ります。'),
  tf('q5', 'inference', 'Hiroshi tycker att olika bilder passar i olika format.', True,
     'Bilden av havet blir bäst på bredden, men bilden av porten blir finast kvadratisk.', '{海|うみ}の{写真|しゃしん}は{横長|よこなが}が、{門|もん}の{写真|しゃしん}は{正方形|せいほうけい}がいちばんいいです。'),
 ])
conv = ('Ni pratar om att fotografera med kamera eller mobil.',
 ['Vad tycker du om att fotografera?', 'Tar du oftast bilder på höjden eller på bredden?', 'Vilket motiv i din stad skulle du välja?', 'Tänker du på tredjedelsregeln när du tar bilder?'])
v2(117, 'bildutsnitt', 'Bildutsnitt', '{写真|しゃしん}のフレーミング',
   'Lär dig prata om hur man väljer vad som ska vara med på en bild och ge och ta emot råd om att fotografera.',
   '{写真|しゃしん}に{何|なに}を{入|い}れるかの{選|えら}び{方|かた}について{話|はな}し、{撮影|さつえい}のアドバイスをしたり{受|う}けたりできるようになります。',
   'B1', reading, conv, tags=['fritid', 'foto'])
