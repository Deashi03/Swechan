import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från kolonier till fria stater i Afrika', [
 'I slutet av 1800-talet ville länderna i Europa ha kolonier i Afrika. För att de inte skulle börja krig mot varandra möttes de i Berlin 1884–1885. Vid Berlinkonferensen bestämde man regler för hur ett land fick ta ett område i Afrika. Ingen från Afrika var med vid mötet. Under de följande trettio åren delades nästan hela Afrika upp mellan några få länder i Europa.',
 'Kolonierna styrdes på olika sätt. Ibland fick en kung eller en sultan sitta kvar, men det verkliga styret låg i Europa. Ett sådant område kallades protektorat. Storbritannien använde ofta indirekt styre: de gamla härskarna fick fortsätta, men de måste lyda tjänstemän från Storbritannien och ta in skatt åt dem. Det var billigare än att skicka många tjänstemän från Europa.',
 'För Europa var Afrikas naturtillgångar det viktigaste, till exempel guld, koppar, gummi och bomull. Många människor i Afrika tvingades arbeta på plantager, i gruvor och med att bygga vägar. I Kongo var tvångsarbetet särskilt grymt, och miljontals människor dog.',
 'I början av 1900-talet växte panafrikanismen fram, bland annat bland svarta i USA och Karibien. Tanken var att alla människor med rötter i Afrika hör ihop och ska kämpa för frihet tillsammans. Efter andra världskriget blev kraven på självständighet starkare. I Guldkusten, som i dag heter Ghana, ordnade man 1950 en generalstrejk mot kolonialstyret. Ledaren hamnade i fängelse, men 1957 blev Ghana självständigt, och han blev landets första ledare.',
 'På andra håll var vägen längre. I flera kolonier i södra Afrika gav kolonialmakterna inte upp, och befrielserörelser började slåss med gerilla. I Sydafrika satt Nelson Mandela i fängelse i 27 år. Han var en politisk fånge som hela världen kände till, och 1994 valdes han till landets president.'],
 [ch('q1', 'detail', 'Vad bestämde man vid Berlinkonferensen?', ['Regler för hur ett land fick ta ett område i Afrika', 'Att Afrika skulle bli fritt', 'Var gränsen mellan Tyskland och Frankrike skulle gå', 'Hur man skulle bygga vägar i Afrika'],
     'Vid Berlinkonferensen bestämde man regler för hur ett land fick ta ett område i Afrika.', 'ベルリン{会議|かいぎ}では、ある{国|くに}がアフリカの{地域|ちいき}を{手|て}に{入|い}れるときの{規則|きそく}が{決|き}められました。'),
  tf('q2', 'detail', 'Ledare från Afrika deltog i mötet i Berlin.', False,
     'Ingen från Afrika var med vid mötet.', 'その{会議|かいぎ}には、アフリカの{人|ひと}は{一人|ひとり}も{参加|さんか}していませんでした。'),
  ch('q3', 'inference', 'Varför använde Storbritannien ofta indirekt styre?', ['Det var billigare', 'De gamla härskarna ville det', 'Det fanns inga tjänstemän i Storbritannien', 'Det bestämdes i Berlin'],
     'Det var billigare än att skicka många tjänstemän från Europa.', 'ヨーロッパから{多|おお}くの{役人|やくにん}を{送|おく}るより{安|やす}く{済|す}んだからです。'),
  ch('q4', 'usage', 'Vad var en generalstrejk i Guldkusten ett sätt att göra?', ['Att protestera mot kolonialstyret', 'Att få högre lön på en fabrik', 'Att välja en ny president', 'Att slåss med vapen'],
     'I Guldkusten, som i dag heter Ghana, ordnade man 1950 en generalstrejk mot kolonialstyret.', '1950{年|ねん}、{今|いま}のガーナにあたる{黄金海岸|おうごんかいがん}で、{植民地支配|しょくみんちしはい}に{反対|はんたい}するゼネストが{行|おこな}われました。'),
  tf('q5', 'inference', 'Alla länder i Afrika blev fria utan strider.', False,
     'I flera kolonier i södra Afrika gav kolonialmakterna inte upp, och befrielserörelser började slåss med gerilla.', 'アフリカ{南部|なんぶ}のいくつかの{植民地|しょくみんち}では、{宗主国|そうしゅこく}があきらめず、{解放運動|かいほううんどう}はゲリラで{戦|たたか}い{始|はじ}めました。')])
conv = ('Ni pratar om kolonialtiden och hur länder i Afrika blev fria.',
 ['Vad tror du att kolonialtiden betyder för länderna i Afrika i dag?', 'Varför tror du att en generalstrejk kunde vara ett starkt sätt att protestera?',
  'Vad vet du om Nelson Mandela?', 'Hade Japan kolonier? Vad lär man sig om det i skolan?'])
fd(428, 'kolonialstyre-och-befrielse', 'Kolonialstyre och befrielse', '{植民地支配|しょくみんちしはい}と{解放|かいほう}',
   'Lär dig förklara hur länderna i Europa delade upp och styrde Afrika och vad kolonierna betydde för dem. Du kan också beskriva hur människor i Afrika kämpade för att deras länder skulle bli fria.',
   'ヨーロッパの{国々|くにぐに}がアフリカをどのように{分|わ}けて{支配|しはい}し、{植民地|しょくみんち}が{彼|かれ}らにとって{何|なに}を{意味|いみ}したかを{説明|せつめい}できるようになります。また、アフリカの{人々|ひとびと}が{自分|じぶん}たちの{国|くに}の{独立|どくりつ}のためにどう{戦|たたか}ったかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'kolonialism', 'afrika'])
