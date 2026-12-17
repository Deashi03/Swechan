import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Var är vanten?', [
 'Det är januari och tjugo grader kallt. Innan Leo går till skolan lindar Aiko en tjock halsduk två varv runt hans hals. ”Jag vill inte komma hem frusen”, säger Leo.',
 'Leo har tumvantar, men han vill ha fingervantar som Mia. ”Med fingervantar kan jag använda mobilen”, säger Mia.',
 'Erik har lovikkavantar från norra Sverige. ”De är de varmaste vantarna i världen”, säger han. Farfar har en halsvärmare i stället för halsduk.',
 'Aiko har en tunn sjal på jobbet och en röd scarf när hon går ut. När hon skriver på datorn ute har hon pulsvärmare.',
 'På eftermiddagen kommer Leo hem med bara en vante. ”Var är den andra?” frågar Aiko. Leo vet inte.',
 'Nästa dag går de till hittegodset på skolan. Där finns en stor låda med borttappade vantar. ”Här är den!” säger Leo. Farmor skrattar: ”När jag var liten hade vi muff. Den tappade man aldrig.”'],
 [ch('q1', 'usage', 'Vad menar Leo när han inte vill komma hem frusen?', ['Han vill inte frysa mycket när han kommer hem.', 'Han vill inte komma hem för sent.', 'Han vill inte ha snö på sig.', 'Han vill inte tappa vantarna.'],
     '”Jag vill inte komma hem frusen”, säger Leo.', '「frusen」は{寒|さむ}さで{体|からだ}が{冷|ひ}えきった{状態|じょうたい}です。マイナス20{度|ど}なので、レオは{凍|こご}えて{帰|かえ}りたくないと{言|い}っています。'),
  ch('q2', 'detail', 'Varför vill Mia ha fingervantar?', ['Hon kan använda mobilen.', 'De är varmare.', 'De är billigare.', 'Leo har sådana.'],
     '”Med fingervantar kan jag använda mobilen”, säger Mia.', '{指|ゆび}が{分|わ}かれた{手袋|てぶくろ}なら、はめたまま{携帯|けいたい}が{使|つか}えるからです。'),
  tf('q3', 'detail', 'Erik tycker att lovikkavantar är mycket varma.', True,
     '”De är de varmaste vantarna i världen”, säger han.', 'エリックは、ロビッカ{手袋|てぶくろ}は{世界一暖|せかいいちあたた}かい{手袋|てぶくろ}だと{言|い}っています。'),
  ch('q4', 'detail', 'Var hittar de Leos vante?', ['På hittegodset i skolan', 'I hallen', 'I Leos ficka', 'I parken'],
     'Nästa dag går de till hittegodset på skolan.', '{次|つぎ}の{日|ひ}、{学校|がっこう}の{落|お}とし{物|もの}コーナーに{行|い}って、{手袋|てぶくろ}を{見|み}つけます。'),
  tf('q5', 'inference', 'Farmor tycker att en muff var praktisk.', True,
     '”Den tappade man aldrig.”', 'おばあさんは、マフならなくすことはなかったと{言|い}っています。')])
conv = ('Ni pratar om halsdukar, vantar och handskar: vad man har när det är kallt, och om att tappa saker.',
 ['Har du halsduk eller sjal på vintern?', 'Tycker du bäst om tumvantar eller fingervantar?', 'Har du tappat en vante eller handske någon gång?', 'Hur kallt blir det där du kommer ifrån?'])
v4(205, 'halsdukar-och-handskar', 'Halsdukar och handskar', 'マフラーと{手袋|てぶくろ}',
   'Lär dig berätta vad du har runt halsen och på händerna när det är kallt, och vad du gör när du har tappat bort något.',
   '{寒|さむ}いときに{首|くび}や{手|て}に{何|なに}を{身|み}につけるか、そして{何|なに}かをなくしたときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kläder'], factSources=[{'text': 'Lovikkavanten kommer från byn Lovikka i Pajala kommun i Norrbotten. Erika Aittamaa började sticka vantarna 1892. De stickas av tjockt ullgarn och borstas (ruggas) så att de blir täta och varma.', 'source': 'Svenskt kvinnobiografiskt lexikon (skbl.se), artikeln Erika Aittamaa; stickmönster för lovikkavantar (Järbo, Lekolar)', 'checked': '2026-11-28', 'recheck': 'aldrig'}])
