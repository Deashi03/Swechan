import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Berg som byggs upp och nöts ner', [
 'Jordskorpan består av stora plattor som rör sig långsamt. När två plattor kolliderar, trycks skorpan ihop och pressas uppåt. Det kallas bergskedjebildning. Det tar många miljoner år, men till slut kan det bli berg som är flera tusen meter höga, som Himalaya och Alperna.',
 'När skikt av sten trycks ihop från två sidor, blir de böjda. Man kan jämföra med en duk på ett bord: om man skjuter den från båda hållen, skrynklar den ihop sig i veck. Inom geologin kallas det veckning, och berg som har bildats på det sättet kallas veckberg.',
 'Samtidigt som bergen växer, börjar de brytas ner. Sten som ligger i regn, sol, vind och is vittrar och går sönder i små bitar. Vatten, is och vind för sedan bort bitarna. Det kallas erosion. Därför är gamla bergskedjor, som fjällen i Sverige, mycket lägre än unga.',
 'Floder är viktiga för erosionen. En stark ström kan ta med sig sand och sten och föra den nedströms, mot havet. På slätten slingrar sig floden ofta i stora bågar. Ibland tar floden en kortare väg, och en båge blir kvar som en egen sjö. En sådan sjö kallas korvsjö, eftersom den ser ut som en korv.',
 'I skogarna i Sverige finns också många små sjöar, som kallas tjärnar. En tjärn har ofta mörkt vatten och kan ha bildats när inlandsisen smälte. Både korvsjön och tjärnen visar att landskapet hela tiden förändras.'],
 [ch('q1', 'detail', 'Vad händer när två plattor kolliderar?', ['Skorpan trycks ihop och pressas uppåt', 'Skorpan smälter', 'Det blir en ny sjö', 'Plattorna försvinner'],
     'När två plattor kolliderar, trycks skorpan ihop och pressas uppåt.', '2{枚|まい}のプレートがぶつかると、{地殻|ちかく}が{押|お}しつけられて{上|うえ}に{持|も}ち{上|あ}がります。'),
  ch('q2', 'usage', 'Vilket ord används om berg som har bildats av böjda skikt?', ['Veckberg', 'Korvsjö', 'Tjärn', 'Erosion'],
     'Inom geologin kallas det veckning, och berg som har bildats på det sättet kallas veckberg.', '{地層|ちそう}が{曲|ま}がってできた{山|やま}は「veckberg（{褶曲山脈|しゅうきょくさんみゃく}）」と{呼|よ}ばれます。'),
  tf('q3', 'inference', 'Fjällen i Sverige är en ung bergskedja.', False,
     'Därför är gamla bergskedjor, som fjällen i Sverige, mycket lägre än unga.', 'スウェーデンの{山地|さんち}は{古|ふる}い{山脈|さんみゃく}なので、{若|わか}い{山脈|さんみゃく}よりずっと{低|ひく}いです。'),
  tf('q4', 'detail', 'En korvsjö har en gång varit en del av en flod.', True,
     'Ibland tar floden en kortare väg, och en båge blir kvar som en egen sjö.', '{川|かわ}が{近道|ちかみち}を{通|とお}るようになると、{曲|ま}がった{部分|ぶぶん}が{一|ひと}つの{湖|みずうみ}として{残|のこ}ります。'),
  ch('q5', 'detail', 'Vart för en stark ström sand och sten?', ['Nedströms, mot havet', 'Upp i bergen', 'Till tjärnarna i skogen', 'Ner i jordskorpan'],
     'En stark ström kan ta med sig sand och sten och föra den nedströms, mot havet.', '{強|つよ}い{流|なが}れは{砂|すな}や{石|いし}を{運|はこ}び、{下流|かりゅう}の{海|うみ}のほうへ{流|なが}します。')])
conv = ('Ni pratar om berg, floder och sjöar som ni har sett.',
 ['Vilka berg i Japan har bildats på samma sätt som Alperna?', 'Har du sett en korvsjö eller en tjärn? Hur såg den ut?',
  'Varför tror du att erosionen går snabbare i vissa länder?', 'Vilket landskap i Sverige skulle du helst vilja besöka?'])
fd(471, 'berg-som-byggs-upp-och-nots-ner', 'Bergskedjebildning', '{造山運動|ぞうざんうんどう}',
   'Lär dig förklara hur bergskedjor bildas när jordskorpan trycks ihop, och hur vatten, is och vind sedan nöter ner bergen och formar floder och sjöar.',
   '{地殻|ちかく}が{押|お}し{縮|ちぢ}められて{山脈|さんみゃく}ができるしくみと、そのあと{水|みず}や{氷|こおり}や{風|かぜ}が{山|やま}を{削|けず}り、{川|かわ}や{湖|みずうみ}をつくるしくみを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geologi', 'landskap'])
