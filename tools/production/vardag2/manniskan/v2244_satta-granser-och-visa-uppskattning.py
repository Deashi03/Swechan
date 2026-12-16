import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.guldkant.1', explanation={'sv': 'Guldkant betyder egentligen en kant av guld, till exempel på en fin kopp. Man säger att något sätter guldkant på vardagen när det gör en vanlig dag lite finare och roligare, till exempel ett tänt ljus, en god kaka eller ett vänligt ord. Uttrycket är vanligt och positivt.',
 'ja': '「guldkant」は{本来|ほんらい}、{高級|こうきゅう}なカップなどの{金|きん}の{縁|ふち}のことです。ろうそくの{明|あ}かり、おいしいお{菓子|かし}、やさしい{一言|ひとこと}など、ふつうの{日|ひ}を{少|すこ}しすてきで{楽|たの}しくするものについて「sätta guldkant på vardagen（{日常|にちじょう}に{彩|いろど}りを{添|そ}える）」と{言|い}います。よく{使|つか}われる{前向|まえむ}きな{表現|ひょうげん}です。'})

reading = ('Ida och hennes mamma', [
 'Ida bor i Uppsala med sin man Oskar och deras lilla son. Oskar har gift in sig i en stor familj, och Idas mamma kommer ofta på besök utan att ringa. Hon har en egen nyckel.',
 'En dag lägger mamma ut bilder på Idas son på nätet utan att fråga. Nu måste Ida sätta ner foten. – Från och med nu ringer du innan du kommer, och du frågar innan du lägger ut bilder, säger hon.',
 'Mamma blir sur och ringer Idas bror Per. Men Per vill inte ta parti för någon av dem. – Ni måste prata med varandra, säger han.',
 'Ida håller fast vid sitt beslut. Det kräver ryggrad, men det blir bättre. Nu har hon mer andrum, och på lördagarna får hon lite egentid medan Oskar tar hand om sonen.',
 'Efter en vecka kommer mamma med blommor och ber om ursäkt. Ida godtar ursäkten direkt. Hon säger också att hon är tacksam för all hjälp med sonen. Mamma blir glad. Hon har länge känt att hon fick för lite erkänsla.',
 'Nu ringer mamma alltid först. Ibland har hon med sig kanelbullar, och det sätter guldkant på vardagen.'],
 [ch('q1', 'detail', 'Vad gjorde mamma som fick Ida att sätta ner foten?', ['Hon lade ut bilder på Idas son utan att fråga', 'Hon kom för sent', 'Hon tappade nyckeln', 'Hon ville inte vara barnvakt'],
     'En dag lägger mamma ut bilder på Idas son på nätet utan att fråga.', 'お{母|かあ}さんが{許可|きょか}なく{孫|まご}の{写真|しゃしん}をネットに{載|の}せたので、イーダはきっぱり{言|い}いました。'),
  ch('q2', 'usage', 'Vad betyder det att Per inte vill ta parti för någon?', ['Han vill inte stödja den ena mot den andra', 'Han vill inte gå på fest', 'Han vill inte prata alls', 'Han vill bestämma själv'],
     'Men Per vill inte ta parti för någon av dem.', '「ta parti för」は、けんかで{片方|かたほう}の{味方|みかた}をするという{意味|いみ}です。{兄弟|きょうだい}はどちらの{味方|みかた}もしたくありません。'),
  tf('q3', 'detail', 'Ida ändrar sig efter några dagar.', False,
     'Ida håller fast vid sitt beslut.', 'イーダは{自分|じぶん}の{決定|けってい}を{変|か}えません。'),
  ch('q4', 'inference', 'Varför blir mamma glad?', ['Ida säger att hon är tacksam för hjälpen', 'Ida ger henne blommor', 'Hon får en ny nyckel', 'Oskar bjuder på middag'],
     'Hon säger också att hon är tacksam för all hjälp med sonen.', 'イーダが{息子|むすこ}の{世話|せわ}を{手伝|てつだ}ってくれることに{感謝|かんしゃ}していると{言|い}ったからです。'),
  ch('q5', 'usage', 'Vad sätter guldkant på vardagen?', ['Kanelbullarna som mamma har med sig', 'Bilderna på nätet', 'Nyckeln', 'Samtalet med Per'],
     'Ibland har hon med sig kanelbullar, och det sätter guldkant på vardagen.', 'お{母|かあ}さんが{持|も}ってくるシナモンロールが、{毎日|まいにち}をちょっと{特別|とくべつ}にしてくれます。'),
 ])
conv = ('Ni pratar om att sätta gränser i familjen och om att visa uppskattning.',
 ['När har du behövt sätta ner foten?', 'Hur mycket egentid har du en vanlig vecka?',
  'Vad sätter guldkant på din vardag?', 'Hur visar man uppskattning för sina föräldrar i Japan?'])
v2(244, 'satta-granser-och-visa-uppskattning', 'Sätta gränser och visa uppskattning', '{境界|きょうかい}を{示|しめ}し、{感謝|かんしゃ}を{伝|つた}える',
   'Lär dig säga bestämt vad du inte vill, hålla fast vid ett beslut och samtidigt visa att du uppskattar någon.',
   'いやなことをはっきり{伝|つた}え、{決|き}めたことを{守|まも}りながら、{相手|あいて}に{感謝|かんしゃ}していることも{示|しめ}せるようになります。',
   'B2', reading, conv, tags=['relationer', 'familj', 'gränser'])
