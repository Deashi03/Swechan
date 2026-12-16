import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Kungens män och böndernas hus', [
 'När en ny kung hade valts i Sverige under medeltiden red han eriksgata. Han reste genom de viktigaste landskapen och lovade att följa lagen, och folket svor trohet mot honom. Men det räckte inte att folket godkände kungen. Han måste också kunna hålla landet i sin hand.',
 'Därför byggde kungen borgar runt om i landet. En borg hade tjocka murar och höga torn, och där bodde kungens fogde med soldater. Fogden styrde området åt kungen och tog in skatt från bönderna.',
 'Det var ofta maktkamp mellan kungen och stormännen. Om stormännen inte var nöjda kunde de avsätta kungen. Det hände år 1364, när Magnus Eriksson förlorade tronen.',
 'År 1397 bildade Danmark, Norge och Sverige en union i Kalmar med en gemensam kung. Många svenskar var missnöjda med fogdar från andra länder, och på 1430-talet gjorde bönderna uppror. Unionen höll, med avbrott, till år 1523.',
 'De flesta människor bodde inte på borgar utan på gårdar på landet. Ett vanligt hus var ett litet timmerhus med ett eller två rum. Mitt i rummet fanns en eldstad, och röken gick ut genom ett hål i taket. På golvet låg ofta halm, och där sov en stor del av familjen.',
 ], [
 ch('q1', 'detail', 'Vad gjorde fogden?', ['Han styrde ett område åt kungen och tog in skatt', 'Han valde en ny kung', 'Han byggde timmerhus åt bönderna', 'Han krönte kungen'],
    'Fogden styrde området åt kungen och tog in skatt från bönderna.',
    '{代官|だいかん}は{王|おう}の{代|か}わりにその{地域|ちいき}を{治|おさ}め、{農民|のうみん}から{税|ぜい}を{集|あつ}めました。'),
 ch('q2', 'usage', 'Vad betyder det att stormännen kunde avsätta kungen?', ['De kunde ta makten från honom', 'De kunde välja honom', 'De kunde ge honom mer jord', 'De kunde resa med honom'],
    'Om stormännen inte var nöjda kunde de avsätta kungen.',
    '「avsätta」は、{王|おう}などから{権力|けんりょく}を{取|と}り{上|あ}げるという{意味|いみ}です。'),
 tf('q3', 'detail', 'Unionen i Kalmar höll utan avbrott till år 1523.', False,
    'Unionen höll, med avbrott, till år 1523.',
    '{連合|れんごう}は1523{年|ねん}まで{続|つづ}きましたが、{途中|とちゅう}で{中断|ちゅうだん}もありました。'),
 ch('q4', 'inference', 'Varför byggde kungen borgar runt om i landet?', ['För att kunna hålla landet i sin hand', 'För att bönderna skulle bo där', 'För att ha stora fester', 'För att visa landskapslagarna'],
    'Han måste också kunna hålla landet i sin hand.',
    '{王|おう}は{人々|ひとびと}に{認|みと}められるだけでなく、{国|くに}を{支配|しはい}し{続|つづ}ける{必要|ひつよう}があったので、{城|しろ}を{建|た}てました。'),
 tf('q5', 'inference', 'Bönderna i Sverige var inte nöjda med alla fogdar.', True,
    'Många svenskar var missnöjda med fogdar från andra länder, och på 1430-talet gjorde bönderna uppror.',
    '{外国|がいこく}から{来|き}た{代官|だいかん}に{不満|ふまん}を{持|も}ち、{農民|のうみん}たちは{反乱|はんらん}を{起|お}こしました。'),
 ])
conv = ('Ni pratar om makt och vardag i Sverige under medeltiden.',
 ['Varför tror du att kungen behövde resa runt i landet?', 'Hur skulle du ha velat bo: på en borg eller i ett timmerhus? Varför?',
  'Finns det maktkamp i dag, till exempel i politiken eller på en arbetsplats?', 'Vad är bra och dåligt med en union mellan länder?'])
fo(84, 'borgar-fogdar-och-timmerhus', 'Borgar, fogdar och timmerhus', '{城|しろ}、{代官|だいかん}、{丸太小屋|まるたごや}',
   'Lär dig berätta hur kungen höll makten i Sverige under medeltiden och hur de flesta människor bodde på landet.',
   '{中世|ちゅうせい}のスウェーデンで{王|おう}がどのように{権力|けんりょく}を{保|たも}ったか、そして{多|おお}くの{人々|ひとびと}が{農村|のうそん}でどのように{暮|く}らしていたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'makt'],
   factSources=[('En nyvald kung red eriksgata genom landskapen. Magnus Eriksson avsattes 1364.', 'Nationalencyklopedin, artiklarna eriksgata och Magnus Eriksson', 'aldrig'),
    ('Kalmarunionen mellan Danmark, Norge och Sverige bildades 1397 och upphörde för Sveriges del 1523. Engelbrektsupproret på 1430-talet riktade sig mot unionskungens fogdar.', 'Nationalencyklopedin, artiklarna Kalmarunionen och Engelbrekt Engelbrektsson', 'aldrig'),
    ('Medeltida bondehus i Sverige var ofta timmerhus med en öppen eldstad mitt i rummet och en rököppning i taket.', 'Nationalencyklopedin, artikeln ryggåsstuga; Historiska museet', 'aldrig')])
