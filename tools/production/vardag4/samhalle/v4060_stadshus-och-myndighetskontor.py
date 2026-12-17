import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Hjälp till pappa', [
 'Saras pappa Per är 84 år och bor ensam. Han klarar sig inte längre så bra själv, och Sara vill att han ska få hemtjänst.',
 'Hon ringer kommunens kontaktcenter, men telefontiden är slut för dagen. Nästa morgon går hon i stället till medborgarkontoret i centrum. Där tar hon en kölapp och väntar en kvart.',
 'En kommunvägledare hjälper henne. – Din pappa kan ansöka om hemtjänst på nätet med e-legitimation, säger han. Sedan kommer en biståndshandläggare hem till honom och pratar om vad han behöver hjälp med. Enligt vår servicegaranti ska ni få svar inom två veckor.',
 '– Pappa har ingen e-legitimation, säger Sara. – Då kan han skicka ansökan på papper eller ringa oss, svarar kommunvägledaren. Svaret kommer med vanlig post, eftersom han inte har någon digital brevlåda.',
 'Innan Sara går frågar hon om en sak till. Lampan på gatan utanför pappas hus har varit trasig i en månad. – Den kan du felanmäla på vår webbplats, säger kommunvägledaren. Det tar bara några minuter.'],
 [ch('q1', 'detail', 'Varför går Sara till medborgarkontoret?', ['Telefontiden var slut när hon ringde.', 'Hon behöver en e-legitimation.', 'Hennes pappa vill flytta.', 'Hon ska felanmäla sin lägenhet.'],
     'Hon ringer kommunens kontaktcenter, men telefontiden är slut för dagen.', '{電話|でんわ}したとき、コンタクトセンターの{受付時間|うけつけじかん}が{終|お}わっていたからです。'),
  tf('q2', 'detail', 'Sara behöver inte vänta på medborgarkontoret.', False,
     'Där tar hon en kölapp och väntar en kvart.', 'サラは{整理券|せいりけん}を{取|と}って、15{分|ふん}{待|ま}ちます。'),
  ch('q3', 'usage', 'Vem kommer hem till Per och pratar om vilken hjälp han behöver?', ['En biståndshandläggare', 'En kommunvägledare', 'Personalen på kontaktcentret', 'En läkare'],
     'Sedan kommer en biståndshandläggare hem till honom och pratar om vad han behöver hjälp med.', '{審査担当|しんさたんとう}の{職員|しょくいん}がペールの{家|いえ}に{来|き}て、どんな{手助|てだす}けが{必要|ひつよう}かを{話|はな}し{合|あ}います。'),
  tf('q4', 'inference', 'Per får svaret om hemtjänsten på papper.', True,
     'Svaret kommer med vanlig post, eftersom han inte har någon digital brevlåda.', 'ペールにはデジタル{郵便受|ゆうびんう}けがないので、{返事|へんじ}は{普通|ふつう}の{郵便|ゆうびん}で{届|とど}きます。'),
  ch('q5', 'usage', 'Vad kan Sara göra med den trasiga lampan?', ['Felanmäla den på kommunens webbplats', 'Ta en kölapp', 'Ringa biståndshandläggaren', 'Laga den själv'],
     '– Den kan du felanmäla på vår webbplats, säger kommunvägledaren.', '{壊|こわ}れた{街灯|がいとう}は、{市|し}のウェブサイトで{故障|こしょう}を{届|とど}け{出|で}ることができます。')])
conv = ('Du pratar med en vän om att få hjälp av kommunen.',
 ['Har du ringt eller besökt kommunen? Vad gällde det?', 'Vad tycker du om att få brev från myndigheter i en digital brevlåda?',
  'Vilka problem har du felanmält, hemma eller ute?', 'Hur får äldre människor hjälp i hemmet i Japan?'])
v4(60, 'stadshus-och-myndighetskontor', 'Stadshus och myndighetskontor', '{市役所|しやくしょ}と{役所|やくしょ}の{窓口|まどぐち}',
   'Lär dig hur du får hjälp av kommunen i telefon, på nätet och på ett kontor, till exempel när en äldre förälder behöver stöd.',
   '{年|とし}をとった{親|おや}に{支援|しえん}が{必要|ひつよう}なときなどに、{電話|でんわ}、インターネット、{窓口|まどぐち}で{自治体|じちたい}の{手助|てだす}けを{受|う}ける{方法|ほうほう}がわかるようになります。',
   'B2', reading, conv, tags=['samhälle', 'kommunen', 'service'])
