import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Middag i det gamla radhuset', [
 'Lisa och Per har bott i sitt radhus i ett halvår. Huset är gammalt, och det syns. I golvet i hallen finns en stor skada, och kylskåpet har en buckla. Men trädgården har söderläge, och där är det sol hela dagen.',
 'På lördag ska de ha middag för åtta personer. Soffan är nött, så Lisa lägger en filt över den. Sedan hämtar Per extra stolar i förrådet, där de står staplade på varandra.',
 'En av stolarna är skadad: sitsen har ett stort hål. – Den får ingen sitta på i dag, säger Per och ställer tillbaka den.',
 'Lisa skriver placeringskort och lägger dem på bordet. Till efterrätt gör hon en kall kräm som hon häller i små glasburkar.',
 'När Per tar ut ugnsformen bränner han sig på handen. Han håller den länge under kallt vatten. – Det är bara en liten brännskada, säger han. Men nästa gång ska jag använda grytlappar.'],
 [ch('q1', 'detail', 'Vad har kylskåpet?', ['En buckla', 'Ett hål', 'Söderläge', 'En brännskada'],
     'I golvet i hallen finns en stor skada, och kylskåpet har en buckla.', '{冷蔵庫|れいぞうこ}にはへこみがあります。'),
  ch('q2', 'usage', 'Vad betyder det att trädgården har söderläge?', ['Den är vänd mot söder och får mycket sol.', 'Den är liten och mörk.', 'Den ligger bakom förrådet.', 'Den har många träd.'],
     'Men trädgården har söderläge, och där är det sol hela dagen.', '「söderläge」は{南向|みなみむ}きで、{日|ひ}がよく{当|あ}たるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Extra stolarna står staplade i förrådet.', True,
     'Sedan hämtar Per extra stolar i förrådet, där de står staplade på varandra.', '{予備|よび}の{椅子|いす}は、{物置|ものおき}に{積|つ}み{重|かさ}ねて{置|お}いてあります。'),
  tf('q4', 'inference', 'Gästerna kan sitta på alla stolarna från förrådet.', False,
     '– Den får ingen sitta på i dag, säger Per och ställer tillbaka den.', '{座面|ざめん}に{大|おお}きな{穴|あな}がある{椅子|いす}は{使|つか}えないので、ペールはそれを{戻|もど}します。'),
  ch('q5', 'detail', 'Vad gör Per när han har bränt sig?', ['Han håller handen under kallt vatten.', 'Han ringer en läkare.', 'Han slutar laga mat.', 'Han lägger en filt på handen.'],
     'Han håller den länge under kallt vatten.', 'ペールはやけどした{手|て}を、{長|なが}い{間|あいだ}{冷|つめ}たい{水|みず}で{冷|ひ}やします。')])
conv = ('Ni pratar om ett gammalt hem: skador och slitage, och hur man förbereder en middag för gäster.',
 ['Vad har gått sönder hemma hos dig senast?', 'Lagar du gamla möbler eller köper du hellre nya?', 'Använder man placeringskort i Japan?', 'Vill du hellre ha en balkong med söderläge eller i skugga?'])
v3(83, 'skador-och-slitage', 'Skador och slitage', '{損傷|そんしょう}と{摩耗|まもう}',
   'Lär dig beskriva skador och slitage i ett hem och prata om att ta fram möbler och förbereda en middag för gäster.',
   '{家|いえ}の{傷|きず}やすり{減|へ}りを{説明|せつめい}し、{家具|かぐ}を{用意|ようい}してお{客|きゃく}さんのための{夕食|ゆうしょく}を{準備|じゅんび}することについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet'])
