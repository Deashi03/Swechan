import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från borg till slott', [
 'På medeltiden byggde man borgar för att kunna försvara sig. Senare, när krigen förändrades, blev det viktigare att bo bekvämt och visa sin makt. Därför lät man bygga om många gamla borgar till slott. Kalmar slott är ett bra exempel: det började som ett försvarstorn vid havet, och på 1500-talet lät kungarna bygga om det till ett vackert slott.',
 'Muren och tornen var borgens viktigaste byggnadsdelar. Murverket var mycket tjockt och bestod oftast av gråsten, den vanliga grå stenen som finns överallt i Sverige. Inne i tornen gick en smal vindeltrappa runt, runt uppåt. Den tog lite plats, och en fiende som gick uppför hade svårt att slåss.',
 'Det största rummet var riddarsalen. Där åt man stora middagar, firade högtider och tog emot viktiga gäster. Men det fanns också många mindre salar, och i köket arbetade människor från tidigt på morgonen.',
 'Ett slott från 1600-talet ser annorlunda ut. Det har ofta en stor huvudbyggnad i mitten och en flygel på varje sida, så att slottet tillsammans med trädgården bildar en stor plan. Fönstren är stora, och det finns inga tjocka murar för försvar.',
 'Inte bara borgar hade murar. Många städer i Europa omgavs av en stadsmur. Muren runt Visby på Gotland uppfördes till största delen på 1200-talet och är fortfarande nästan helt kvar. Den är över tre kilometer lång, och man kan gå längs den och se många av de gamla tornen.',
 ], [
  ch('q1', 'detail', 'Vad hände med många gamla borgar när krigen förändrades?', ['Man lät bygga om dem till slott', 'De revs', 'De blev kyrkor', 'De byggdes högre'],
     'Därför lät man bygga om många gamla borgar till slott.', '{多|おお}くの{古|ふる}い{城砦|じょうさい}が{宮殿|きゅうでん}に{改築|かいちく}されました。'),
  ch('q2', 'usage', 'Varför byggde man vindeltrappor i tornen?', ['De tog lite plats och var svåra för en fiende', 'De var vackra', 'De var billiga', 'De gick snabbt att gå i'],
     'Den tog lite plats, och en fiende som gick uppför hade svårt att slåss.', 'らせん{階段|かいだん}は{場所|ばしょ}をとらず、{下|した}から{上|のぼ}ってくる{敵|てき}は{戦|たたか}いにくかったからです。'),
  tf('q3', 'detail', 'Riddarsalen var det största rummet i borgen.', True,
     'Det största rummet var riddarsalen.', 'いちばん{大|おお}きな{部屋|へや}は{騎士|きし}の{間|ま}でした。'),
  ch('q4', 'detail', 'Hur ser ett slott från 1600-talet ofta ut?', ['En huvudbyggnad i mitten och en flygel på varje sida', 'Ett högt torn med en vindeltrappa', 'En tjock mur av gråsten', 'Ett litet hus vid havet'],
     'Det har ofta en stor huvudbyggnad i mitten och en flygel på varje sida, så att slottet tillsammans med trädgården bildar en stor plan.', '{中央|ちゅうおう}に{大|おお}きな{本館|ほんかん}があり、{両側|りょうがわ}に{翼棟|よくとう}があることがよくあります。'),
  tf('q5', 'inference', 'Det mesta av muren runt Visby har försvunnit.', False,
     'Muren runt Visby på Gotland uppfördes till största delen på 1200-talet och är fortfarande nästan helt kvar.', 'ヴィスビーの{城壁|じょうへき}は{大部分|だいぶぶん}が1200{年代|ねんだい}に{建|た}てられ、{今|いま}もほとんどそのまま{残|のこ}っています。'),
 ])
conv = ('Ni pratar om borgar, slott och gamla stadsmurar.',
 ['Har du besökt ett slott eller en borg i Sverige eller i Japan? Hur såg det ut?', 'Vad är de största skillnaderna mellan ett japanskt slott och ett europeiskt?', 'Skulle du vilja bo i ett slott? Varför eller varför inte?', 'Varför tror du att man har bevarat muren runt Visby?'])
fd(281, 'slottets-byggnadsdelar', 'Slottets byggnadsdelar', '{城|しろ}の{各部|かくぶ}',
   'Lär dig beskriva hur en borg och ett slott är byggda och vad de olika delarna användes till. Du kan också förklara på svenska varför borgar byggdes om till slott.',
   '{城砦|じょうさい}や{宮殿|きゅうでん}がどのように{造|つく}られ、それぞれの{部分|ぶぶん}が{何|なに}に{使|つか}われたかを{説明|せつめい}できるようになります。また、{城砦|じょうさい}が{宮殿|きゅうでん}に{改築|かいちく}された{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'byggnader', 'medeltid'])
