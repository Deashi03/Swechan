import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.introvert.1', explanation={'sv': 'En introvert person får energi av att vara ensam eller med några få nära vänner, och kan bli trött av stora fester. Det är inte samma sak som att vara blyg; en introvert kan vara bra på att prata men behöver vila efteråt. Ordet kommer från psykologin, och i dag är det vanligt.',
    'ja': '「introvert」な{人|ひと}は、ひとりでいるときや、{少|すく}ない{親|した}しい{友達|ともだち}といるときに{元気|げんき}が{出|で}て、{大|おお}きなパーティーでは{疲|つか}れることがあります。{恥|は}ずかしがりとは{違|ちが}い、{話|はな}すのが{上手|じょうず}でも、そのあと{休|やす}む{必要|ひつよう}があるのです。{心理学|しんりがく}から{来|き}た{言葉|ことば}で、{今|いま}ではよく{使|つか}われます。'},
    usageNote={'sv': 'Introvert handlar om var man får energi. En introvert person kan vara glad och prata mycket med vänner, och är inte alltid tyst. En ensamvarg vill helst vara ensam nästan hela tiden.',
    'ja': '「introvert」は、どこから{元気|げんき}をもらうかについての{言葉|ことば}です。{内向的|ないこうてき}な{人|ひと}も、{友達|ともだち}とは{明|あか}るくたくさん{話|はな}すことがあり、いつも{静|しず}かなわけではありません。「ensamvarg（{一匹狼|いっぴきおおかみ}）」は、ほとんどいつもひとりでいたい{人|ひと}です。'},
    synonyms=[{'senseId': 's.tystlåten.1', 'relation': 'near'}])
fix('s.extrovert.1', explanation={'sv': 'En extrovert person får energi av att vara med andra, tycker om att prata och vill gärna vara där det händer saker. Ordet är motsatsen till introvert och kommer från psykologin. De flesta människor är någonstans mittemellan, och kan vara både extroverta och introverta i olika situationer.',
    'ja': '「extrovert」な{人|ひと}は、ほかの{人|ひと}といると{元気|げんき}が{出|で}て、{話|はな}すのが{好|す}きで、{何|なに}かが{起|お}きている{場所|ばしょ}にいたがります。「introvert」の{反対|はんたい}で、{心理学|しんりがく}から{来|き}た{言葉|ことば}です。{多|おお}くの{人|ひと}はその{中間|ちゅうかん}で、{状況|じょうきょう}によって{外向的|がいこうてき}にも{内向的|ないこうてき}にもなります。'})

reading = ('Två systrar på fest', [
 'Anna och Lisa är systrar, men de är mycket olika. Anna är utåtriktad och social. Hon tycker om fester och pratar gärna med människor hon inte känner.',
 'Lisa är mer reserverad. Som barn var hon blyg och gömde sig bakom mamma när det kom gäster. I dag är hon inte blyg längre, men hon säger att hon är introvert.',
 'På lördag har deras vän Omar fest. Anna går runt och pratar med alla. Hon är pratsam och berättar roliga historier, och hon tar plats i rummet. – Din syster är så sällskaplig, säger Omar till Lisa.',
 'Lisa vill hellre hålla sig i bakgrunden. Hon sitter i köket och har ett långt samtal med en person. Efter några timmar vill hon gå hem och vara ensam.',
 'På vägen hem frågar Anna om Lisa hade tråkigt. – Nej, det var en bra kväll, säger Lisa. Men du är mer extrovert än jag. Du får energi av fester, och jag får energi av lugn.',
 ], [
  ch('q1', 'detail', 'Hur var Lisa som barn?', ['Blyg', 'Mycket pratsam', 'Arg', 'Sällskaplig'],
     'Som barn var hon blyg och gömde sig bakom mamma när det kom gäster.', '{子|こ}どものころ、リサは{恥|は}ずかしがりで、お{客|きゃく}さんが{来|く}るとお{母|かあ}さんの{後|うし}ろに{隠|かく}れていました。'),
  tf('q2', 'detail', 'Anna pratar bara med människor hon redan känner.', False,
     'Hon tycker om fester och pratar gärna med människor hon inte känner.', 'アンナは{知|し}らない{人|ひと}とも{喜|よろこ}んで{話|はな}します。'),
  ch('q3', 'usage', 'Vad betyder det att Anna ”tar plats” på festen?', ['Hon syns och hörs mycket.', 'Hon sitter på den bästa stolen.', 'Hon kommer först till festen.', 'Hon städar efter festen.'],
     'Hon är pratsam och berättar roliga historier, och hon tar plats i rummet.', 'アンナはおしゃべりで、{部屋|へや}の{中|なか}で{目立|めだ}つのが{好|す}きです。'),
  ch('q4', 'inference', 'Varför vill Lisa gå hem efter några timmar?', ['Hon behöver vara ensam för att få energi.', 'Hon är arg på Anna.', 'Hon tycker inte om Omar.', 'Festen är slut.'],
     'Du får energi av fester, och jag får energi av lugn.', 'リサは{静|しず}かなところで{元気|げんき}を{取|と}り{戻|もど}すので、ひとりになりたいのです。'),
  tf('q5', 'inference', 'Lisa tyckte att festen var tråkig.', False,
     '– Nej, det var en bra kväll, säger Lisa.', 'リサは「いい{夜|よる}だった」と{言|い}っています。'),
 ])
conv = ('Ni pratar om personlighet och om hur ni är i grupper.',
 ['Är du mer introvert eller extrovert? Hur märks det?', 'Var du blyg som barn?', 'Vad gör du på en fest där du inte känner någon?', 'Tycker du att svenskar är reserverade? Hur är det i Japan?'])
v2(19, 'social-eller-reserverad', 'Social eller reserverad', '{社交的|しゃこうてき}か{控|ひか}えめか',
   'Lär dig beskriva hur du och andra är med människor, till exempel om ni tycker om att synas eller hellre är i lugn.',
   '{自分|じぶん}やほかの{人|ひと}が{人|ひと}とどう{接|せっ}するか、たとえば{目立|めだ}つのが{好|す}きか{静|しず}かなほうがいいかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'personlighet', 'relationer'])
