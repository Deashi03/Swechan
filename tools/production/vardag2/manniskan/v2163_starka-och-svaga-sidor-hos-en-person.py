import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.personlighetsdrag.1', examples=[{'sv': 'Att vara noggrann är ett av hans tydligaste personlighetsdrag.', 'ja': '{几帳面|きちょうめん}さは{彼|かれ}のいちばん{目立|めだ}つ{性格|せいかく}の{特徴|とくちょう}です。'},
 {'sv': 'Att hon är så glad är hennes bästa personlighetsdrag.', 'ja': 'いつも{明|あか}るいことが、{彼女|かのじょ}のいちばんいい{性格|せいかく}の{特徴|とくちょう}です。'}],
 explanation={'sv': 'Ett personlighetsdrag är en egenskap som är typisk för en person och som syns i många situationer, till exempel att man är utåtriktad, noggrann eller blyg. Forskare beskriver ofta personligheten med hjälp av några stora personlighetsdrag. Ordet används också när man söker jobb: ”Vilka personlighetsdrag har du?”',
 'ja': '「personlighetsdrag」は、{社交的|しゃこうてき}・{几帳面|きちょうめん}・{恥|は}ずかしがりなど、その{人|ひと}らしく、いろいろな{場面|ばめん}で{表|あらわ}れる{性質|せいしつ}です。{研究者|けんきゅうしゃ}は、いくつかの{大|おお}きな{特徴|とくちょう}を{使|つか}って{性格|せいかく}を{説明|せつめい}することがよくあります。{就職面接|しゅうしょくめんせつ}でも「どんな{性格|せいかく}ですか」のように{使|つか}われます。'},
 usageNote={'sv': 'Ett personlighetsdrag är en enda del, till exempel att man är blyg. Karaktär och personlighet är helheten.',
 'ja': 'personlighetsdrag は、たとえば{恥|は}ずかしがりであることのような、{一|ひと}つの{部分|ぶぶん}です。karaktär と personlighet は{全体|ぜんたい}を{表|あらわ}します。'})

reading = ('Ett samtal om Johan', [
 'Lars gamla kollega Johan söker ett nytt jobb. Det nya företaget ringer Lars och frågar om Johans karaktär och personlighet. Lars och Johan arbetade tillsammans i fem år.',
 '– Vilka personlighetsdrag har han? frågar de. Lars tänker efter. – Johan är flitig och hederlig. Han är aldrig lat, och man kan alltid lita på honom.',
 '– Vad är hans starka sidor? – Han är jordnära och godhjärtad. Han hjälper alltid nya kollegor. Han har också sinne för humor, så det är roligt att arbeta med honom.',
 '– Och hans svaga sidor? Lars skrattar. – Han blir lätt arg när något går fel. Men han blir snabbt lugn igen, och sedan säger han förlåt.',
 'Efter samtalet tänker Lars på hur svårt det är att beskriva en människa. Alla har både starka och svaga sidor, och karaktär visar sig mest i svåra stunder. Han hoppas att Johan får jobbet.'],
 [ch('q1', 'detail', 'Vem ringer Lars?', ['Ett nytt företag', 'Johans mamma', 'Polisen', 'En läkare'],
     'Det nya företaget ringer Lars och frågar om Johans karaktär och personlighet. Lars och Johan arbetade tillsammans i fem år.', 'ヨハンが{応募|おうぼ}した{新|あたら}しい{会社|かいしゃ}が{電話|でんわ}をかけてきます。'),
  tf('q2', 'detail', 'Lars säger att Johan är lat.', False,
     'Han är aldrig lat, och man kan alltid lita på honom.', 'ヨハンは{決|けっ}して{怠|なま}けず、いつも{信頼|しんらい}できる{人|ひと}です。'),
  ch('q3', 'usage', 'Vad menar Lars när han säger att Johan är jordnära?', ['Han är enkel och tror inte att han är bättre än andra', 'Han tycker om att arbeta i trädgården', 'Han är mycket rik', 'Han pratar aldrig'],
     '– Han är jordnära och godhjärtad.', '「jordnära」は、{気取|きど}らず、{自分|じぶん}がほかの{人|ひと}より{偉|えら}いと{思|おも}わないという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad är Johans svaga sida?', ['Han blir lätt arg när något går fel', 'Han är lat', 'Han har inget sinne för humor', 'Han är oärlig'],
     '– Han blir lätt arg när något går fel.', '{何|なに}かがうまくいかないと、すぐに{怒|おこ}ってしまいます。'),
  tf('q5', 'inference', 'Lars tycker att det är lätt att beskriva en människa.', False,
     'Efter samtalet tänker Lars på hur svårt det är att beskriva en människa.', '{人|ひと}を{説明|せつめい}するのは{難|むずか}しいと{感|かん}じています。'),
 ])
conv = ('Ni pratar om hur man beskriver en människas karaktär.',
 ['Vilka är dina starka sidor och dina svaga sidor?', 'Vilket personlighetsdrag är viktigast hos en vän?',
  'Hur beskriver man en bra kollega i Japan?', 'Vem i din familj har bäst sinne för humor?'])
v2(163, 'starka-och-svaga-sidor-hos-en-person', 'Beskriva en människas karaktär', '{人|ひと}の{性格|せいかく}を{説明|せつめい}する',
   'Lär dig beskriva hur en person är, med starka och svaga sidor, till exempel när någon frågar om en kollega.',
   '{同僚|どうりょう}について{聞|き}かれたときなどに、ある{人|ひと}の{長所|ちょうしょ}や{短所|たんしょ}を{含|ふく}めて、どんな{性格|せいかく}かを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['människor', 'personlighet', 'arbete'])
