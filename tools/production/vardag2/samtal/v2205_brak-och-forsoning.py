import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Dålig stämning på jobbet', [
 'På Aikos jobb är det dålig stämning. Det har varit osämja mellan Karin och Jonas sedan i våras. De bråkar om små saker, till exempel om vem som ska tömma diskmaskinen.',
 'I måndags gick det fel igen. Jonas sa att Karin alltid kommer för sent, och Karin svarade argt. Båda höjde rösten, och snart hörde alla dem. Aiko satt tyst vid sitt bord. Hon är lite konflikträdd, och hon var rädd att bråket skulle eskalera.',
 'Efteråt försökte chefen släta över alltihop. – Det var inget allvarligt, sa hon. Men Aiko visste att det var mer än så. Karin är långsint, och hon har burit agg mot Jonas länge.',
 'Dagen efter gick Jonas fram till Karin. – Förlåt för i går, sa han. – Ingen skada skedd, svarade Karin, men hon log inte. Aiko tänkte att det är svårt att vara förlåtande när man har varit arg så länge.',
 'En vecka senare åt Karin och Jonas lunch tillsammans och skrattade. De hade grävt ner stridsyxan. Men hemma väntade nästa problem: grannarna har en tvist om ett staket mellan sina hus.',
 ], [
  ch('q1', 'detail', 'Vad bråkar Karin och Jonas om?', ['Små saker, som disken', 'Lönen', 'Semestern', 'Ett nytt projekt'],
     'De bråkar om små saker, till exempel om vem som ska tömma diskmaskinen.', '{二人|ふたり}は、{食洗機|しょくせんき}を{空|から}にするのはだれか、といった{小|ちい}さなことでけんかしています。'),
  ch('q2', 'usage', 'Vad gjorde chefen när hon försökte släta över bråket?', ['Hon sa att det inte var något allvarligt.', 'Hon blev arg på båda.', 'Hon flyttade Jonas till ett annat rum.', 'Hon ringde till Aiko.'],
     '– Det var inget allvarligt, sa hon.', '{上司|じょうし}は「{大|たい}したことではない」と{言|い}って、{問題|もんだい}を{小|ちい}さく{見|み}せようとしました。'),
  tf('q3', 'inference', 'Karin hade glömt bråket redan dagen efter.', False,
     '– Ingen skada skedd, svarade Karin, men hon log inte.', 'カリンは「{大丈夫|だいじょうぶ}」と{言|い}いましたが、{笑|わら}っていなかったので、まだ{怒|おこ}っていました。'),
  ch('q4', 'usage', 'Vad betyder det att Karin och Jonas hade grävt ner stridsyxan?', ['De hade slutat bråka och blivit vänner igen.', 'De hade börjat ett nytt bråk.', 'De hade arbetat i trädgården.', 'De hade slutat på jobbet.'],
     'De hade grävt ner stridsyxan.', '{二人|ふたり}は{和解|わかい}して、また{仲良|なかよ}くなりました。'),
  tf('q5', 'detail', 'Aiko var med och grälade i måndags.', False,
     'Aiko satt tyst vid sitt bord.', 'アイコは{自分|じぶん}の{机|つくえ}で{黙|だま}って{座|すわ}っていました。'),
 ])
conv = ('Ni pratar om bråk och om hur man blir sams igen.',
 ['Är du konflikträdd, eller säger du vad du tycker?', 'Är du långsint eller förlåtande?',
  'Vad kan man göra för att ett bråk inte ska eskalera?', 'Hur ber man om förlåtelse på jobbet i Japan?'])
v2(205, 'brak-och-forsoning', 'Bråk och försoning', 'けんかと{仲直|なかなお}り',
   'Lär dig prata om bråk och osämja, hur konflikter växer och hur man blir sams igen.',
   'けんかや{不和|ふわ}、{対立|たいりつ}が{大|おお}きくなる{様子|ようす}、そして{仲直|なかなお}りの{仕方|しかた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['konflikt', 'kommunikation'])
