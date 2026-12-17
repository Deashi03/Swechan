import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.växtsaft.1', examples=[
  {'sv': 'Växtsaften från vissa giftväxter är farlig för huden.', 'ja': 'ある{種|しゅ}の{有毒植物|ゆうどくしょくぶつ}の{汁|しる}は{皮膚|ひふ}に{危険|きけん}です。'},
  {'sv': 'Tvätta bort växtsaften med tvål och vatten.', 'ja': '{植物|しょくぶつ}の{汁|しる}は、せっけんと{水|みず}で{洗|あら}い{流|なが}してください。'}])

reading = ('Titta, men smaka inte', [
 'Elin arbetar på en förskola, och i dag ska barnen ut i naturen. Först pratar hon med sin nya kollega Kenta. – Små barn stoppar allt i munnen, så vi måste känna igen giftväxterna, säger hon.',
 'I förskolans trädgård växer fingerborgsblommor och stormhatt. – Båda innehåller gift, säger Elin. Stormhatten är en av de mest giftiga växterna i Norden. Kenta känner igen den från Japan, men han visste inte att den fanns i Sverige.',
 'Vid sjön visar Elin en växt med vita blommor som ett paraply. – Det är odört. Man kan förväxla den med ätliga växter. Vid stranden klättrar besksöta med blanka röda bär, och i skogen växer tibast, som också har röda bär. – Röda bär lockar barn, så vi lär dem att aldrig äta bär utan att fråga.',
 'På vägen tillbaka ympar en äldre man ett äppelträd vid kolonilotterna. Han sätter en kvist från ett gammalt träd på ett ungt. – Äpplena får ni gärna smaka i höst, säger han.',
 'På förskolan tvättar alla händerna, eftersom växtsaften från vissa giftväxter kan irritera huden. Sedan går Elin och Kenta igenom vad man gör om ett barn har förtärt en giftig växt: ta bort det som är kvar i munnen, ge lite att dricka och ring efter råd. Om barnet mår illa eller kräks kan det vara en förgiftning.',
 ],
 [
  ch('q1', 'usage', 'Vad betyder det att ett barn har ”förtärt” en växt?', ['Barnet har ätit av den', 'Barnet har rört vid den', 'Barnet har plockat den', 'Barnet har luktat på den'],
     'Sedan går Elin och Kenta igenom vad man gör om ett barn har förtärt en giftig växt: ta bort det som är kvar i munnen, ge lite att dricka och ring efter råd.', '「förtära」は{口|くち}にする、{食|た}べるという{意味|いみ}です。だから{口|くち}に{残|のこ}っているものを{取|と}り{除|のぞ}きます。'),
  ch('q2', 'detail', 'Varför är odörten särskilt farlig?', ['Man kan förväxla den med ätliga växter', 'Den växer i alla trädgårdar', 'Den har vassa taggar', 'Den luktar mycket starkt'],
     'Man kan förväxla den med ätliga växter.', '{食|た}べられる{植物|しょくぶつ}と{間違|まちが}えやすいからです。'),
  ch('q3', 'detail', 'Vad gör mannen vid kolonilotterna?', ['Han ympar ett äppelträd', 'Han plockar giftiga bär', 'Han klipper gräset', 'Han vattnar blommorna'],
     'På vägen tillbaka ympar en äldre man ett äppelträd vid kolonilotterna.', '{市民農園|しみんのうえん}で、{年配|ねんぱい}の{男性|だんせい}がリンゴの{木|き}に{接|つ}ぎ{木|き}をしています。'),
  tf('q4', 'detail', 'Kenta visste redan att stormhatt fanns i Sverige.', False,
     'Kenta känner igen den från Japan, men han visste inte att den fanns i Sverige.', 'スウェーデンにもあることは{知|し}りませんでした。'),
  tf('q5', 'inference', 'Barnen på förskolan får lära sig att fråga innan de äter bär.', True,
     '… så vi lär dem att aldrig äta bär utan att fråga.', '{実|み}を{食|た}べる{前|まえ}にかならず{聞|き}くように{教|おし}えています。'),
 ])
conv = ('Ni pratar om giftiga växter och om vad man gör vid en förgiftning.',
 ['Vilka giftiga växter känner du till i Sverige eller i Japan?', 'Har du någon gång förväxlat en växt med en annan?', 'Vad skulle du göra om ett barn hade ätit av en okänd växt?', 'Tycker du att man ska ha giftiga växter i trädgårdar där barn leker?'])
fs = [{'text': 'Fingerborgsblomma, stormhatt, odört, tibast och besksöta är giftiga.', 'source': 'Giftinformationscentralen, växtlistan', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Stormhatten är en av de giftigaste växterna i Norden.', 'source': 'Giftinformationscentralen, ”Stormhatt”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Har någon ätit av en giftig växt: ta bort det som är kvar i munnen, ge lite att dricka och ring Giftinformationscentralen för råd.', 'source': 'Giftinformationscentralen; 1177 Vårdguiden', 'checked': '2026-12-02', 'recheck': 'årligen'}]
v4(189, 'giftiga-vaxter', 'Giftiga växter', '{有毒植物|ゆうどくしょくぶつ}',
   'Lär dig känna igen vanliga giftiga växter i Sverige, vad som gör dem farliga och vad man gör om någon har ätit av en giftig växt.',
   'スウェーデンによくある{有毒植物|ゆうどくしょくぶつ}の{見分|みわ}け{方|かた}と{危険|きけん}な{理由|りゆう}、そして{有毒植物|ゆうどくしょくぶつ}を{口|くち}にしてしまったときにすべきことを{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'växter', 'säkerhet'], factSources=fs)
