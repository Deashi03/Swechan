import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.smakämne.1', explanation={'sv': 'Smakämnen kan komma från naturen, till exempel från frukt och kryddor, eller vara syntetiska. Många smakämnen med fruktsmak är estrar. På förpackningen står det om maten innehåller smakämnen, så att man kan välja.',
 'ja': '{香料|こうりょう}は、{果物|くだもの}やスパイスのように{自然|しぜん}からとったものも、{合成|ごうせい}したものもあります。{果物|くだもの}の{味|あじ}の{香料|こうりょう}の{多|おお}くはエステルです。{香料|こうりょう}が{入|はい}っているかどうかは{包装|ほうそう}に{書|か}いてあるので、{選|えら}ぶことができます。'})
fix('s.luftfräschare.1', explanation={'sv': 'En luftfräschare kan vara en flaska som man sprutar med, en liten burk eller något som man hänger upp. Den sprider flyktiga doftämnen i luften, ofta estrar som doftar frukt eller blommor. Den tar inte bort dålig lukt, utan den gör att man känner en annan doft i stället.',
 'ja': '{芳香剤|ほうこうざい}には、スプレーするボトル、{小|ちい}さな{容器|ようき}、ぶら{下|さ}げるタイプなどがあります。{揮発|きはつ}しやすい{香|かお}りの{物質|ぶっしつ}、よく{果物|くだもの}や{花|はな}の{香|かお}りのエステルを{空気|くうき}{中|ちゅう}に{広|ひろ}げます。いやなにおいを{消|け}すのではなく、かわりに{別|べつ}の{香|かお}りを{感|かん}じさせます。'})
reading = ('Doft och sötma', [
 'När man äter en mogen banan känner man både doft och söt smak. Det kommer från två olika sorters ämnen. Doften kommer från estrar, och den söta smaken kommer från socker.',
 'En ester bildas vid en förestring, när en karboxylsyra och en alkohol reagerar med varandra. Samtidigt bildas vatten. Många små estrar blir lätt till gas och når därför vår näsa. Det är estrar som ger päron, bananer och många blommor deras doft.',
 'Estrar kan också tillverkas i fabrik. Syntetiska estrar används som smakämnen i godis och läsk. De finns i luftfräschare och i många doftljus, och i nagellack finns estrar som gör att färgen torkar snabbt. Det är därför nagellack luktar så starkt.',
 'Alla estrar är inte små. Vax från bin är en ester av en lång karboxylsyra och en lång alkohol. Det är fast, släpper inte in vatten och blir mjukt när det blir varmt. Därför kan man göra ljus av det. Det finns också ett tunt lager vax på många frukter, till exempel äpplen.',
 'Den söta smaken i frukt kommer mest från fruktsocker och druvsocker. Fruktsocker är det sötaste naturliga sockret. Druvsocker går snabbt ut i blodet, och därför äter vissa idrottare det under en lång tävling. Vanligt socker består av en molekyl druvsocker och en molekyl fruktsocker som sitter ihop. I Sverige görs det mesta av sockret av sockerbetor från Skåne.'],
 [ch('q1', 'detail', 'Varifrån kommer doften av en banan?', ['Från estrar', 'Från fruktsocker', 'Från druvsocker', 'Från vax'],
     'Doften kommer från estrar, och den söta smaken kommer från socker.', 'バナナの{香|かお}りはエステルから、{甘|あま}い{味|あじ}は{糖|とう}から{来|き}ます。'),
  tf('q2', 'detail', 'Vid en förestring bildas det också vatten.', True,
     'Samtidigt bildas vatten.', 'エステル{化|か}では、{同時|どうじ}に{水|みず}もできます。'),
  ch('q3', 'detail', 'Varför luktar nagellack starkt?', ['Det innehåller estrar', 'Det innehåller socker', 'Det innehåller vax', 'Det har en stark färg'],
     'Det är därför nagellack luktar så starkt.', 'マニキュアには、{色|いろ}を{早|はや}く{乾|かわ}かすエステルが{入|はい}っているので、においが{強|つよ}いです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Hon tände ett … som doftade kanel.”', ['doftljus', 'vax', 'smakämne', 'nagellack'],
     'De finns i luftfräschare och i många doftljus, och i nagellack finns estrar som gör att färgen torkar snabbt.', '{燃|も}えると{香|かお}りがするろうそくは「doftljus（アロマキャンドル）」です。'),
  tf('q5', 'inference', 'Vanligt socker innehåller både druvsocker och fruktsocker.', True,
     'Vanligt socker består av en molekyl druvsocker och en molekyl fruktsocker som sitter ihop.', 'ふつうの{砂糖|さとう}は、ブドウ{糖|とう}と{果糖|かとう}が{一|ひと}つずつつながってできています。')])
conv = ('Ni pratar om dofter och söta smaker.',
 ['Vilken doft tycker du mest om?', 'Använder du doftljus eller luftfräschare hemma? Varför?',
  'Föredrar du naturliga eller syntetiska smakämnen? Spelar det någon roll?', 'Vilken frukt tycker du är sötast?'])
fd(197, 'estrar-och-socker', 'Estrar och socker', 'エステルと{糖|とう}',
   'Lär dig förklara hur estrar bildas och var de finns, och varför frukt både doftar gott och smakar sött.',
   'エステルがどのようにでき、どこにあるかを{説明|せつめい}し、{果物|くだもの}がいい{香|かお}りと{甘|あま}い{味|あじ}をもつ{理由|りゆう}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'organisk kemi'])
