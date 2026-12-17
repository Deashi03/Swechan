import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Som systrar', [
 'Lisa kom till Sverige som adoptivbarn när hon var ett år. När hon var fjorton fick familjen ett fosterbarn, Anna, som inte kunde bo hos sin mamma. Anna bodde hos dem i tre år, och flickorna blev som systrar.',
 'När de hade slutat skolan var det dags för båda att flytta hemifrån. Lisa började studera i Lund, och Anna fick ett jobb i Luleå. De ringde ofta i början, men sedan blev det mer och mer sällan. Till slut hade de ingen kontakt alls.',
 'Femton år senare får Anna plötsligt ett livstecken: ett kort meddelande från Lisa. ”Jag tänker ofta på dig. Hur mår du?” Anna blir så glad att hon gråter. Hon vill gärna återuppta kontakten.',
 'Lisa och hennes sambo ska fira sin förlovning på lördag, och Anna är bjuden. Lisa är en fin värdinna. Hon har lagat mat i två dagar, och alla gästerna har det trevligt.',
 'Sent på kvällen sitter de två i köket. – Jag var rädd att du tyckte att jag hade förrått dig, när jag slutade höra av mig, säger Lisa. – Nej, säger Anna. Vi var bara unga och hade mycket att göra. Nu lovar de varandra att hålla vänskapen vid liv.'],
 [ch('q1', 'detail', 'Varför bodde Anna hos Lisas familj?', ['Hon kunde inte bo hos sin mamma', 'Hon studerade i Lund', 'Hon var Lisas kusin', 'Hennes mamma arbetade i Luleå'],
     'När hon var fjorton fick familjen ett fosterbarn, Anna, som inte kunde bo hos sin mamma.', 'アンナは{自分|じぶん}のお{母|かあ}さんと{暮|く}らせなかったので、{里子|さとご}としてリサの{家族|かぞく}のところに{来|き}ました。'),
  tf('q2', 'detail', 'Anna och Lisa hade kontakt hela tiden.', False,
     'Till slut hade de ingen kontakt alls.', '{二人|ふたり}は{最後|さいご}にはまったく{連絡|れんらく}を{取|と}らなくなりました。'),
  ch('q3', 'usage', 'Vad är livstecknet som Anna får?', ['Ett meddelande som visar att Lisa finns och tänker på henne', 'En present', 'Ett paket med mat', 'Ett foto från Lund'],
     'Femton år senare får Anna plötsligt ett livstecken: ett kort meddelande från Lisa.', '「livstecken」は、{元気|げんき}でいることを{知|し}らせる{便|たよ}りです。ここではリサからの{短|みじか}いメッセージです。'),
  ch('q4', 'detail', 'Varför har Lisa fest?', ['Hon och hennes sambo har förlovat sig', 'Hon fyller år', 'Hon har fått ett nytt jobb', 'Hon har flyttat'],
     'Lisa och hennes sambo ska fira sin förlovning på lördag, och Anna är bjuden.', 'リサとパートナーは{婚約|こんやく}のお{祝|いわ}いをするので、アンナを{招待|しょうたい}しました。'),
  tf('q5', 'inference', 'Anna är arg på Lisa för att Lisa slutade höra av sig.', False,
     'Vi var bara unga och hade mycket att göra.', 'アンナは「{若|わか}くて{忙|いそが}しかっただけ」と{言|い}っていて、{怒|おこ}ってはいません。')])
conv = ('Ni pratar om gamla vänner och om att hålla kontakten.',
 ['Har du en vän som är som en syster eller bror för dig?', 'Har du återupptagit kontakten med någon efter lång tid?', 'Hur håller man vänskapen vid liv när man bor långt ifrån varandra?',
  'När flyttade du hemifrån? Hur kändes det?'])
v3(85, 'en-van-som-en-syster', 'En vän som en syster', '{姉妹|しまい}のような{友達|ともだち}',
   'Lär dig berätta om en gammal vänskap, om att tappa kontakten och hitta tillbaka, och om att vara gäst på en fest.',
   '{昔|むかし}からの{友情|ゆうじょう}や、{連絡|れんらく}が{途絶|とだ}えてまたつながること、パーティーに{招|まね}かれることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vänskap', 'familj'])
