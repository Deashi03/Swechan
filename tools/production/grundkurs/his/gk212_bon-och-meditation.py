import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud", "helig", "staty", "riddare", "gudstjänst", "andas" och "frid" lärs inte ut före modulen (gudom är känt).
# Ord 7 (mantra) får inte använda ord 8 (meditera).
fix('s.bön.1', defSv='Det man säger eller tänker när man ber till en gudom.', defJa='{神|かみ}に{祈|いの}るときに{唱|とな}えたり{心|こころ}の{中|なか}で{思|おも}ったりすること。')
fix('s.tillbe.1', defSv='Visa en gudom stor kärlek och respekt, till exempel genom att be och sjunga.',
    defJa='{祈|いの}ったり{歌|うた}ったりして、{神|かみ}に{深|ふか}い{愛|あい}と{敬|うやま}いを{示|しめ}すこと。',
    explanation={'sv': 'Tillbe är ett starkare och mer formellt ord än be. Man ber om något eller för någon, men man tillber en gudom. Skämtsamt kan man också säga att någon tillber en idrottsstjärna eller en sångare.',
                 'ja': '「tillbe」は「be（{祈|いの}る）」よりも{強|つよ}く、かたい{言葉|ことば}です。「be」は{何|なに}かを{願|ねが}ったり{誰|だれ}かのために{祈|いの}ったりすることですが、「tillbe」は{神|かみ}を{崇拝|すうはい}することです。{冗談|じょうだん}で、スポーツ{選手|せんしゅ}や{歌手|かしゅ}を「{崇拝|すうはい}している」と{言|い}うこともあります。'},
    frame={'subject': 'De', 'complement': 'en gudom'})
fix('s.knäböja.1', examples=[
    {'sv': 'Hon knäböjde framför altaret.', 'ja': '{彼女|かのじょ}は{祭壇|さいだん}の{前|まえ}にひざまずきました。'},
    {'sv': 'Mannen knäböjde framför kungen.', 'ja': 'その{男|おとこ}は{王|おう}の{前|まえ}でひざまずきました。'}])
fix('s.andakt.1', defSv='En kort stund av bön och tankar om tron, eller den stilla känslan man har då.',
    defJa='{祈|いの}りと{信仰|しんこう}について{考|かんが}える{短|みじか}い{時間|じかん}。または、そのときの{静|しず}かで{敬虔|けいけん}な{気持|きも}ち。',
    explanation={'sv': 'En andakt kan vara en kort stund i kyrkan med bön, en text och kanske en sång. Ordet kan också beskriva känslan när man lyssnar mycket stilla och med stor respekt: Alla lyssnade med andakt.',
                 'ja': '「andakt」は、{祈|いの}りや{聖書|せいしょ}の{言葉|ことば}、{歌|うた}などのある、{教会|きょうかい}での{短|みじか}い{時間|じかん}のことです。とても{静|しず}かに、{深|ふか}い{敬意|けいい}をもって{聞|き}くときの{気持|きも}ちも{表|あらわ}します。{例|れい}：みんなが{敬虔|けいけん}な{気持|きも}ちで{聞|き}き{入|い}った。'})
fix('s.mantra.1', defSv='Ett ord eller några ord som man säger om och om igen när man ber eller vill bli lugn.',
    defJa='{祈|いの}るときや{心|こころ}を{落|お}ち{着|つ}けたいときに、くり{返|かえ}し{唱|とな}える{言葉|ことば}。',
    explanation={'sv': 'Mantran kommer från religioner i Indien. I dag använder många människor dem också utan religion, när de sitter stilla för att bli lugna. I vardagen kan ett mantra också vara en mening som någon säger hela tiden: Hans mantra är att allt ordnar sig.',
                 'ja': 'マントラはインドの{宗教|しゅうきょう}から{来|き}ています。{今|いま}では{多|おお}くの{人|ひと}が、{宗教|しゅうきょう}とは{関係|かんけい}なく、{静|しず}かに{座|すわ}って{心|こころ}を{落|お}ち{着|つ}けるときにも{使|つか}います。ふだんの{生活|せいかつ}では、{誰|だれ}かがいつも{口|くち}にする{言葉|ことば}も「mantra」と{言|い}います。{例|れい}：{彼|かれ}の{口癖|くちぐせ}は「なんとかなる」だ。'})
fix('s.lotusställning.1', examples=[
    {'sv': 'Han satt i lotusställning och mediterade.', 'ja': '{彼|かれ}は{蓮華座|れんげざ}を{組|く}んで{瞑想|めいそう}していました。'},
    {'sv': 'Bilden visar Buddha i lotusställning.', 'ja': 'その{絵|え}は{蓮華座|れんげざ}を{組|く}んだ{仏陀|ぶっだ}を{表|あらわ}しています。'}],
    explanation={'sv': 'Lotusställningen har fått sitt namn efter en vacker blomma som växer i vatten. Den är vanlig när man mediterar, och många gamla bilder visar Buddha så. Den kan vara svår, och många sitter i stället helt enkelt med benen i kors.',
                 'ja': '{蓮華座|れんげざ}という{名前|なまえ}は、{水|みず}の{中|なか}に{咲|さ}く{美|うつく}しい{花|はな}、ハス（{蓮|はす}）から{来|き}ています。{瞑想|めいそう}のときによく{使|つか}われる{座|すわ}り{方|かた}で、{古|ふる}い{仏陀|ぶっだ}の{絵|え}や{像|ぞう}の{多|おお}くもこの{姿|すがた}です。{難|むずか}しいので、{代|か}わりにただあぐらをかいて{座|すわ}る{人|ひと}も{多|おお}くいます。'})

fix('s.mantra.1', examples=[
 {'sv': 'Han sa ett mantra om och om igen för att bli lugn.', 'ja': '{彼|かれ}は{落|お}ち{着|つ}くために、マントラをくり{返|かえ}し{唱|とな}えました。'},
 {'sv': 'Hon sade sitt mantra tyst för sig själv.', 'ja': '{彼女|かのじょ}は{自分|じぶん}のマントラを{小声|こごえ}で{唱|とな}えました。'}])
reading = ('Att be och att meditera', [
 'Bön finns i nästan alla religioner. När man ber talar man till en gudom, med ord eller bara i tankarna. Man kan be om hjälp, men en bön kan också handla om tacksamhet för allt man har.',
 'Människor ber på olika sätt. Många knäpper händerna eller knäböjer, och en del står upp eller lägger sig ner på golvet. Man kan be ensam eller tillsammans med andra. Den som tillber en gudom vill visa stor kärlek och respekt. I många kyrkor finns det en kort andakt mitt i veckan, med bön, en text och kanske en sång.',
 'I flera religioner använder man ett radband när man ber. Man flyttar en liten kula för varje bön. På det sättet behöver man inte räkna själv, utan kan koncentrera sig på orden.',
 'Meditation är särskilt viktig i religioner som kommer från Asien. Man sitter ofta i lotusställning, med benen i kors och fötterna uppe på låren. Man tänker på sin andning och upprepar kanske ett mantra, alltså några ord som man säger om och om igen.',
 'I dag mediterar också många människor som inte är religiösa. De vill hitta lugn i en stressig vardag. Både bön och meditation handlar ofta om tystnad och om att få lugn i själen.'],
 [ch('q1', 'detail', 'Vad kan en bön handla om, enligt texten?', ['Tacksamhet för allt man har', 'Att vinna en match', 'Att lära sig ett nytt språk', 'Att planera en resa'],
     'Man kan be om hjälp, men en bön kan också handla om tacksamhet för allt man har.', '{助|たす}けを{願|ねが}うだけでなく、{持|も}っているものすべてへの{感謝|かんしゃ}を{表|あらわ}す{祈|いの}りもあります。'),
  ch('q2', 'inference', 'Varför använder man ett radband?', ['För att inte behöva räkna själv', 'För att det är vackert', 'För att det låter fint', 'För att visa att man är rik'],
     'På det sättet behöver man inte räkna själv, utan kan koncentrera sig på orden.', '{数珠|じゅず}を{使|つか}えば{自分|じぶん}で{数|かぞ}えなくてよいので、{言葉|ことば}に{集中|しゅうちゅう}できます。'),
  ch('q3', 'detail', 'Hur sitter man ofta när man mediterar, enligt texten?', ['I lotusställning', 'På en stol', 'På knä', 'Med ryggen mot en vägg'],
     'Man sitter ofta i lotusställning, med benen i kors och fötterna uppe på låren.', '{足|あし}を{組|く}み、{両足|りょうあし}を{太|ふと}ももの{上|うえ}にのせる{蓮華座|れんげざ}で{座|すわ}ることがよくあります。'),
  tf('q4', 'usage', 'Den som knäböjer står rakt upp.', False,
     'Många knäpper händerna eller knäböjer, och en del står upp eller lägger sig ner på golvet.', '「knäböja」は{立|た}つことではなく、ひざまずくことです。'),
  tf('q5', 'inference', 'Man måste vara religiös för att meditera.', False,
     'I dag mediterar också många människor som inte är religiösa.', '{宗教|しゅうきょう}を{信|しん}じていない{人|ひと}も{瞑想|めいそう}をします。')])
conv = ('Ni pratar om bön, meditation och om att hitta lugn.',
 ['Hur brukar människor be i ditt hemland?', 'Har du provat meditation? Hur var det?',
  'Var hittar du lugn i vardagen?', 'Har du något eget mantra, en mening som du ofta säger till dig själv?'])
gk(212, 'att-be-och-meditera', 'Bön och meditation', '{祈|いの}りと{瞑想|めいそう}',
   'Lär dig hur människor ber och mediterar i olika religioner, vilka hjälpmedel och sätt att sitta de använder, och varför många också mediterar utan religion.',
   'さまざまな{宗教|しゅうきょう}で{人々|ひとびと}がどのように{祈|いの}り、{瞑想|めいそう}するか、どんな{道具|どうぐ}や{座|すわ}り{方|かた}を{使|つか}うか、そしてなぜ{宗教|しゅうきょう}と{関係|かんけい}なく{瞑想|めいそう}する{人|ひと}も{多|おお}いのかを{学|まな}びます。',
   'B1', reading, conv, tags=['religion', 'bön', 'meditation'])
