import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.myr.1', defSv='Ett stort, öppet och blött område där marken är mjuk och består av gamla växter som inte har brutits ner.',
 defJa='{地面|じめん}がやわらかく、{分解|ぶんかい}されなかった{古|ふる}い{植物|しょくぶつ}が{積|つ}もってできている、{広|ひろ}くて{開|ひら}けた{湿|しめ}った{土地|とち}。')
reading = ('Liv där ingen tror att det går', [
 'Mikroorganismer finns nästan överallt på jorden, också på ställen där andra organismer inte kan leva. Ett exempel är en saltsjö i öknen. Där är salthalten ibland tio gånger högre än i havet, men vissa arkéer trivs ändå. De kan till och med färga vattnet rosa.',
 'Ett annat exempel är djuphavet. Flera tusen meter under ytan är det helt mörkt och mycket kallt. Ändå lever där bakterier och arkéer, särskilt runt heta källor på botten. De får sin energi från ämnen i vattnet och inte från solen.',
 'Man behöver inte resa långt för att hitta sådana miljöer. På botten av en myr är leran syrefri, eftersom vattnet stänger ute luften. Där lever arkéer som gör metan. Samma sak händer i magen hos idisslare, som kor och får. Den första och största delen av deras mage heter våm. I våmmen bryter bakterier, svampar och arkéer ner gräset, och kon rapar ut metan.',
 'I biologin är en svamp inte bara det man plockar i skogen. Svamparna är en egen stor grupp av liv, och många av dem är så små att man bara kan se dem i mikroskop. En jästsvamp består till exempel av en enda cell. Den äter socker och gör koldioxid och alkohol.',
 'Det har människor utnyttjat i tusentals år. I en surdeg lever vilda jästsvampar tillsammans med mjölksyrabakterier. Jästsvamparna gör koldioxid, som får degen att växa, och bakterierna ger brödet den lite sura smaken. Den som bakar med surdeg måste mata den med nytt mjöl och vatten, så att organismerna i den hålls vid liv.'],
 [ch('q1', 'detail', 'Hur hög kan salthalten vara i en saltsjö i öknen?', ['Tio gånger högre än i havet', 'Lika hög som i havet', 'Lägre än i havet', 'Hälften så hög som i havet'],
     'Där är salthalten ibland tio gånger högre än i havet, men vissa arkéer trivs ändå.', '{塩湖|えんこ}の{塩分濃度|えんぶんのうど}は、{海|うみ}の10{倍|ばい}になることがあります。'),
  tf('q2', 'inference', 'Organismerna i djuphavet får sin energi från solljus.', False,
     'De får sin energi från ämnen i vattnet och inte från solen.', '{深海|しんかい}の{生物|せいぶつ}は、{太陽|たいよう}ではなく{水|みず}の{中|なか}の{物質|ぶっしつ}からエネルギーを{得|え}ています。'),
  ch('q3', 'usage', 'Varför är leran på botten av en myr syrefri?', ['Vattnet stänger ute luften', 'Arkéerna äter syret', 'Det är för kallt', 'Det finns för mycket salt'],
     'På botten av en myr är leran syrefri, eftersom vattnet stänger ute luften.', '{水|みず}が{空気|くうき}を{遮|さえぎ}るので、{湿原|しつげん}の{底|そこ}の{泥|どろ}には{酸素|さんそ}がありません。'),
  ch('q4', 'detail', 'Vad heter den första och största delen av magen hos idisslare?', ['Våm', 'Myr', 'Surdeg', 'Tarm'],
     'Den första och största delen av deras mage heter våm.', '{反芻動物|はんすうどうぶつ}の{胃|い}の{最初|さいしょ}のいちばん{大|おお}きな{部分|ぶぶん}は「våm（{第一胃|だいいちい}）」です。'),
  tf('q5', 'detail', 'Det är jästsvamparna som får en surdeg att växa.', True,
     'Jästsvamparna gör koldioxid, som får degen att växa, och bakterierna ger brödet den lite sura smaken.', '{酵母菌|こうぼきん}が{二酸化炭素|にさんかたんそ}を{作|つく}り、それで{生地|きじ}がふくらみます。')])
conv = ('Ni pratar om små organismer i naturen och i köket.',
 ['Har du bakat bröd med surdeg eller med jäst? Hur gick det?', 'Vilken japansk mat görs med hjälp av svampar, till exempel koji?',
  'Vilket ställe på jorden tycker du verkar svårast att leva på?', 'Har du varit på en myr eller vid en saltsjö? Hur såg det ut där?'])
fd(249, 'mikroliv-fran-djuphav-till-surdeg', 'Mikroliv från djuphav till surdeg', '{深海|しんかい}からサワー{種|だね}までの{微生物|びせいぶつ}',
   'Lär dig beskriva miljöer där små organismer kan leva, från salta sjöar till magen hos en ko, och förklara hur svampar används när man bakar.',
   '{塩|しお}の{多|おお}い{湖|みずうみ}から{牛|うし}の{胃|い}まで、{小|ちい}さな{生物|せいぶつ}がすめる{環境|かんきょう}を{説明|せつめい}し、パンを{焼|や}くときに{菌類|きんるい}がどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'mikroorganismer'])
