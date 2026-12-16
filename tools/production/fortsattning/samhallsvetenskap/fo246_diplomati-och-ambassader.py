import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.beskattningsrätt.1', explanation={'sv': 'I Sverige har staten, regionerna och kommunerna beskattningsrätt. Att kommunerna själva får bestämma hur hög skatten ska vara gör att de kan välja hur mycket de vill göra för invånarna. Beskattningsrätten står i Regeringsformen.',
    'ja': 'スウェーデンでは、{国|くに}、{広域|こういき}{自治体|じちたい}、{市町村|しちょうそん}が{課税権|かぜいけん}を{持|も}っています。{市町村|しちょうそん}が{自分|じぶん}で{税率|ぜいりつ}を{決|き}められるので、{住民|じゅうみん}のためにどのくらいのことをするかを{選|えら}ぶことができます。{課税権|かぜいけん}は{統治|とうち}{法|ほう}に{定|さだ}められています。'})
fix('s.kommunsammanslagning.1', explanation={'sv': 'I Sverige gjordes stora kommunsammanslagningar på 1950- och 1970-talen. Tusentals små kommuner blev färre och större, så att de kunde klara uppgifter som skola och äldreomsorg. Även i dag diskuteras ibland om små kommuner borde slås ihop.',
    'ja': 'スウェーデンでは1950{年代|ねんだい}と1970{年代|ねんだい}に{大規模|だいきぼ}な{市町村|しちょうそん}{合併|がっぺい}が{行|おこな}われました。{何千|なんぜん}もの{小|ちい}さな{市町村|しちょうそん}がより{少|すく}なく{大|おお}きくなり、{学校|がっこう}や{高齢者|こうれいしゃ}{介護|かいご}などの{仕事|しごと}をこなせるようになりました。{今|いま}でも、{小|ちい}さな{市町村|しちょうそん}を{合併|がっぺい}すべきかどうかが{議論|ぎろん}されることがあります。'})
fix('s.utjämningssystem.1', defSv='Ett system där pengar flyttas mellan kommuner, så att alla kan ge invånarna ungefär lika bra skola, vård och äldreomsorg.',
    defJa='どの{自治体|じちたい}も{住民|じゅうみん}にほぼ{同|おな}じくらいの{学校|がっこう}、{医療|いりょう}、{介護|かいご}を{提供|ていきょう}できるように、{自治体|じちたい}の{間|あいだ}でお{金|かね}を{移|うつ}す{制度|せいど}。',
    explanation={'sv': 'Kommunerna har det olika. En del har många invånare med höga inkomster, andra har många äldre eller långa avstånd. Utjämningssystemet flyttar pengar från kommuner som har det lättare till kommuner som har det svårare, så att invånarna ska få lika bra hjälp i hela landet.',
    'ja': '{自治体|じちたい}の{条件|じょうけん}はさまざまです。{高収入|こうしゅうにゅう}の{住民|じゅうみん}が{多|おお}いところもあれば、{高齢者|こうれいしゃ}が{多|おお}かったり{距離|きょり}が{長|なが}かったりするところもあります。「utjämningssystem」は、{条件|じょうけん}のよい{自治体|じちたい}から{条件|じょうけん}の{悪|わる}い{自治体|じちたい}へお{金|かね}を{移|うつ}し、{国|くに}のどこに{住|す}んでいても{同|おな}じくらいの{支援|しえん}を{受|う}けられるようにします。'})
fix('s.konsulat.1', explanation={'sv': 'Ett konsulat är mindre än en ambassad. Ambassaden ligger oftast i huvudstaden, medan ett konsulat kan ligga i en annan stor stad. På ett konsulat kan man till exempel få hjälp om man har tappat sitt pass.',
    'ja': '「konsulat」は{大使館|たいしかん}より{小|ちい}さな{事務所|じむしょ}です。{大使館|たいしかん}はふつう{首都|しゅと}にありますが、{領事館|りょうじかん}はほかの{大|おお}きな{都市|とし}にあることがあります。たとえばパスポートをなくしたときに{手伝|てつだ}ってくれます。'})
reading = ('Från kommunen till andra länder', [
 'I Sverige delas makten mellan staten, regionerna och kommunerna. Kommunerna har självstyrelse och egen beskattningsrätt, alltså rätt att ta ut skatt av dem som bor där. Varje kommun bestämmer själv hur hög skatten ska vara.',
 'Kommunerna har ändå inte samma förutsättningar. Genom utjämningssystemet flyttas pengar från rika kommuner till kommuner med många äldre eller långa avstånd. Förr fanns det tusentals små kommuner, men efter stora kommunsammanslagningar på 1950- och 1970-talen finns i dag 290.',
 'I varje län finns också en länsstyrelse. Den är statens myndighet i länet och kontrollerar bland annat att kommunerna följer lagarna.',
 'Kontakterna med andra länder tar staten hand om, inte kommunerna. Det arbetet kallas diplomati. Sverige har en ambassad i många länders huvudstäder, och i en del andra städer finns ett konsulat. En ambassadör leder arbetet på ambassaden.',
 'En diplomat arbetar för att länderna ska ha goda kontakter. Hon träffar politiker och tjänstemän, och när det blir problem försöker hon hitta en diplomatisk lösning. Ambassaden hjälper också svenskar som har tappat sitt pass eller råkat illa ut i landet.'],
 [ch('q1', 'usage', 'Vad betyder beskattningsrätt?', ['Rätt att ta ut skatt', 'Rätt att rösta i val', 'Rätt att överklaga ett beslut', 'Rätt att bo i ett land'],
     'Kommunerna har självstyrelse och egen beskattningsrätt, alltså rätt att ta ut skatt av dem som bor där.', '「beskattningsrätt」とは、{住民|じゅうみん}から{税金|ぜいきん}を{集|あつ}める{権利|けんり}のことです。'),
  ch('q2', 'detail', 'Vilka kommuner får pengar genom utjämningssystemet?', ['Kommuner med många äldre eller långa avstånd', 'Kommuner med låg skatt', 'De största kommunerna', 'Kommuner med en ambassad'],
     'Genom utjämningssystemet flyttas pengar från rika kommuner till kommuner med många äldre eller långa avstånd.', '{高齢者|こうれいしゃ}が{多|おお}い{自治体|じちたい}や{距離|きょり}が{長|なが}い{自治体|じちたい}がお{金|かね}を{受|う}け{取|と}ります。'),
  tf('q3', 'detail', 'Länsstyrelsen är en del av kommunen.', False,
     'Den är statens myndighet i länet och kontrollerar bland annat att kommunerna följer lagarna.', '{県行政府|けんぎょうせいふ}は{国|くに}の{役所|やくしょ}で、{市町村|しちょうそん}の{一部|いちぶ}ではありません。'),
  tf('q4', 'inference', 'En kommun har inget eget ansvar för kontakterna med andra länder.', True,
     'Kontakterna med andra länder tar staten hand om, inte kommunerna.', '{外国|がいこく}との{関係|かんけい}は{国|くに}が{担当|たんとう}し、{市町村|しちょうそん}ではありません。'),
  ch('q5', 'detail', 'Vem leder arbetet på ambassaden?', ['En ambassadör', 'En kommunpolitiker', 'Länsstyrelsen', 'Ett konsulat'],
     'En ambassadör leder arbetet på ambassaden.', '{大使館|たいしかん}の{仕事|しごと}を{率|ひき}いるのは{大使|たいし}です。')])
conv = ('Du pratar med en vän om vem som bestämmer över olika saker i Sverige och i Japan.',
 ['Vad tycker du att kommunen ska bestämma själv, och vad ska staten bestämma?', 'Är det rättvist att rika kommuner betalar till fattiga kommuner?',
  'Har du någon gång behövt hjälp från en ambassad eller ett konsulat?', 'Skulle du vilja arbeta som diplomat? Varför eller varför inte?'])
fo(246, 'diplomati-och-ambassader', 'Diplomati och ambassader', '{外交|がいこう}と{大使館|たいしかん}',
   'Lär dig förklara hur kommunen, länsstyrelsen och staten delar på ansvaret, och vad ambassader och diplomater gör.',
   '{市町村|しちょうそん}、{県行政府|けんぎょうせいふ}、{国|くに}がどのように{責任|せきにん}を{分|わ}けているか、そして{大使館|たいしかん}や{外交官|がいこうかん}が{何|なに}をするかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['politik', 'kommun', 'internationellt'],
   factSources=[('Sverige har 290 kommuner', 'Sveriges Kommuner och Regioner (SKR)', 'årligen')])
