import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Klar för bröllopet', [
 'På lördag ska Markus gå på sin systers bröllop. Han har köpt en ny mörk kostym, men på fredagskvällen märker han att det fattas en del småsaker.',
 'Byxorna är lite stora. Han letar efter ett bälte, men det enda han har är brunt och har ett stort spänne som inte passar till kostymen. Hans pappa Lars lånar ut sina svarta hängslen i stället. – De syns inte under kavajen, säger han.',
 'Den nya skjortan har inga knappar på ärmarna, bara hål. – Du behöver manschettknappar, säger Lars och ger honom ett par blanka knappar som han själv fick av sin pappa. Han ger honom också en slipsnål av silver.',
 'Markus vill inte ha en stor plånbok i fickan. Han lägger bankkortet och busskortet i en tunn korthållare. Mobilen har ett tjockt, gult mobilskal, så han tar av det för en kväll. Solglasögonen lägger han i fodralet.',
 'Sist tar han nyckelknippan. Den är tung och låter när han går. Han tar bara av nyckeln till lägenheten och sätter den på en liten nyckelring. – Nu är jag klar, säger han och ler.',
 ], [
  ch('q1', 'detail', 'Varför använder Markus inte sitt bälte?', ['Spännet passar inte till kostymen.', 'Bältet är för litet.', 'Han har tappat det.', 'Hans pappa vill ha det.'],
     'Han letar efter ett bälte, men det enda han har är brunt och har ett stort spänne som inte passar till kostymen.', '{持|も}っているベルトは{茶色|ちゃいろ}で、バックルが{大|おお}きく、スーツに{合|あ}いません。'),
  ch('q2', 'usage', 'Vad håller uppe Markus byxor på bröllopet?', ['Hängslen', 'Ett bälte', 'En slipsnål', 'Ett spänne'],
     'Hans pappa Lars lånar ut sina svarta hängslen i stället.', 'お{父|とう}さんの{黒|くろ}いサスペンダーでズボンを{支|ささ}えます。'),
  tf('q3', 'inference', 'Skjortan behöver manschettknappar eftersom den inte har knappar på ärmarna.', True,
     'Den nya skjortan har inga knappar på ärmarna, bara hål.', 'シャツの{袖|そで}にはボタンがなく{穴|あな}だけなので、カフスボタンが{必要|ひつよう}です。'),
  tf('q4', 'detail', 'Markus har mobilskalet på under bröllopet.', False,
     'Mobilen har ett tjockt, gult mobilskal, så han tar av det för en kväll.', 'マルクスはその{夜|よる}だけ、{厚|あつ}くて{黄色|きいろ}いスマホケースを{外|はず}します。'),
  ch('q5', 'detail', 'Vad gör Markus med nyckelknippan?', ['Han tar bara med en nyckel på en liten ring.', 'Han ger den till sin pappa.', 'Han lägger den i fodralet.', 'Han tar med hela.'],
     'Han tar bara av nyckeln till lägenheten och sätter den på en liten nyckelring.', '{部屋|へや}のカギだけを{外|はず}して、{小|ちい}さなキーホルダーにつけます。'),
 ])
conv = ('Ni pratar om små saker som man har på sig och i fickorna.',
 ['Vad har du alltid med dig när du går hemifrån?', 'Har du ett bälte eller hängslen? När använder du dem?', 'Hur många nycklar har du på din nyckelknippa?', 'Vad har man på sig på ett bröllop i Japan och i Sverige?'])
v3(218, 'balten-och-sma-tillbehor', 'Bälten och små tillbehör', 'ベルトと{小物|こもの}',
   'Lär dig berätta om små saker som du har på dig eller i fickan, och vad de är till för.',
   '{身|み}につけたりポケットに{入|い}れたりする{小物|こもの}と、その{使|つか}い{道|みち}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'tillbehör'])
