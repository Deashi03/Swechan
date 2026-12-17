import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Grönsaker till middagen', [
 'Det är lördag, och Aiko och Erik går till en liten affär för att köpa grönsaker. Mannen i affären säljer mat som han själv har odlat.',
 'Först köper de potatis och morötter. – Är potatisen färsk? frågar Aiko. – Ja, vi tog upp den från jorden i går, säger mannen.',
 'Sedan tittar de på tomater, gurka och paprika. Paprikorna är röda, gula och gröna. Aiko väljer en röd paprika och två tomater. Erik tar en gurka och en stor kål.',
 'Längre in i affären finns lök och vitlök. Erik tar två lökar. – Och vitlök, säger Aiko. Utan vitlök blir maten inte god. Till sist köper de en påse ärtor till barnen.',
 'Hemma skalar Erik potatisen och morötterna. Aiko skär lök och gråter lite. Mia äter en morot rå. – Morötter är goda även när de är råa, säger hon. Men Leo tittar på ärtorna. – Måste jag äta dem? frågar han.'],
 [ch('q1', 'inference', 'Varför är potatisen färsk?', ['Den kom upp ur jorden i går.', 'Den har legat i en påse länge.', 'Erik har odlat den själv.', 'Den kommer från Japan.'],
     '– Ja, vi tog upp den från jorden i går, säger mannen.', '{昨日|きのう}{土|つち}から{掘|ほ}り{出|だ}したばかりだからです。'),
  ch('q2', 'detail', 'Vilka grönsaker väljer Aiko?', ['En röd paprika och två tomater', 'En gurka och en kål', 'Lök och ärtor', 'Potatis och vitlök'],
     'Aiko väljer en röd paprika och två tomater.', 'アイコは{赤|あか}いパプリカ1つとトマト2つを{選|えら}びます。'),
  tf('q3', 'usage', 'Mia äter moroten rå. Det betyder att hon har kokat den först.', False,
     'Mia äter en morot rå.', 'rå は「ゆでたり{焼|や}いたりしていない」という{意味|いみ}です。ミアはにんじんをそのまま{食|た}べます。'),
  ch('q4', 'detail', 'Vad tycker Aiko om vitlök?', ['Maten blir inte god utan den.', 'Den är för stark.', 'Barnen ska äta den.', 'Den är för dyr.'],
     'Utan vitlök blir maten inte god.', 'にんにくがないと{料理|りょうり}がおいしくならない、とアイコは{言|い}います。'),
  tf('q5', 'inference', 'Leo vill gärna äta ärtorna.', False,
     '– Måste jag äta dem? frågar han.', 'レオは「{食|た}べなきゃだめ？」と{聞|き}いています。グリーンピースが{好|す}きではないようです。')])
conv = ('Ni pratar om grönsaker: vilka du tycker om och inte tycker om, vilka grönsaker som är vanliga i Sverige och i Japan, och om du har odlat något själv.',
 ['Vilka grönsaker äter du oftast, och vilka tycker du inte om?', 'Vilka grönsaker är vanliga i Japan men ovanliga i Sverige, eller tvärtom?',
  'Äter du hellre grönsaker råa eller kokta?', 'Har du odlat grönsaker? Vad skulle du vilja odla?'])
vd(6, 'vanliga-gronsaker', 'Vanliga grönsaker', 'よく{食|た}べる{野菜|やさい}',
   'Lär dig säga vilka grönsaker du köper och äter, och beskriva hur de ser ut och smakar.',
   '{買|か}ったり{食|た}べたりする{野菜|やさい}の{名前|なまえ}を{言|い}い、その{見|み}た{目|め}や{味|あじ}を{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['mat', 'vardag', 'matlagning'])
