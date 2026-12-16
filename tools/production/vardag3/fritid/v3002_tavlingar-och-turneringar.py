import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.final.2', examples=[{'sv': 'Alla stod upp och klappade händerna efter finalen.', 'ja': 'フィナーレの{後|あと}、みんなが{立|た}ち{上|あ}がって{拍手|はくしゅ}しました。'}])
fix('s.prispall.1', defSv='Det som de tre bästa står på efter en tävling. Den har tre steg, och vinnaren står högst.',
    defJa='{大会|たいかい}の{後|あと}に{上位|じょうい}3{人|にん}が{立|た}つ{台|だい}。3{段|だん}になっていて、{優勝者|ゆうしょうしゃ}がいちばん{高|たか}い{所|ところ}に{立|た}つ。')

reading = ('Mias första turnering', [
 'I juli åker Mias lag till en stor turnering i Göteborg. Det är lagets första stora tävling. Lagen kommer från många länder, och alla deltagare bor på skolor i staden. Innan turneringen börjar lottar man vilka lag som ska spela mot varandra.',
 'Först spelas ett gruppspel. Mias lag möter tre andra lag i sin grupp. De två bästa i varje grupp kvalificerar sig för slutspelet. Där är det annorlunda: ett lag som förlorar en match åker ut direkt.',
 'Efter två segrar och en förlust kommer Mias lag tvåa i gruppen. I slutspelet vinner de en match till, men i nästa match får de åka ut mot ett lag från Danmark. Mia gråter lite, men Erik säger att hon har spelat bra.',
 'På söndagen går hela laget och tittar på finalen. Vinnaren blir ett lag från Norge. Efteråt står de tre bästa lagen på en prispall och får sina priser.',
 'På kvällen går Mia och Erik och tittar när Sveriges landslag spelar en match inför ett mästerskap. Tusentals människor sjunger och hejar. Erik följer också den svenska ligan på tv. – Det låter som när jag såg fotboll med morfar i Japan, säger Mia.',
 ], [
  ch('q1', 'detail', 'Vad gör man innan turneringen börjar?', ['Lottar vilka lag som möts', 'Väljer en ny tränare', 'Delar ut priser', 'Säljer lotter'],
     'Innan turneringen börjar lottar man vilka lag som ska spela mot varandra.', 'どのチームが{対戦|たいせん}するかをくじで{決|き}めます。'),
  ch('q2', 'usage', 'Vad betyder det att man åker ut i slutspelet?', ['Man får inte spela fler matcher', 'Man reser hem till landet', 'Man får gå till finalen', 'Man byter till en annan grupp'],
     'Där är det annorlunda: ett lag som förlorar en match åker ut direkt.', '{負|ま}けたらもう{試合|しあい}ができない、という{意味|いみ}です。'),
  ch('q3', 'detail', 'Vilket lag vinner turneringen?', ['Ett lag från Norge', 'Mias lag', 'Ett lag från Danmark', 'Sveriges landslag'],
     'Vinnaren blir ett lag från Norge.', 'ノルウェーのチームです。'),
  tf('q4', 'detail', 'Mias lag vann alla matcher i gruppspelet.', False,
     'Efter två segrar och en förlust kommer Mias lag tvåa i gruppen.', '2{勝|しょう}1{敗|ぱい}でした。'),
  tf('q5', 'inference', 'Stämningen på matchen påminner Mia om Japan.', True,
     '– Det låter som när jag såg fotboll med morfar i Japan, säger Mia.', '{日本|にほん}で{祖父|そふ}と{見|み}たサッカーを{思|おも}い{出|だ}しています。'),
 ])
conv = ('Ni pratar om tävlingar och turneringar som ni har varit med i eller tittat på.',
 ['Har du varit med i en turnering eller ett mästerskap? Hur gick det?', 'Är du supporter till något lag? Vilket, och varför?', 'Vilket tycker du är mest spännande: gruppspelet eller slutspelet?', 'Hur hejar man på matcher i Japan?'])
v3(2, 'tavlingar-och-turneringar', 'Tävlingar och turneringar', '{大会|たいかい}とトーナメント',
   'Hur tävlingar och turneringar går till, från lottning och gruppspel till slutspel och final, och hur man talar om resultat, vinnare och mästerskap. Du lär dig också att prata om landslag, ligor och att gå på match som supporter.',
   '{競技会|きょうぎかい}やトーナメントの{流|なが}れ、つまり{抽選|ちゅうせん}やグループリーグから{決勝|けっしょう}トーナメント、{決勝戦|けっしょうせん}までと、{結果|けっか}、{優勝者|ゆうしょうしゃ}、{選手権|せんしゅけん}について{話|はな}すしかたを{学|まな}びます。{代表|だいひょう}チームやリーグ、サポーターとして{試合|しあい}を{見|み}に{行|い}くことについても{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'tävling', 'fritid'])
