import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.and.1', defSv='En vild fågel med korta ben som simmar i sjöar, dammar och vid havet.',
    defJa='{池|いけ}や{湖|みずうみ}、{海辺|うみべ}で{泳|およ}ぐ、{脚|あし}の{短|みじか}い{野生|やせい}の{鳥|とり}。')
fix('s.skrake.1', defSv='En and som är mycket bra på att dyka och fånga fisk. Hanen är vit och svart med mörkgrönt huvud.',
    defJa='{潜|もぐ}って{魚|さかな}を{捕|と}るのがとてもうまいカモ。オスは{白|しろ}と{黒|くろ}で、{頭|あたま}が{濃|こ}い{緑色|みどりいろ}。')
fix('s.knölsvan.1', defSv='En svan som ofta simmar med halsen böjd. Den är orange och svart längst fram på huvudet.',
    defJa='よく{首|くび}を{曲|ま}げて{泳|およ}ぐハクチョウ。{頭|あたま}のいちばん{前|まえ}がオレンジ{色|いろ}と{黒|くろ}。')
fix('s.sångsvan.1', defSv='En svan som håller halsen rak och är gul och svart längst fram på huvudet. Den låter högt och vackert.',
    defJa='{首|くび}をまっすぐ{伸|の}ばしていて、{頭|あたま}のいちばん{前|まえ}が{黄色|きいろ}と{黒|くろ}のハクチョウ。{大|おお}きく{美|うつく}しい{声|こえ}で{鳴|な}く。')

reading = ('Fåglar vid havet i Halland', [
 'Det är maj, och Emma tar med sin japanska vän Yuki till en plats vid havet i Halland. – Här kan man se många av de sjöfåglar vi har i Sverige, säger Emma.',
 'Nära stranden simmar flera sorters änder, bland annat några gräsänder. – Gräsanden är den vanligaste anden i Sverige, berättar Emma. Hanarna har grönt huvud och en vit ring runt halsen.',
 'Längre ut ligger en grupp ejdrar. En knipa dyker och kommer upp igen en bit bort. Sedan dyker en skrake och kommer upp med en fisk. – Den är snabbare än jag, skrattar Yuki.',
 'På vägen hem går de förbi en liten sjö. Där simmar två knölsvanar med böjda halsar. Lite längre bort står en sångsvan med rak hals och ropar högt.',
 '– Sångsvanen känner jag igen, säger Yuki. Många sångsvanar flyger till Japan på vintern. Hemma kallar vi den för ”den stora svanen”.',
 ], [
  ch('q1', 'detail', 'Vilken and är vanligast i Sverige?', ['Gräsanden', 'Ejdern', 'Knipan', 'Skraken'],
     '– Gräsanden är den vanligaste anden i Sverige, berättar Emma.', 'スウェーデンでいちばん{多|おお}いカモはマガモです。'),
  tf('q2', 'detail', 'Skraken kommer upp ur vattnet med en fisk.', True,
     'Sedan dyker en skrake och kommer upp med en fisk.', 'アイサは{潜|もぐ}って、{魚|さかな}をくわえて{上|あ}がってきます。'),
  ch('q3', 'usage', 'Hur kan man se skillnad på en knölsvan och en sångsvan?', ['Knölsvanen har ofta böjd hals, sångsvanen rak.', 'Knölsvanen är svart, sångsvanen vit.', 'Sångsvanen kan inte simma.', 'Knölsvanen är mycket mindre.'],
     'Där simmar två knölsvanar med böjda halsar.', 'コブハクチョウは{首|くび}を{曲|ま}げていて、オオハクチョウは{首|くび}をまっすぐにしています。'),
  tf('q4', 'inference', 'Yuki har sett sångsvanar förut.', True,
     '– Sångsvanen känner jag igen, säger Yuki.', 'ユキは{日本|にほん}でオオハクチョウを{見|み}たことがあるので、{知|し}っています。'),
  ch('q5', 'usage', 'Vad betyder det att en knipa dyker?', ['Den simmar ner under vattnet.', 'Den flyger högt upp.', 'Den sover på en sten.', 'Den äter gräs.'],
     'En knipa dyker och kommer upp igen en bit bort.', '「dyka」は{水|みず}の{中|なか}に{潜|もぐ}ることです。'),
 ])
conv = ('Ni pratar om fåglar som lever vid sjöar och hav.',
 ['Vilka sjöfåglar har du sett i Sverige?', 'Matar du änder eller svanar ibland?', 'Vilka fåglar finns vid sjöar och hav i Japan?', 'Vilken fågel tycker du är vackrast? Varför?'])
v2(149, 'sjofaglar', 'Sjöfåglar', '{水鳥|みずどり}',
   'Lär dig känna igen och berätta om vanliga änder och svanar vid sjöar och hav i Sverige, och hur man ser skillnad på dem.',
   'スウェーデンの{湖|みずうみ}や{海|うみ}でよく{見|み}かけるカモやハクチョウを{見分|みわ}け、その{違|ちが}いについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'fåglar'],
   factSources=[('Gräsanden är Sveriges vanligaste and.', 'Nationalencyklopedin, ”gräsand”', 'aldrig'),
                ('Sångsvanar övervintrar bland annat i Japan.', 'Nationalencyklopedin, ”sångsvan”', 'aldrig')])
