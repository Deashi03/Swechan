import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Det som blir kvar efter en supernova', [
 'År 1054 såg astronomer i Kina en ny stjärna på himlen. Den var så ljus att man kunde se den på dagen i flera veckor. I gamla kinesiska och japanska krönikor kallas en sådan stjärna en gäststjärna, eftersom den kommer, stannar en tid och sedan försvinner. I dag vet vi att det var en supernova, en stor stjärna som dog i en enorm explosion.',
 'På samma plats på himlen ser man i dag Krabbnebulosan, en supernovarest som har vuxit i nästan tusen år. Gasen i den innehåller grundämnen som har bildats i stjärnan, och de sprids ut i rymden. Ur sådant stjärnstoft kan nya stjärnor och planeter bildas. Också järnet i vårt blod och kalciumet i våra ben har en gång bildats i stjärnor.',
 'I mitten av Krabbnebulosan finns en neutronstjärna. Den är bara ungefär tjugo kilometer stor, men den har mer massa än solen. En sked av dess materia skulle väga flera miljarder ton. Stjärnan roterar ungefär trettio gånger i sekunden och skickar ut strålar av radiovågor. Varje gång strålen träffar jorden, tar man emot en kort signal. En sådan stjärna kallas en pulsar.',
 'Om stjärnan var mycket stor, kan det i stället bli ett svart hål. För att komma bort från en planet eller en stjärna måste man ha en viss fart, flykthastigheten. Från jorden är den ungefär elva kilometer i sekunden. Runt ett svart hål är flykthastigheten högre än ljusets hastighet. Gränsen där det händer kallas händelsehorisonten. Det som kommer innanför den kan aldrig komma ut igen.',
 'Ett svart hål är alltså osynligt. Men man kan se det indirekt. Gas som faller mot hålet bildar en platt ring, en ackretionsskiva, som snurrar runt hålet och blir så het att den lyser starkt. År 2019 visade forskarna den första bilden av en sådan ring runt ett svart hål.'],
 [ch('q1', 'usage', 'Varför kallades den nya stjärnan år 1054 en gäststjärna?', ['Den kom, stannade en tid och försvann', 'Den kom från en annan galax', 'Den syntes bara i Japan', 'Den var en planet'],
     'I gamla kinesiska och japanska krönikor kallas en sådan stjärna en gäststjärna, eftersom den kommer, stannar en tid och sedan försvinner.', '{現|あらわ}れてしばらくとどまり、やがて{消|き}えるので、{古|ふる}い{年代記|ねんだいき}では「{客星|かくせい}」と{呼|よ}ばれました。'),
  tf('q2', 'detail', 'Järnet i vårt blod har en gång bildats i stjärnor.', True,
     'Också järnet i vårt blod och kalciumet i våra ben har en gång bildats i stjärnor.', 'わたしたちの{血|ち}の{中|なか}の{鉄|てつ}や{骨|ほね}のカルシウムも、かつて{星|ほし}の{中|なか}でつくられました。'),
  ch('q3', 'detail', 'Hur ofta roterar neutronstjärnan i Krabbnebulosan?', ['Ungefär trettio gånger i sekunden', 'En gång om dagen', 'En gång om året', 'Tusen gånger i sekunden'],
     'Stjärnan roterar ungefär trettio gånger i sekunden och skickar ut strålar av radiovågor.', 'その{星|ほし}は1{秒|びょう}に{約|やく}30{回|かい}{回転|かいてん}し、{電波|でんぱ}のビームを{出|だ}しています。'),
  ch('q4', 'inference', 'Varför kan inte ljus komma ut från ett svart hål?', ['Flykthastigheten är högre än ljusets hastighet', 'Hålet är för kallt', 'Ackretionsskivan stoppar ljuset', 'Det finns inget ljus i rymden'],
     'Runt ett svart hål är flykthastigheten högre än ljusets hastighet.', 'ブラックホールのまわりでは、{脱出速度|だっしゅつそくど}が{光|ひかり}の{速|はや}さより{大|おお}きいからです。'),
  tf('q5', 'detail', 'Ackretionsskivan runt ett svart hål är kall och mörk.', False,
     'Gas som faller mot hålet bildar en platt ring, en ackretionsskiva, som snurrar runt hålet och blir så het att den lyser starkt.', '{降着円盤|こうちゃくえんばん}はとても{熱|あつ}くなり、{強|つよ}く{光|ひか}ります。')])
conv = ('Ni pratar om supernovor, pulsarer och svarta hål.',
 ['Vad tycker du om att vi själva består av stjärnstoft?', 'Varför tror du att gamla krönikor är viktiga för astronomer i dag?',
  'Vad skulle hända om man kom nära ett svart hål, tror du?', 'Vilka frågor om universum skulle du vilja ha svar på?'])
fd(498, 'supernovor-och-svarta-hal', 'Supernovor och svarta hål', '{超新星|ちょうしんせい}とブラックホール',
   'Lär dig förklara vad som blir kvar efter en supernova, hur neutronstjärnor och svarta hål fungerar och hur man kan se det som är osynligt.',
   '{超新星|ちょうしんせい}のあとに{何|なに}が{残|のこ}るか、{中性子星|ちゅうせいしせい}やブラックホールのしくみ、そして{目|め}に{見|み}えないものをどうやって{見|み}るかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'stjärnor'])
