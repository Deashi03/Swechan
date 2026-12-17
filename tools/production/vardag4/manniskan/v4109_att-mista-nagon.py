import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ett brev till mormor', [
 'Karin skriver ett brev till sin mormor, fast mormor dog i våras. Psykologen tycker att det kan hjälpa henne att bearbeta sorgen.',
 '”Kära mormor. Under ditt sista år började ditt minne svikta. Du glömde namn och ibland vilken dag det var. Vi förstod inte hur sjuk du var.”',
 '”När du dog var jag helt krossad. Jag hade mist min bästa vän. Det tog hårt på mamma också, som inte orkade gå till jobbet på flera veckor.”',
 '”Jag gick miste om vår sista resa till Gotland. Vi skulle åka i juni, men du kom aldrig hem från sjukhuset. Länge var jag bitter. Jag tyckte att det var orättvist.”',
 '”Jag försökte ringa dig den sista kvällen, men förgäves. Du sov redan. Nu vet jag att sorgearbetet tar tid, och att det är okej. Du var oersättlig för oss alla. Din Karin.”'],
 [ch('q1', 'detail', 'Varför skriver Karin brevet?', ['För att det kan hjälpa henne med sorgen.', 'För att mormor vill ha ett brev.', 'För att mamma har bett henne.', 'För att hon ska åka till Gotland.'],
     'Psykologen tycker att det kan hjälpa henne att bearbeta sorgen.', '{心理士|しんりし}は、{手紙|てがみ}を{書|か}くことが{悲|かな}しみを{整理|せいり}する{助|たす}けになると{考|かんが}えています。'),
  tf('q2', 'detail', 'Mormors minne blev sämre under hennes sista år.', True,
     'Under ditt sista år började ditt minne svikta.', '{最後|さいご}の{一年|いちねん}に、おばあさんの{記憶力|きおくりょく}は{衰|おとろ}え{始|はじ}めました。'),
  ch('q3', 'usage', 'Vad betyder ”Det tog hårt på mamma”?', ['Mamma blev mycket ledsen och trött.', 'Mamma blev arg på Karin.', 'Mamma arbetade mer än förut.', 'Mamma glömde mycket.'],
     'Det tog hårt på mamma också, som inte orkade gå till jobbet på flera veckor.', '「ta hårt på」はつらい{出来事|できごと}が{人|ひと}を{強|つよ}く{悲|かな}しませることです。お{母|かあ}さんは{何週間|なんしゅうかん}も{仕事|しごと}に{行|い}けませんでした。'),
  tf('q4', 'detail', 'Karin och mormor åkte till Gotland i juni.', False,
     'Vi skulle åka i juni, men du kom aldrig hem från sjukhuset.', '{六月|ろくがつ}に{行|い}く{予定|よてい}でしたが、おばあさんは{病院|びょういん}から{帰|かえ}れなかったので、{旅行|りょこう}はできませんでした。'),
  ch('q5', 'inference', 'Hur mår Karin när hon skriver brevet?', ['Hon har börjat förstå att sorg tar tid.', 'Hon är fortfarande mycket bitter.', 'Hon har glömt mormor.', 'Hon är glad att resan blev av.'],
     'Nu vet jag att sorgearbetet tar tid, och att det är okej.', 'カリンは、{悲|かな}しみを{乗|の}り{越|こ}えるには{時間|じかん}がかかり、それでいいのだと{分|わ}かり{始|はじ}めています。')])
conv = ('Ni pratar om sorg och om hur man kan ta hand om sig själv efter en förlust.',
 ['Vad kan man göra för att bearbeta en sorg?', 'Hur kan man hjälpa en vän som har mist någon?',
  'Finns det något du har gått miste om som du fortfarande tänker på?', 'Hur visar man sorg i Japan och i Sverige?'])
v4(109, 'att-mista-nagon', 'Att mista någon', '{大切|たいせつ}な{人|ひと}を{亡|な}くすこと',
   'Lär dig prata om sorg, besvikelse och förlust och förstå hur människor beskriver tiden efter att de har mist någon.',
   '{悲|かな}しみ、{失望|しつぼう}、{喪失|そうしつ}について{話|はな}し、{大切|たいせつ}な{人|ひと}を{亡|な}くした{後|あと}の{時間|じかん}を{人|ひと}がどう{表|あらわ}すかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'känslor', 'sorg'])
