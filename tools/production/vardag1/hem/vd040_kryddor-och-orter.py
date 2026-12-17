import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kanel.1', examples=[{'sv': 'Det finns kanel i bullarna.', 'ja': 'その{甘|あま}いパンにはシナモンが{入|はい}っています。'}])
reading = ('Örter i fönstret', [
 'Aiko har gjort en liten trädgård i fönstret i köket. Där står fem krukor med olika örter. – Färska örter är bäst, säger hon.',
 'Erik lagar fisk med potatis. Han tar lite gräslök från fönstret och klipper den över potatisen. – Fisk, potatis och gräslök är typiskt svenskt, säger han.',
 'Sedan tittar de på alla kryddor de har i köket. Det finns salt och peppar, men också kanel, kardemumma, ingefära och chili.',
 '– I Sverige har man kardemumma och kanel i bröd, säger Erik. – I Japan har vi mer ingefära, säger Aiko. Och ibland chili, men inte så mycket.',
 'I köket finns också en liten påse saffran. – Den var mycket dyr, säger Erik. Vi ska baka gult bröd med den i december.',
 'Efter maten äter de glass. Erik väljer vanilj, men Aiko vill ha kanel på sin.'],
 [ch('q1', 'detail', 'Var odlar Aiko örterna?', ['I krukor i fönstret i köket', 'I trädgården bakom huset', 'På balkongen', 'I skogen'],
     'Där står fem krukor med olika örter.', '{台所|だいどころ}の{窓|まど}に、ハーブの{鉢|はち}が5つあります。'),
  ch('q2', 'detail', 'Vad tar Erik från fönstret?', ['Gräslök', 'Ingefära', 'Kanel', 'Peppar'],
     'Han tar lite gräslök från fönstret och klipper den över potatisen.', '{窓|まど}からチャイブを{取|と}って、じゃがいもの{上|うえ}に{切|き}ってかけます。'),
  tf('q3', 'usage', 'Kanel och kardemumma är kryddor.', True,
     'Det finns salt och peppar, men också kanel, kardemumma, ingefära och chili.', 'シナモンもカルダモンも、{台所|だいどころ}にあるスパイスです。'),
  ch('q4', 'detail', 'Vad ska de göra med saffranen?', ['Baka gult bröd i december', 'Ha den i fisken', 'Ha den på glassen', 'Ge den till en vän'],
     'Vi ska baka gult bröd med den i december.', '12{月|がつ}にサフランで{黄色|きいろ}いパンを{焼|や}くつもりです。'),
  tf('q5', 'inference', 'Aiko tycker att kanel passar till glass.', True,
     'Erik väljer vanilj, men Aiko vill ha kanel på sin.', 'アイコはアイスにシナモンをかけたいと{思|おも}っています。')])
conv = ('Ni pratar om kryddor och örter: vilka du har hemma, vilka som är typiska för svensk och japansk mat, och om du odlar något själv.',
 ['Vilka kryddor använder du mest?', 'Vilka kryddor eller örter är typiska för japansk mat?',
  'Har du smakat svenskt bröd med kardemumma eller saffran?', 'Odlar du örter hemma? Vilka skulle du vilja odla?'])
vd(40, 'kryddor-och-orter', 'Kryddor och örter', 'スパイスとハーブ',
   'Lär dig prata om kryddor och örter i maten och säga vilken smak du tycker om.',
   '{料理|りょうり}に{使|つか}うスパイスやハーブについて{話|はな}し、どんな{味|あじ}が{好|す}きかを{言|い}えるようになります。',
   'A2', reading, conv, tags=['mat', 'kryddor'])
