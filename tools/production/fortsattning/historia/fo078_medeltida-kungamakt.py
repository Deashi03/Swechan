import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Kungen och stormännen', [
 'Under medeltiden var Sverige ett valrike. En kung fick inte tronen bara för att hans far hade varit kung. I stället valde stormännen en ny kung, ofta från samma familj. Det var därför inte alltid klart vem som var tronföljare, och ibland blev det krig mellan bröder och kusiner.',
 'Efter valet reste den nya kungen runt i landet. I varje landskap lovade han att följa landskapslagarna. Senare kunde en biskop kröna kungen i en domkyrka. Omkring år 1350 fick Sverige en gemensam lag för hela landet.',
 'Kungen kunde inte regera ensam. Han behövde stöd från riksrådet, där stormän och biskopar satt. Om stormännen inte var nöjda kunde de välja en annan kung. Det hände till exempel år 1364, när kung Magnus Eriksson förlorade makten.',
 'Det var under Magnus Erikssons tid som digerdöden kom till Sverige, år 1350. Ingen visste hur man skulle skydda sig. Karantän, alltså att människor från smittade ställen måste hålla sig borta från andra en tid, började man med först senare, i städer i södra Europa.',
 'Efter pesten blev många gårdar ödegårdar. Det var brist på arbetskraft, och när färre bönder brukade jorden fick kungen och stormännen in mindre skatt. Därför blev de ofta oense om pengar och makt.',
 ], [
 ch('q1', 'detail', 'Vem valde kungen under medeltiden?', ['Stormännen', 'Alla bönder', 'Biskopen i Rom', 'Den gamla kungen'],
    'I stället valde stormännen en ny kung, ofta från samma familj.',
    '{中世|ちゅうせい}には、{有力者|ゆうりょくしゃ}たちが{新|あたら}しい{王|おう}を{選|えら}びました。'),
 ch('q2', 'usage', 'Vad betyder det att en biskop kunde kröna kungen?', ['Han satte kronan på kungens huvud', 'Han valde en ny kung', 'Han skrev en ny lag', 'Han tog makten från kungen'],
    'Senare kunde en biskop kröna kungen i en domkyrka.',
    '「kröna」は、{儀式|ぎしき}で{王|おう}の{頭|あたま}に{王冠|おうかん}をのせることです。'),
 tf('q3', 'detail', 'Kungen kunde bestämma allt själv.', False,
    'Kungen kunde inte regera ensam.',
    '{王|おう}は{王国参事会|おうこくさんじかい}の{支|ささ}えを{必要|ひつよう}としていました。'),
 ch('q4', 'inference', 'Varför kunde det bli krig om tronen?', ['Det var inte alltid klart vem som skulle bli kung', 'Kungen ville ha mer jord', 'Bönderna ville välja kung', 'Lagarna var olika i landskapen'],
    'Det var därför inte alltid klart vem som var tronföljare, och ibland blev det krig mellan bröder och kusiner.',
    '{王|おう}は{選|えら}ばれたので、{誰|だれ}が{王位継承者|おういけいしょうしゃ}なのかがはっきりしないことがあり、{争|あらそ}いになりました。'),
 tf('q5', 'inference', 'Efter pesten fick kungen in mer skatt än förut.', False,
    'Det var brist på arbetskraft, och när färre bönder brukade jorden fick kungen och stormännen in mindre skatt.',
    '{働|はたら}き{手|て}が{足|た}りず、{畑|はたけ}を{耕|たがや}す{農民|のうみん}が{減|へ}ったので、{税|ぜい}は{少|すく}なくなりました。'),
 ])
conv = ('Ni pratar om kungar, makt och val förr och nu.',
 ['Är det bättre att välja en kung eller att tronen går i arv? Varför?', 'Varför tror du att kungen behövde stöd från stormännen?',
  'Finns det en kung eller en drottning i ditt hemland? Vilken makt har den?', 'Hur kan en stor epidemi förändra vem som har makten?'])
fo(78, 'medeltida-kungamakt', 'Medeltida kungamakt', '{中世|ちゅうせい}の{王権|おうけん}',
   'Lär dig förklara hur en kung blev vald och styrde Sverige under medeltiden, och hur pesten påverkade makten och ekonomin.',
   '{中世|ちゅうせい}のスウェーデンで{王|おう}がどのように{選|えら}ばれ、{国|くに}を{治|おさ}めたのか、そしてペストが{権力|けんりょく}と{経済|けいざい}にどう{影響|えいきょう}したのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'makt'],
   factSources=[('Sverige var ett valrike under medeltiden; kungen valdes vid Mora stenar nära Uppsala och reste sedan runt i landskapen (eriksgata). Västerås riksdag 1544 gjorde Sverige till ett arvrike.', 'Nationalencyklopedin, artiklarna valrike, Mora stenar och eriksgata', 'aldrig'),
    ('Landskapslagarna skrevs ner under 1200- och 1300-talen; Magnus Erikssons landslag från omkring 1350 gällde för hela landsbygden. Magnus Eriksson avsattes 1364.', 'Nationalencyklopedin, artiklarna landskapslagar, landslag och Magnus Eriksson', 'aldrig'),
    ('Digerdöden nådde Sverige 1350. Karantän infördes först 1377 i Ragusa (Dubrovnik). Efter pesten blev många gårdar ödegårdar, och adelns och kronans inkomster av jorden minskade.', 'Nationalencyklopedin, artiklarna digerdöden, karantän och ödegård', 'aldrig')])
