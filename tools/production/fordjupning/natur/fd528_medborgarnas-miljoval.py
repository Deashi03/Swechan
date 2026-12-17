import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad kan en enskild person göra?', [
 'Många vill leva mer miljövänligt men vet inte var de ska börja. Forskare brukar peka på tre områden där en vanlig person påverkar mest: maten, resorna och sakerna man köper.',
 'När det gäller maten har köttkonsumtionen stor betydelse. Särskilt nötkött ger stora utsläpp, eftersom korna släpper ut metan och behöver mycket mark. Man behöver inte sluta äta kött helt. En varierad kost med mer bönor, grönsaker och fisk är bra både för klimatet och för hälsan.',
 'Transporterna står för en stor del av Sveriges utsläpp. En del bilar och bussar kör redan på biodrivmedel, som görs av växter eller avfall, till exempel biogas från matrester. Även godstransporter, som för varor med lastbil, tåg och båt, kan bli renare. Men det bästa är ofta att resa och frakta mindre.',
 'Den som handlar kan titta efter miljömärkning. Ett märke som Svanen visar att varan uppfyller vissa krav för miljön. Man bör dock se upp för grönmålning, när ett företag får sina varor att verka mer miljövänliga än de är, till exempel med gröna färger och ord som ”naturlig” utan att något har kontrollerats.',
 'Allt som slängs ska helst återvinnas eller bli energi. I dag går mycket lite av hushållens sopor till en deponi. Många engagerar sig också på andra sätt. Somliga arbetar som volontär i en förening för naturen och hjälper till att rensa stränder från skräp. En klimataktivist protesterar för att politiker ska göra mer. En svensk skolelev blev känd i hela världen när hon som femtonåring började en klimatstrejk utanför riksdagen i Stockholm. Snart strejkade unga i hela världen.'],
 [ch('q1', 'detail', 'Varför ger nötkött stora utsläpp?', ['Korna släpper ut metan och behöver mycket mark', 'Det transporteras med flyg', 'Det säljs i plast', 'Det lagas med mycket el'],
     'Särskilt nötkött ger stora utsläpp, eftersom korna släpper ut metan och behöver mycket mark.', '{牛|うし}はメタンを{出|だ}し、{広|ひろ}い{土地|とち}を{必要|ひつよう}とするので、{牛肉|ぎゅうにく}は{特|とく}に{排出|はいしゅつ}が{多|おお}いです。'),
  tf('q2', 'detail', 'Biogas kan göras av matrester.', True,
     'En del bilar och bussar kör redan på biodrivmedel, som görs av växter eller avfall, till exempel biogas från matrester.', 'バイオ{燃料|ねんりょう}は{植物|しょくぶつ}や{廃棄物|はいきぶつ}から{作|つく}られ、たとえば{生|なま}ごみからバイオガスができます。'),
  ch('q3', 'usage', 'Vad är grönmålning?', ['När ett företag får varor att verka mer miljövänliga än de är', 'När man målar ett hus grönt', 'När en vara har kontrollerats för miljön', 'När man återvinner färg'],
     'Man bör dock se upp för grönmålning, när ett företag får sina varor att verka mer miljövänliga än de är, till exempel med gröna färger och ord som ”naturlig” utan att något har kontrollerats.', 'グリーンウォッシュとは、{企業|きぎょう}が{商品|しょうひん}を{実際|じっさい}より{環境|かんきょう}にやさしく{見|み}せることです。'),
  tf('q4', 'detail', 'Mycket av hushållens sopor i Sverige läggs i en deponi.', False,
     'I dag går mycket lite av hushållens sopor till en deponi.', '{今|いま}では、{家庭|かてい}のごみのうち{埋立地|うめたてち}に{行|い}くのはごくわずかです。'),
  ch('q5', 'inference', 'Vad hände efter att en svensk skolelev började en klimatstrejk utanför riksdagen?', ['Unga i hela världen började strejka', 'Riksdagen stängdes', 'Hon slutade skolan', 'Alla bilar fick köra på biogas'],
     'Snart strejkade unga i hela världen.', 'まもなく{世界中|せかいじゅう}の{若者|わかもの}がストライキをしました。')])
conv = ('Ni pratar om vad var och en kan göra för miljön och klimatet.',
 ['Vilka miljöval gör du i vardagen?', 'Har du sett exempel på grönmålning i reklam?',
  'Tycker du att klimatstrejker är ett bra sätt att påverka? Varför?', 'Har du arbetat som volontär? Med vad?'])
fd(528, 'medborgarnas-miljoval', 'Medborgarnas miljöval', '{市民|しみん}の{環境|かんきょう}にやさしい{選択|せんたく}',
   'Lär dig diskutera hur en enskild person kan påverka miljön genom mat, resor och inköp, och hur man känner igen tomma löften om miljön.',
   '{一人|ひとり}ひとりが{食|た}べ{物|もの}や{移動|いどう}、{買|か}い{物|もの}を{通|とお}して{環境|かんきょう}にどう{影響|えいきょう}できるかを{話|はな}し{合|あ}い、{中身|なかみ}のない{環境|かんきょう}の{約束|やくそく}を{見分|みわ}けられるようになります。',
   'B2', reading, conv, tags=['miljö', 'konsumtion'])
