import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.åsidosätta.1', explanation={
    'sv': 'Att åsidosätta något betyder att man inte bryr sig om något som man borde följa eller ta hänsyn till. Det är ett formellt ord som ofta används i lagar och i beslut från domstolar. Man kan åsidosätta en regel, sina skyldigheter eller någons intressen.',
    'ja': '「åsidosätta」は、{従|したが}うべきことや{配慮|はいりょ}すべきことを{気|き}にかけないことです。{法律|ほうりつ}や{裁判所|さいばんしょ}の{決定|けってい}でよく{使|つか}われるかたい{言葉|ことば}です。{規則|きそく}、{自分|じぶん}の{義務|ぎむ}、{他人|たにん}の{利益|りえき}などを「なおざりにする」ときに{使|つか}います。'})
fix('s.kränkning.1', defSv='När någon behandlar en annan människa illa eller tar ifrån henne något som hon har rätt till.',
    defJa='だれかが{他人|たにん}をひどく{扱|あつか}ったり、その{人|ひと}が{持|も}つ{権利|けんり}を{奪|うば}ったりすること。',
    explanation={
    'sv': 'En kränkning är när någon går över en annan människas gränser eller tar ifrån hen något som hen har rätt till. Man talar om kränkningar av mänskliga rättigheter, av privatlivet eller av en människas värde. Den som har blivit utsatt för en kränkning kan ibland få ersättning.',
    'ja': '「kränkning」は、だれかが{他人|たにん}の{境界|きょうかい}を{越|こ}えたり、その{人|ひと}がもつ{権利|けんり}を{奪|うば}ったりすることです。「{人権|じんけん}の{侵害|しんがい}」「プライバシーの{侵害|しんがい}」「{人|ひと}の{尊厳|そんげん}の{侵害|しんがい}」のように{使|つか}います。{侵害|しんがい}された{人|ひと}は、{補償|ほしょう}を{受|う}けられることもあります。'})
fix('s.rättsskydd.1', explanation={
    'sv': 'Rättsskydd betyder att lagen skyddar människor, till exempel genom att man kan överklaga ett beslut eller få hjälp av en domstol. Ordet används också om ett skydd som man köper för sitt hem: där betalar rättsskyddet en del av det som det kostar om man hamnar i domstol mot någon och behöver juridisk hjälp.',
    'ja': '「rättsskydd」は、{決定|けってい}に{不服|ふふく}を{申|もう}し{立|た}てたり、{裁判所|さいばんしょ}の{助|たす}けを{得|え}たりできるように、{法律|ほうりつ}が{人|ひと}を{守|まも}ることです。{家財保険|かざいほけん}にもこの{言葉|ことば}があり、{誰|だれ}かと{裁判|さいばん}になって{法律|ほうりつ}の{助|たす}けが{必要|ひつよう}なとき、{費用|ひよう}の{一部|いちぶ}を{払|はら}ってくれる{補償|ほしょう}を「rättsskydd」と{言|い}います。'})
fix('s.rättsskydd.2', defSv='Ett skydd som man köper för sitt hem och som betalar en del av det som juridisk hjälp kostar om man hamnar i domstol mot någon.',
    defJa='{誰|だれ}かと{裁判|さいばん}になったとき、{法律|ほうりつ}の{専門家|せんもんか}の{費用|ひよう}の{一部|いちぶ}を{払|はら}ってくれる、{家財保険|かざいほけん}の{補償|ほしょう}。',
    examples=[{'sv': 'Vi fick hjälp av rättsskyddet när vi hamnade i domstol mot grannen.', 'ja': '{隣|となり}の{人|ひと}と{裁判|さいばん}になったとき、{保険|ほけん}の{法律費用補償|ほうりつひようほしょう}を{使|つか}いました。'}])
fix('s.rättssubjekt.1', explanation={
    'sv': 'Ett rättssubjekt är någon som lagen räknar med: någon som kan äga saker, ha skulder, skriva avtal och gå till domstol. Alla människor är rättssubjekt. Det är också företag, föreningar, kommuner och staten. Ett djur eller en sak är däremot inte ett rättssubjekt.',
    'ja': '「rättssubjekt」は、{法律|ほうりつ}が{認|みと}める「{主体|しゅたい}」です。{物|もの}をもったり、{借金|しゃっきん}をしたり、{契約|けいやく}を{結|むす}んだり、{裁判所|さいばんしょ}に{訴|うった}えたりできます。すべての{人間|にんげん}がそうですし、{会社|かいしゃ}、{団体|だんたい}、{自治体|じちたい}、{国|くに}もそうです。{動物|どうぶつ}や{物|もの}は{権利主体|けんりしゅたい}ではありません。'})

reading = ('Vem har rättigheter enligt lagen?', [
 'Enligt lagen kallas den som kan ha rättigheter och skyldigheter ett rättssubjekt. Ett rättssubjekt kan äga saker, ha skulder, skriva avtal och gå till domstol. Ett djur kan däremot inte äga något, eftersom det inte är ett rättssubjekt.',
 'Det finns två sorters rättssubjekt. En fysisk person är en levande människa. Alla som bor i Sverige har ett personnummer, som visar vem man är. En juridisk person är en organisation, till exempel ett företag, en förening eller en kommun. Den har ett organisationsnummer i stället för ett personnummer.',
 'Rättssubjekt har skyldigheter. En myndighet eller en domstol kan ålägga ett företag att betala en avgift eller att rätta till ett fel. Företaget måste då fullgöra det som det har blivit ålagt. Om ett företag åsidosätter reglerna, till exempel om säkerhet, kan det få betala mycket pengar.',
 'Men varje människa har också rättigheter. Mänskliga rättigheter gäller alla, bara för att de är människor. Det är till exempel rätten att leva och att säga vad man tycker. När någon tar ifrån en människa sådana rättigheter, kallas det en kränkning.',
 'Därför behöver alla ett starkt rättsskydd. Det betyder att lagen skyddar människor, och att man kan få hjälp av en domstol när någon har behandlat en orättvist.'],
 [ch('q1', 'detail', 'Vad är en juridisk person?', ['En organisation, till exempel ett företag eller en kommun', 'En levande människa', 'En person som arbetar på en domstol', 'Ett djur som har en ägare'],
     'En juridisk person är en organisation, till exempel ett företag, en förening eller en kommun.', '{法人|ほうじん}とは、{会社|かいしゃ}、{団体|だんたい}、{自治体|じちたい}などの{組織|そしき}のことです。'),
  tf('q2', 'detail', 'Ett djur kan äga saker, eftersom det är ett rättssubjekt.', False,
     'Ett djur kan däremot inte äga något, eftersom det inte är ett rättssubjekt.', '{動物|どうぶつ}は{権利主体|けんりしゅたい}ではないので、{何|なに}も{所有|しょゆう}できません。'),
  ch('q3', 'usage', 'Vad betyder det att en myndighet ålägger ett företag att betala en avgift?', ['Myndigheten bestämmer att företaget måste betala', 'Myndigheten betalar avgiften åt företaget', 'Företaget får välja om det vill betala', 'Företaget har redan betalat'],
     'En myndighet eller en domstol kan ålägga ett företag att betala en avgift eller att rätta till ett fel.', '「ålägga」は、{役所|やくしょ}や{裁判所|さいばんしょ}が、{会社|かいしゃ}に{料金|りょうきん}を{払|はら}うよう{命|めい}じることです。'),
  ch('q4', 'detail', 'Vad har en juridisk person i stället för ett personnummer?', ['Ett organisationsnummer', 'Ett telefonnummer', 'Ett avtal', 'En domstol'],
     'Den har ett organisationsnummer i stället för ett personnummer.', '{法人|ほうじん}には、{個人番号|こじんばんごう}の{代|か}わりに{法人番号|ほうじんばんごう}があります。'),
  tf('q5', 'inference', 'Mänskliga rättigheter gäller bara människor som är medborgare i ett land.', False,
     'Mänskliga rättigheter gäller alla, bara för att de är människor.', '{人権|じんけん}は、{人間|にんげん}であるというだけで、すべての{人|ひと}にあります。')])
conv = ('Ni pratar om rättigheter och skyldigheter för människor och företag.',
 ['Vilka mänskliga rättigheter tycker du är viktigast?', 'Vad är skillnaden mellan en fysisk och en juridisk person i Japan?',
  'Borde djur ha fler rättigheter enligt lagen? Varför eller varför inte?', 'Vad kan man göra om ett företag åsidosätter reglerna?'])
gk(179, 'rattssubjekt', 'Rättssubjekt', '{権利主体|けんりしゅたい}',
   'Lär dig förklara vem som kan ha rättigheter och skyldigheter enligt lagen, och hur lagen skyddar människors rättigheter.',
   '{法律|ほうりつ}の{上|うえ}で{誰|だれ}が{権利|けんり}と{義務|ぎむ}を{持|も}てるのか、そして{法律|ほうりつ}が{人|ひと}の{権利|けんり}をどう{守|まも}るのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'lag', 'rättigheter'])
