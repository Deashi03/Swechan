import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.motstånd.1', explanation={'sv': 'Man säger ofta göra motstånd mot något. Motståndet kan vara med vapen, men också utan våld, till exempel att sluta arbeta eller att fly. Ordet används också om förändringar: Förslaget mötte stort motstånd. I fysik betyder motstånd något som gör det svårare för en elektrisk ström att gå fram.',
    'ja': '「göra motstånd mot något（{何|なに}かに{抵抗|ていこう}する）」とよく{言|い}います。{抵抗|ていこう}は{武器|ぶき}を{使|つか}うこともあれば、{働|はたら}くのをやめたり{逃|に}げたりするなど、{暴力|ぼうりょく}を{使|つか}わないこともあります。{変化|へんか}についても{使|つか}います：Förslaget mötte stort motstånd（その{案|あん}は{強|つよ}い{反対|はんたい}にあった）。{物理|ぶつり}では、{電流|でんりゅう}を{流|なが}れにくくするもの（{抵抗|ていこう}）を{意味|いみ}します。'})

reading = ('Socker, slavar och kungar', [
 'Till Amerika kom många bosättare från Europa för att få egen mark. I Karibien och i Sydamerika byggde man stora plantager. Där odlade man sockerrör, tobak och bomull som skulle säljas i Europa.',
 'Arbetet på plantagerna var mycket tungt. För att få arbetare förslavade man människor i Afrika. Slavhandeln över Atlanten var en del av triangelhandeln: fartyg seglade med varor från Europa till Afrika, med förslavade människor till Amerika och med socker och bomull tillbaka till Europa. Omkring tolv miljoner människor fördes som slavar över havet.',
 'Människorna i kolonierna gjorde motstånd. En del flydde från plantagerna, andra gjorde uppror. På Haiti blev de förslavade fria efter ett stort uppror, och år 1804 blev Haiti ett eget land.',
 'Kolonialismen gjorde flera länder i Europa rikare, och kungarna där fick mer pengar och större makt. På 1600-talet var absolutism vanligt i Europa. Det betyder att kungen hade all makt och inte behövde fråga någon. Ett känt exempel är Ludvig XIV i Frankrike.',
 'Också Sverige fick envälde. År 1680 tog Karl XI makten från riksrådet och styrde själv, och efter honom gjorde hans son Karl XII likadant. Enväldet tog slut när Karl XII dog år 1718. Då fick riksdagen mycket mer makt.',
 ], [
 ch('q1', 'detail', 'Vad odlade man på plantagerna?', ['Sockerrör, tobak och bomull', 'Ris och te', 'Potatis och korn', 'Äpplen och päron'],
    'Där odlade man sockerrör, tobak och bomull som skulle säljas i Europa.',
    'プランテーションでは、ヨーロッパで{売|う}るためのサトウキビ、タバコ、{綿花|めんか}が{育|そだ}てられていました。'),
 ch('q2', 'usage', 'Vad betyder triangelhandel i texten?', ['Handel mellan tre områden', 'Handel med bara ett land', 'Handel inom en stad', 'Handel utan fartyg'],
    'Slavhandeln över Atlanten var en del av triangelhandeln: fartyg seglade med varor från Europa till Afrika, med förslavade människor till Amerika och med socker och bomull tillbaka till Europa.',
    '{三角貿易|さんかくぼうえき}は、ヨーロッパ、アフリカ、アメリカの{三|みっ}つの{地域|ちいき}を{結|むす}ぶ{貿易|ぼうえき}でした。'),
 tf('q3', 'detail', 'Människorna i kolonierna gjorde aldrig motstånd.', False,
    'Människorna i kolonierna gjorde motstånd.',
    '{植民地|しょくみんち}の{人々|ひとびと}は{逃|に}げたり{反乱|はんらん}を{起|お}こしたりして{抵抗|ていこう}しました。'),
 ch('q4', 'inference', 'Hur hängde kolonialismen ihop med kungarnas makt?', ['Kungarna fick mer pengar och större makt', 'Kungarna förlorade sin makt', 'Kungarna flyttade till kolonierna', 'Kungarna slutade ta in skatt'],
    'Kolonialismen gjorde flera länder i Europa rikare, och kungarna där fick mer pengar och större makt.',
    '{植民地|しょくみんち}から{得|え}た{富|とみ}によって、{王|おう}たちはより{多|おお}くのお{金|かね}と{権力|けんりょく}を{手|て}に{入|い}れました。'),
 tf('q5', 'inference', 'Sverige hade envälde även efter år 1718.', False,
    'Enväldet tog slut när Karl XII dog år 1718.',
    'カール12{世|せい}が1718{年|ねん}に{亡|な}くなって、{絶対君主制|ぜったいくんしゅせい}は{終|お}わりました。'),
 ])
conv = ('Ni pratar om slavhandeln, kolonialismen och kungarnas makt.',
 ['Varför tror du att slavhandeln kunde pågå så länge?', 'Hur kan man i dag lära sig om kolonialismen och dess följder?',
  'Vad är farligt med att en enda person har all makt?', 'Finns det varor i din vardag som har en historia från kolonialtiden?'])
fo(127, 'kolonialism-och-envalde', 'Kolonialism och envälde', '{植民地主義|しょくみんちしゅぎ}と{絶対君主制|ぜったいくんしゅせい}',
   'Lär dig förklara hur plantager och slavhandel hängde ihop, hur människor gjorde motstånd och hur kungar i Europa fick all makt.',
   'プランテーションと{奴隷貿易|どれいぼうえき}がどのように{結|むす}びついていたか、{人々|ひとびと}がどう{抵抗|ていこう}したか、そしてヨーロッパの{王|おう}たちがどのようにすべての{権力|けんりょく}を{握|にぎ}ったかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'tidigmodern tid', 'kolonialism', 'makt'],
   factSources=[('Omkring tolv miljoner afrikaner fördes som slavar över Atlanten från 1500-talet till 1800-talet, som en del av triangelhandeln.', 'Nationalencyklopedin, artiklarna slavhandel och triangelhandel', 'aldrig'),
    ('Haiti blev självständigt 1804 efter ett uppror bland de förslavade.', 'Nationalencyklopedin, artikeln Haiti (historia)', 'aldrig'),
    ('Karl XI fick enväldig makt 1680; enväldet varade till Karl XII:s död 1718, och frihetstiden med en stark riksdag följde.', 'Nationalencyklopedin, artiklarna envälde och frihetstiden', 'aldrig')])
