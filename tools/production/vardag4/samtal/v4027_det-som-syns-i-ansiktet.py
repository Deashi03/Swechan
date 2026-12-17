import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Sakis födelsedag', [
 'Saki fyller trettio och har bjudit hem några vänner på middag. Hon har ett inbjudande leende när gästerna kommer, och alla är på gott humör.',
 'Men Sofias pojkvän Oskar är taktlös. Han frågar varför Saki fortfarande inte har något fast jobb. Saki svarar kort och lite avvisande. Hon ler, men leendet är påklistrat. Det står skrivet i ansiktet på henne att hon är förnärmad.',
 'Sofia ser det och byter snabbt ämne. Hon tar fram mobilen och spelar upp ett gammalt röstmeddelande från en resa som de gjorde tillsammans. Alla skrattar, och till och med Saki ser road ut.',
 'Senare på kvällen ser Saki att hon har två missade samtal från sin mamma i Japan. Hon skickar ett meddelande: ”Tack, jag ringer i morgon!”',
 'Efter några sekunder kommer det upp en pratbubbla med tre små prickar. Mamma skriver. Sedan kommer en bild på en tårta och ett grattis.'],
 [ch('q1', 'detail', 'Hur ser Saki ut när gästerna kommer?', ['Hon har ett inbjudande leende.', 'Hon ser förnärmad ut.', 'Hon ser trött ut.', 'Hon har ett påklistrat leende.'],
     'Hon har ett inbjudande leende när gästerna kommer, och alla är på gott humör.', 'お{客|きゃく}さんが{来|く}ると、サキは{感|かん}じのよい{笑顔|えがお}で{迎|むか}えます。'),
  ch('q2', 'usage', 'Varför säger man att Oskar är taktlös?', ['Han frågar om något som gör Saki ledsen.', 'Han kommer för sent.', 'Han glömmer att ringa.', 'Han skrattar för högt.'],
     'Han frågar varför Saki fortfarande inte har något fast jobb.', 'オスカルは、サキの{気持|きも}ちを{考|かんが}えずに、{仕事|しごと}について{聞|き}いてしまいます。'),
  tf('q3', 'inference', 'Saki är glad över Oskars fråga.', False,
     'Det står skrivet i ansiktet på henne att hon är förnärmad.', 'サキが{気分|きぶん}を{害|がい}していることは、{顔|かお}にはっきり{出|で}ています。'),
  tf('q4', 'detail', 'Sofia spelar upp ett röstmeddelande för att byta ämne.', True,
     'Hon tar fram mobilen och spelar upp ett gammalt röstmeddelande från en resa som de gjorde tillsammans.', 'ソフィアは{話題|わだい}を{変|か}えるために、{昔|むかし}の{旅行|りょこう}のときの{音声|おんせい}メッセージを{再生|さいせい}します。'),
  ch('q5', 'detail', 'Vem har Saki missade samtal från?', ['Sin mamma', 'Sofia', 'Oskar', 'Sin chef'],
     'Senare på kvällen ser Saki att hon har två missade samtal från sin mamma i Japan.', 'サキには、{日本|にほん}にいるお{母|かあ}さんからの{不在着信|ふざいちゃくしん}が2{件|けん}あります。')])
conv = ('Du pratar med en vän om hur man ser vad andra känner.',
 ['Hur märker du att ett leende inte är äkta?', 'Vad gör du om någon på en fest säger något taktlöst?',
  'Står det skrivet i ansiktet på dig när du är arg eller ledsen?', 'Vilka frågor är taktlösa i Japan men inte i Sverige, eller tvärtom?'])
v4(27, 'det-som-syns-i-ansiktet', 'Det som syns i ansiktet', '{顔|かお}に{出|で}る{気持|きも}ち',
   'Lär dig beskriva hur människor ser ut och reagerar när de blir glada, sårade eller vill byta ämne i ett samtal.',
   '{会話|かいわ}の{中|なか}で、{人|ひと}がうれしいとき、{傷|きず}ついたとき、{話題|わだい}を{変|か}えたいときにどんな{表情|ひょうじょう}や{反応|はんのう}をするかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samtal', 'ansiktsuttryck', 'känslor'])
