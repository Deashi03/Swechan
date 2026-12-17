import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.läskunnig.1', explanation={'sv': 'Den som är läskunnig kan läsa, och ordet används ofta när man talar om hur många i ett land som kan läsa och skriva. Motsatsen är att inte kunna läsa alls. Substantivet är läskunnighet.',
    'ja': '「läskunnig」は{字|じ}が{読|よ}めることで、ある{国|くに}で{読|よ}み{書|か}きのできる{人|ひと}がどれくらいいるかを{話|はな}すときによく{使|つか}います。{反対|はんたい}は、{字|じ}がまったく{読|よ}めないことです。{名詞|めいし}は「läskunnighet（{識字|しきじ}）」です。'})
fix('s.julkrubba.1', defSv='Små figurer som visar när Jesus föddes bland djuren: Maria, Josef, barnet, djur och de vise männen.')

reading = ('Från psalmbok till julotta', [
 'På 1800-talet var nästan alla svenskar läskunniga. Många hade en egen psalmbok och en bibel hemma. Nästan alla ungdomar gick också till konfirmation, och länge fick man inte gifta sig utan konfirmation.',
 'Samtidigt växte väckelserörelser fram. Människor träffades i hemmen för att läsa Bibeln och be tillsammans, fast det länge var förbjudet att hålla sådana möten utan präst. Ur väckelserörelserna kom frikyrkorna, där medlemmarna själva väljer att gå med.',
 'I dag är Svenska kyrkan inte längre en statskyrka, men ungefär hälften av alla svenskar är medlemmar. Medlemmarna betalar en kyrkoavgift varje år tillsammans med skatten.',
 'Kyrkoåret börjar inte den 1 januari utan på första advent, fyra söndagar före jul. Då tänder många det första av fyra ljus, och sedan tänder man ett ljus till varje söndag fram till jul.',
 'Till jul ställer många fram en julkrubba med små figurer av Maria, Josef, barnet och djuren. Tidigt på juldagens morgon går en del till julottan. Förr började den klockan fyra eller fem, och folket kom genom snön till en kyrka full av levande ljus.',
 ], [
 ch('q1', 'detail', 'När börjar kyrkoåret?', ['På första advent', 'Den 1 januari', 'På juldagen', 'På påsk'],
    'Kyrkoåret börjar inte den 1 januari utan på första advent, fyra söndagar före jul.',
    '{教会暦|きょうかいれき}は1{月|がつ}1{日|にち}ではなく、アドベントの{第一|だいいち}{日曜日|にちようび}に{始|はじ}まります。'),
 ch('q2', 'usage', 'Vad betyder det att nästan alla svenskar var läskunniga?', ['De kunde läsa', 'De var kristna', 'De sjöng i kyrkan', 'De bodde i städer'],
    'På 1800-talet var nästan alla svenskar läskunniga.',
    '「läskunnig」は{字|じ}が{読|よ}めるという{意味|いみ}です。'),
 tf('q3', 'detail', 'Julottan hålls sent på kvällen.', False,
    'Tidigt på juldagens morgon går en del till julottan.',
    'ユールオッタはクリスマス{当日|とうじつ}の{朝|あさ}{早|はや}くに{行|おこな}われます。'),
 ch('q4', 'inference', 'Hur skiljer sig en frikyrka från Svenska kyrkan enligt texten?', ['Medlemmarna väljer själva att gå med', 'Den har en påve', 'Den hör till staten', 'Den firar inte jul'],
    'Ur väckelserörelserna kom frikyrkorna, där medlemmarna själva väljer att gå med.',
    '{自由教会|じゆうきょうかい}では、{会員|かいいん}が{自分|じぶん}で{入|はい}ることを{選|えら}びます。'),
 tf('q5', 'inference', 'Väckelserörelserna följde alltid de regler som fanns.', False,
    'Människor träffades i hemmen för att läsa Bibeln och be tillsammans, fast det länge var förbjudet att hålla sådana möten utan präst.',
    '{牧師|ぼくし}のいない{集会|しゅうかい}は{長|なが}い{間|あいだ}{禁止|きんし}されていましたが、{人々|ひとびと}は{家|いえ}で{集|あつ}まりました。'),
 ])
conv = ('Ni pratar om kyrkans högtider och traditioner i Sverige.',
 ['Har du varit med om advent, lucia eller julotta i Sverige? Hur var det?', 'Varför tror du att många svenskar är medlemmar i kyrkan fast de inte går dit så ofta?',
  'Vilka högtider firar man i ditt land, och vad gör man då?', 'Vad tycker du om att man betalar kyrkoavgift med skatten?'])
fo(175, 'kyrkoliv-i-sverige-forr-och-nu', 'Kyrkoliv i Sverige förr och nu', 'スウェーデンの{教会|きょうかい}の{暮|く}らし　{昔|むかし}と{今|いま}',
   'Lär dig berätta hur kyrkan präglade svenskarnas liv på 1800-talet och förklara hur kyrkoåret och julens traditioner ser ut i dag.',
   '19{世紀|せいき}に{教会|きょうかい}がスウェーデンの{人々|ひとびと}の{暮|く}らしにどう{影響|えいきょう}したかを{話|はな}し、{今|いま}の{教会暦|きょうかいれき}とクリスマスの{伝統|でんとう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'högtider'],
   factSources=[('Konventikelplakatet förbjöd 1726–1858 religiösa möten utan präst; frikyrkorna växte fram ur 1800-talets väckelserörelser.', 'Nationalencyklopedin, artiklarna konventikelplakatet och frikyrka', 'aldrig'),
    ('Ungefär hälften av Sveriges befolkning är medlemmar i Svenska kyrkan och betalar kyrkoavgift via skattsedeln.', 'Svenska kyrkan, statistik om medlemmar (svenskakyrkan.se)', 'årligen')])
