import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.julmarknad.1', examples=[{'sv': 'På julmarknaden köpte vi ljus och julmat.', 'ja': 'クリスマスマーケットで、ろうそくとクリスマスの{食|た}べ{物|もの}を{買|か}いました。'}])
fix('s.fantastisk.2', defSv='Som inte finns på riktigt, utan bara i fantasin.')
reading = ('Ingrids resedagbok', [
 'Ingrid skriver alltid i en resedagbok när hon reser. I våras var hon och Lars i Spanien i en vecka. Hemma läser hon dagboken igen, och många fina minnen kommer tillbaka.',
 'På lördagen gick de på en stor loppmarknad. Där sålde vanliga människor gamla saker: kläder, böcker, lampor och porslin. Ingrid hittade en vacker blå kopp för bara två euro. – Ett riktigt fynd! skrev hon i dagboken.',
 'Det var trångt mellan stånden. Plötsligt märkte Lars att hans plånbok var borta. En ficktjuv hade tagit den. Ingrid försökte behålla lugnet. De ringde banken och spärrade kortet, och sedan gick de till polisen.',
 'Vid stranden ville en man ha tio euro för en liten flaska vatten. – Vilket ockerpris! sa Lars. De köpte vatten i en affär i stället.',
 'Hemma i Sverige berättar Ingrid om resan för sina vänner. Hennes reseberättelse handlar mest om den fantastiska maten och om den blå koppen, inte om plånboken. I december ska hon och Lars gå på julmarknad i Gamla stan. Där ska hon köpa julklappar till hela familjen.',
 ], [
  ch('q1', 'detail', 'Vad gör Ingrid när hon reser?', ['Hon skriver i en resedagbok', 'Hon målar tavlor', 'Hon köper en ny kopp', 'Hon ringer banken'],
     'Ingrid skriver alltid i en resedagbok när hon reser.', 'イングリッドは{旅行|りょこう}のとき、いつも{旅日記|たびにっき}をつけています。'),
  ch('q2', 'usage', 'Varför kallar Ingrid koppen ett fynd?', ['Den var vacker och kostade lite', 'Den var mycket gammal', 'Hon hittade den på gatan', 'Den kom från Sverige'],
     'Ingrid hittade en vacker blå kopp för bara två euro.', 'きれいなカップがたった2ユーロで{買|か}えたので、{掘|ほ}り{出|だ}し{物|もの}です。'),
  tf('q3', 'detail', 'En ficktjuv tog Ingrids väska.', False,
     'Plötsligt märkte Lars att hans plånbok var borta.', 'すりが{盗|ぬす}んだのは、ラーシュの{財布|さいふ}です。'),
  ch('q4', 'usage', 'Vad menar Lars med ”Vilket ockerpris!”?', ['Att vattnet var alldeles för dyrt', 'Att vattnet var gott', 'Att vattnet var billigt', 'Att mannen var trevlig'],
     'Vid stranden ville en man ha tio euro för en liten flaska vatten.', '{小|ちい}さな{水|みず}のボトルが10ユーロもしたので、{高|たか}すぎると{言|い}っています。'),
  tf('q5', 'inference', 'Plånboken är det viktigaste i Ingrids reseberättelse.', False,
     'Hennes reseberättelse handlar mest om den fantastiska maten och om den blå koppen, inte om plånboken.', 'イングリッドの{旅|たび}の{話|はなし}は、おもにおいしい{料理|りょうり}と{青|あお}いカップのことで、{財布|さいふ}のことではありません。'),
 ])
conv = ('Ni pratar om marknader och om minnen från resor.',
 ['Vilken marknad har du tyckt bäst om, i Sverige eller utomlands?', 'Vad är det bästa fyndet du har gjort?', 'Skriver du dagbok när du reser? Varför eller varför inte?', 'Har något dåligt hänt dig på en resa? Hur gjorde du då?'])
v3(35, 'marknader-och-reseminnen', 'Marknader och reseminnen', '{市場|いちば}と{旅|たび}の{思|おも}い{出|で}',
   'Lär dig berätta om en resa: vad du köpte på marknaden, vad som var bra och dåligt och vad du gör om något går fel.',
   '{旅行|りょこう}について、{市場|いちば}で{買|か}ったもの、よかったことと{悪|わる}かったこと、{困|こま}ったことが{起|お}きたときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['resor', 'kultur', 'handla'])
