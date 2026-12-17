import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.romantisk.1', explanation={'sv': 'Romantisk används om saker som ger en känsla av kärlek, till exempel levande ljus, blommor eller en kväll vid havet när solen går ner. En person kan också vara romantisk, om hen tycker om att visa kärlek på det sättet.',
    'ja': '「romantisk」は、ろうそくの{火|ひ}、{花|はな}、{夕日|ゆうひ}が{沈|しず}むころの{海辺|うみべ}の{夜|よる}など、{愛|あい}を{感|かん}じさせるものに{使|つか}います。そのように{愛|あい}を{表|あらわ}すのが{好|す}きな{人|ひと}のことも「romantisk」と{言|い}います。'})
fix('s.parterapi.1', defSv='Samtal där ett par får hjälp av en expert med sina problem.',
    defJa='カップルが{専門家|せんもんか}の{助|たす}けを{受|う}けて{問題|もんだい}について{話|はな}すこと。',
    explanation={'sv': 'Parterapi betyder att ett par tillsammans träffar en person som arbetar med att hjälpa par att prata om sina problem och förstå varandra bättre. I Sverige kan man också få hjälp av familjerådgivningen i kommunen. Många par går i parterapi för att rädda förhållandet.',
                 'ja': '「parterapi」は、カップルがいっしょにカップルの{手助|てだす}けを{仕事|しごと}にしている{人|ひと}に{会|あ}い、{問題|もんだい}について{話|はな}し{合|あ}って、お{互|たが}いをよりよく{理解|りかい}できるようにすることです。スウェーデンでは、{自治体|じちたい}の{家族|かぞく}カウンセリングで{助|たす}けを{受|う}けることもできます。{多|おお}くのカップルが、{関係|かんけい}を{守|まも}るためにカップルセラピーに{通|かよ}います。'})

reading = ('Från första dejten till tio år senare', [
 'Lena och Anders träffades för tolv år sedan. På deras första dejt ville Anders imponera på Lena. Han bokade bord för en middag för två på en restaurang vid havet.',
 'Det var en romantisk kväll. Efter maten gick de en promenad längs vattnet och började hålla hand. När de sa hej då kysste Anders henne försiktigt.',
 'Efter det uppvaktade Anders Lena i flera månader. Han skickade blommor och skrev små brev. Lenas mamma tyckte att hans uppvaktning var lite gammaldags, men mycket söt.',
 'Tio år senare, med två barn och mycket jobb, började de bråka ofta. De slutade lyssna på varandra. Till slut bestämde de sig för att gå i parterapi.',
 'Där lärde de sig att använda jag-budskap. I stället för ”Du hjälper aldrig till!” säger Lena nu: ”Jag blir trött när jag gör allt själv.” Det hjälper. Förra fredagen åt de en middag för två igen, för första gången på länge.',
 ], [
  ch('q1', 'detail', 'Var åt Lena och Anders på sin första dejt?', ['På en restaurang vid havet', 'Hemma hos Anders', 'På ett kafé i stan', 'Hos Lenas mamma'],
     'Han bokade bord för en middag för två på en restaurang vid havet.', 'アンデシュは{海|うみ}のそばのレストランで{二人|ふたり}きりのディナーを{予約|よやく}しました。'),
  ch('q2', 'usage', 'Vad gjorde Anders när han ”uppvaktade” Lena?', ['Han skickade blommor och skrev brev.', 'Han flyttade till hennes stad.', 'Han bjöd hennes mamma på middag.', 'Han slutade ringa henne.'],
     'Han skickade blommor och skrev små brev.', 'アンデシュはレーナに{花|はな}を{贈|おく}ったり{短|みじか}い{手紙|てがみ}を{書|か}いたりしました。'),
  tf('q3', 'detail', 'Lenas mamma tyckte inte om Anders uppvaktning.', False,
     'Lenas mamma tyckte att hans uppvaktning var lite gammaldags, men mycket söt.', 'レーナのお{母|かあ}さんは、アンデシュのアプローチを{古風|こふう}だけどとてもかわいいと{思|おも}いました。'),
  ch('q4', 'inference', 'Varför gick de i parterapi?', ['De bråkade ofta och lyssnade inte på varandra.', 'De ville flytta.', 'Barnen bad dem om det.', 'De ville gifta sig igen.'],
     'De slutade lyssna på varandra.', '{二人|ふたり}はけんかが{多|おお}くなり、お{互|たが}いの{話|はなし}を{聞|き}かなくなっていました。'),
  tf('q5', 'usage', '”Jag blir trött när jag gör allt själv” är ett jag-budskap.', True,
     'I stället för ”Du hjälper aldrig till!” säger Lena nu: ”Jag blir trött när jag gör allt själv.”', '「{私|わたし}は」で{自分|じぶん}の{気持|きも}ちを{伝|つた}えているので、アイメッセージです。'),
 ])
conv = ('Ni pratar om dejter, romantik och om att förstå varandra i ett förhållande.',
 ['Hur ser en romantisk kväll ut för dig?', 'Hur försöker man imponera på någon på en första dejt?', 'Varför är det svårt att lyssna på varandra när man bråkar?', 'Pröva att säga ett jag-budskap om något som stör dig.'])
v2(115, 'dejta-och-forsta-pa-varandra', 'Dejta och förstå varandra', 'デートとお{互|たが}いの{理解|りかい}',
   'Lär dig berätta om en dejt och om hur ett par visar kärlek, och säga vad du känner utan att anklaga den andra.',
   'デートやカップルの{愛情表現|あいじょうひょうげん}について{話|はな}し、{相手|あいて}を{責|せ}めずに{自分|じぶん}の{気持|きも}ちを{伝|つた}えられるようになります。',
   'B2', reading, conv, tags=['vardag', 'kärlek', 'relationer'])
