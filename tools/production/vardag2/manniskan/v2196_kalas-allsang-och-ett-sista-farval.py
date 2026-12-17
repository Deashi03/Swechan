import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bonusbarn.1', explanation={'sv': 'Bonusbarn är ett vänligt och vardagligt ord för barnet till ens partner. Förr använde man oftast ett annat ord, men många tyckte att det lät negativt. Med bonusbarn vill man säga att barnet är något extra och bra. På samma sätt säger man bonusförälder.',
 'ja': '「bonusbarn」は、パートナーの{子|こ}どもを{表|あらわ}す、くだけたやさしい{言葉|ことば}です。{昔|むかし}はよく{別|べつ}の{言葉|ことば}（styvbarn）を{使|つか}っていましたが、{否定的|ひていてき}に{聞|き}こえると{感|かん}じる{人|ひと}が{多|おお}くいました。「bonus」という{言葉|ことば}で、その{子|こ}がおまけのようなうれしい{存在|そんざい}だと{伝|つた}えます。{同|おな}じように「bonusförälder」とも{言|い}います。'})

reading = ('Kalas och farväl', [
 'I somras fyllde Emmas farmor nittio år. Hela familjen kom på kalas, och barnen kalasade på tårta och glass. Alla barn fick en godispåse när de gick hem. Efter middagen blev det allsång, och farmor sjöng högst av alla.',
 'Emma var hemma från sitt sabbatsår i Australien just då. – Jag är så glad att du kom, sa farmor. Emmas pappa hade med sig sin nya fru och hennes son Albin. Albin är pappans bonusbarn, och farmor behandlade honom som ett av sina egna barnbarn.',
 'I oktober gick farmor bort. Hon somnade in lugnt en natt. Begravningen var i den gamla kyrkan, och många hade skickat en krans.',
 'Efter begravningen var det minnesstund med kaffe och smörgåsar. Emmas pappa läste minnesord som han hade skrivit själv. Han berättade om kalaset och om hur farmor sjöng.',
 'Farmor ligger nu bredvid farfar, och på gravstenen står båda namnen. Farmors bästa vän ville inte ha en egen grav. Hennes aska finns i en minneslund. I början av november brukar Emma tända ljus för dem båda.'],
 [ch('q1', 'detail', 'Hur gammal blev farmor i somras?', ['Nittio år', 'Åttio år', 'Sjuttio år', 'Hundra år'],
     'I somras fyllde Emmas farmor nittio år.', '{夏|なつ}に、エマのおばあさんは90{歳|さい}になりました。'),
  ch('q2', 'usage', 'Vad betyder det att barnen kalasade på tårta?', ['De åt mycket och hade roligt', 'De bakade tårtan', 'De sålde tårtan', 'De sjöng om tårtan'],
     'Hela familjen kom på kalas, och barnen kalasade på tårta och glass.', '「kalasa」は、パーティーのようにおいしいものをたくさん{食|た}べて{楽|たの}しむことです。'),
  tf('q3', 'detail', 'Albin är son till Emmas pappas nya fru.', True,
     'Emmas pappa hade med sig sin nya fru och hennes son Albin.', 'アルビンはお{父|とう}さんの{新|あたら}しい{妻|つま}の{息子|むすこ}で、お{父|とう}さんにとっての「bonusbarn」です。'),
  ch('q4', 'inference', 'Varför berättade pappa om kalaset i sina minnesord?', ['Det var ett fint minne av farmor', 'Han hade glömt begravningen', 'Han ville ha ett nytt kalas', 'Farmor hade bett honom'],
     'Han berättade om kalaset och om hur farmor sjöng.', '{誕生日|たんじょうび}のパーティーで{歌|うた}うおばあさんは、すてきな{思|おも}い{出|で}だったからです。'),
  tf('q5', 'detail', 'Farmors aska finns i en minneslund.', False,
     'Farmor ligger nu bredvid farfar, och på gravstenen står båda namnen.', 'おばあさんはおじいさんの{隣|となり}に{眠|ねむ}っていて、{墓石|ぼせき}には{二人|ふたり}の{名前|なまえ}があります。{共同|きょうどう}の{散骨場|さんこつじょう}にあるのは、{親友|しんゆう}の{遺灰|いはい}です。'),
 ])
conv = ('Ni pratar om fester och om att ta farväl i familjen.',
 ['Hur firar man en stor födelsedag i din familj?', 'Är allsång vanligt på fester i Japan?',
  'Vad händer efter en begravning i Japan?', 'Vad tycker du om att ta ett sabbatsår?'])
v2(196, 'kalas-allsang-och-ett-sista-farval', 'Kalas, allsång och ett sista farväl', 'お{祝|いわ}い、みんなで{歌|うた}うこと、{最後|さいご}のお{別|わか}れ',
   'Lär dig berätta om ett födelsedagskalas och om en svensk begravning, med minnesstund, grav och minneslund.',
   '{誕生日|たんじょうび}のパーティーや、{故人|こじん}を{偲|しの}ぶ{会|かい}・お{墓|はか}・{共同|きょうどう}の{散骨場|さんこつじょう}のあるスウェーデンの{葬式|そうしき}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['familj', 'högtider', 'begravning'])
