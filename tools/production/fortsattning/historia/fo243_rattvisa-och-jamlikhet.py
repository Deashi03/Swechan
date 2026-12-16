import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.fördelning.1', explanation={
 'sv': 'Fördelning betyder hur något är uppdelat. När man sparar pengar kan man tala om fördelningen mellan olika sorters sparande, eller mellan olika länder. Ordet används också om annat, till exempel fördelningen av arbetet hemma.',
 'ja': '「fördelning」は、{何|なに}かがどう{分|わ}けられているかということです。お{金|かね}を{貯|た}めるときには、いろいろな{種類|しゅるい}の{貯蓄|ちょちく}の{配分|はいぶん}や、{国|くに}ごとの{配分|はいぶん}について{話|はな}します。{家|いえ}の{仕事|しごと}の{分担|ぶんたん}など、{他|ほか}のことにも{使|つか}います。'})
fix('s.okunnighetens-slöja.1', explanation={
 'sv': 'Okunnighetens slöja kommer från filosofen John Rawls bok En teori om rättvisa från 1971. Bilden är ett tunt tyg framför ögonen, som man inte kan se igenom. Tanken är att man väljer mer rättvisa regler när man inte vet om man själv blir rik eller fattig, frisk eller sjuk.',
 'ja': 'この{表現|ひょうげん}は、{哲学者|てつがくしゃ}ジョン・ロールズが1971{年|ねん}に{書|か}いた『{正義論|せいぎろん}』から{来|き}ています。{目|め}の{前|まえ}にある、{向|む}こうが{見|み}えない{薄|うす}い{布|ぬの}のイメージです。{自分|じぶん}が{金持|かねも}ちになるか{貧|まず}しくなるか、{健康|けんこう}か{病気|びょうき}かわからなければ、より{公正|こうせい}なルールを{選|えら}ぶだろう、という{考|かんが}えです。'})

reading = ('Hur delar man rättvist?', [
 'Mormor ger sina tre barnbarn 3 000 kronor att dela på. Ska alla få 1 000 kronor var? Ska Sara få mer, eftersom hon har mindre pengar än de andra? Eller ska Ali få mest, eftersom han har hjälpt mormor varje vecka? Frågan handlar om rättvisa.',
 'Filosofer brukar tala om tre sätt att dela. Man kan dela lika, man kan dela efter behov, eller man kan dela efter vad var och en förtjänar. Alla tre kan kännas rätt, men de ger olika svar. Därför kan samma fördelning verka rättvis för en person och orättvis för en annan.',
 'Filosofen John Rawls (1921–2002) från USA ville hitta ett opartiskt sätt att tänka om rättvisa. Han föreslog en övning: Tänk dig att du ska bestämma reglerna för ett helt samhälle, men du vet inte vem du själv kommer att bli där – rik eller fattig, frisk eller sjuk. Du står bakom okunnighetens slöja.',
 'Rawls trodde att människor bakom slöjan skulle välja ett samhälle med jämlikhet och lika möjligheter för alla. Ojämlikhet kan accepteras bara om den också hjälper dem som har det sämst. Hans idéer används ofta i debatten om omfördelning genom skatter.',
 'I dag handlar debatten om rättvisa ofta om likabehandling. Diskriminering på grund av kön, ursprung eller religion är en orättvisa, eftersom alla människor har samma människovärde. Om någon är i fara, frågar vi inte om hen förtjänar hjälp – vi försöker rädda hen. Och barnbarnen? De delade lika, men Sara och Ali bjöd varandra på glass.',
 ], [
 ch('q1', 'detail', 'Varför skulle Sara kunna få mer pengar?', ['Hon har mindre pengar än de andra', 'Hon har hjälpt mormor varje vecka', 'Hon är äldst', 'Hon bad om det'],
    'Ska Sara få mer, eftersom hon har mindre pengar än de andra?',
    'サラはほかの{二人|ふたり}よりお{金|かね}が{少|すく}ないからです。'),
 ch('q2', 'detail', 'Vilka tre sätt att dela nämns i texten?', ['Lika, efter behov och efter vad man förtjänar', 'Efter ålder, kön och religion', 'Efter lön, skatt och bostad', 'Bara efter vad mormor tycker'],
    'Man kan dela lika, man kan dela efter behov, eller man kan dela efter vad var och en förtjänar.',
    '{均等|きんとう}に{分|わ}ける、{必要|ひつよう}に{応|おう}じて{分|わ}ける、それぞれが{値|あたい}するものに{応|おう}じて{分|わ}ける、の{三|みっ}つです。'),
 ch('q3', 'usage', 'Vad vet man inte bakom okunnighetens slöja?', ['Vem man själv kommer att bli i samhället', 'Vilket år det är', 'Vad filosofen heter', 'Hur mycket pengar mormor har'],
    'Tänk dig att du ska bestämma reglerna för ett helt samhälle, men du vet inte vem du själv kommer att bli där – rik eller fattig, frisk eller sjuk.',
    '{無知|むち}のヴェールの{後|うし}ろでは、{社会|しゃかい}の{中|なか}で{自分|じぶん}がどんな{人|ひと}になるかがわかりません。'),
 tf('q4', 'inference', 'Enligt Rawls är all ojämlikhet fel.', False,
    'Ojämlikhet kan accepteras bara om den också hjälper dem som har det sämst.',
    'ロールズによれば、もっとも{恵|めぐ}まれない{人|ひと}の{助|たす}けにもなるなら、{不平等|ふびょうどう}は{受|う}け{入|い}れられます。'),
 tf('q5', 'detail', 'Barnbarnen delade pengarna lika.', True,
    'De delade lika, men Sara och Ali bjöd varandra på glass.',
    '{孫|まご}たちはお{金|かね}を{均等|きんとう}に{分|わ}けました。'),
 ])
conv = ('Ni pratar om rättvisa och jämlikhet i familjen och i samhället.',
 ['Är det mest rättvist att dela lika, efter behov eller efter vad man förtjänar?', 'Vilket samhälle skulle du välja bakom okunnighetens slöja?',
  'Har alla barn lika möjligheter i ditt land?', 'Var ser du diskriminering i samhället i dag?'])
fo(243, 'rattvisa-och-jamlikhet', 'Rättvisa och jämlikhet', '{正義|せいぎ}と{平等|びょうどう}',
   'Lär dig tala om olika sätt att dela rättvist och om Rawls okunnighetens slöja.',
   '{公正|こうせい}な{分|わ}け{方|かた}のいろいろな{考|かんが}え{方|かた}や、ロールズの「{無知|むち}のヴェール」について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['filosofi', 'etik'],
   factSources=[
    ('Inom filosofin brukar man skilja mellan att fördela efter behov, efter förtjänst eller i lika delar.', 'Nationalencyklopedin, uppslagsordet rättvisa', 'aldrig'),
    ('John Rawls (1921–2002) var en amerikansk filosof. I A Theory of Justice (1971) beskriver han tankeexperimentet med okunnighetens slöja och differensprincipen, som säger att ojämlikhet bara kan godtas om den gynnar de sämst ställda.', 'Nationalencyklopedin, uppslagsordet Rawls, John', 'aldrig'),
    ('Mormors pengar och barnbarnen i texten är en påhittad vardagsscen.', 'påhittad scen', 'aldrig')])
