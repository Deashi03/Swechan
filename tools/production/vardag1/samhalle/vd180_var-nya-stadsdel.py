import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett mejl om den nya stadsdelen', [
 'Hej mamma! Nu har vi bott i vår nya lägenhet i en månad, och jag vill berätta hur det är här. Förut bodde vi ju mitt i stan. Det var livligt och roligt, men det var mycket trafik och svårt att sova på nätterna.',
 'Här är det mycket lugnare. Vår gata är lugn, och mellan husen finns stora gårdar med träd och gräs. Det är så mycket grönska att det nästan känns som att bo på landet. Husen är från sextiotalet, men de är välskötta.',
 'Grannen på första våningen berättade att området var nedgånget för tjugo år sedan. Husen var smutsiga och gårdarna var fulla av skräp. Sedan renoverade man husen, och nu är det ett trivsamt område där folk gärna bor kvar länge.',
 'Det är också ett mångkulturellt område. På gården hör man många olika språk, och i butiken på hörnet kan man köpa mat från hela världen. I går fick vi en kaka av grannarna från Syrien.',
 'Det bästa är att det är så barnvänligt. Vi har nära till förskolan, och i parken finns en plaskdamm där Elin leker varje dag när det är varmt. Kom och hälsa på snart, så får du se! Hälsningar från Maja'],
 [ch('q1', 'detail', 'Varför var det svårt att sova där Maja bodde förut?', ['Det var mycket trafik', 'Grannarna var högljudda', 'Lägenheten var för liten', 'Det var för varmt'],
     'Det var livligt och roligt, men det var mycket trafik och svårt att sova på nätterna.', '{前|まえ}は{町|まち}の{中心|ちゅうしん}で{交通量|こうつうりょう}が{多|おお}く、{夜|よる}{眠|ねむ}りにくかったです。'),
  tf('q2', 'usage', 'Husen i Majas nya område är gamla men i bra skick.', True,
     'Husen är från sextiotalet, men de är välskötta.', '「välskött」は、{手入|てい}れが{行|い}き{届|とど}いていてきれいだという{意味|いみ}です。'),
  ch('q3', 'detail', 'Hur såg området ut för tjugo år sedan?', ['Husen var smutsiga och gårdarna var fulla av skräp', 'Det fanns inga hus där', 'Det var nytt och fint', 'Det var en stor park'],
     'Husen var smutsiga och gårdarna var fulla av skräp.', '{二十年|にじゅうねん}{前|まえ}は{建物|たてもの}が{汚|よご}れていて、{中庭|なかにわ}はごみだらけでした。'),
  ch('q4', 'usage', 'Vad visar att området är mångkulturellt?', ['Man hör många språk på gården', 'Det finns stora gårdar', 'Husen är renoverade', 'Det finns en plaskdamm'],
     'På gården hör man många olika språk, och i butiken på hörnet kan man köpa mat från hela världen.', '{中庭|なかにわ}でいろいろな{言語|げんご}が{聞|き}こえ、{世界中|せかいじゅう}の{食|た}べ{物|もの}が{買|か}えます。'),
  tf('q5', 'inference', 'Elin är Majas barn och går i förskolan.', True,
     'Vi har nära till förskolan, och i parken finns en plaskdamm där Elin leker varje dag när det är varmt.', '{保育園|ほいくえん}が{近|ちか}く、エリンは{毎日|まいにち}{水遊|みずあそ}び{場|ば}で{遊|あそ}ぶので、マヤの{小|ちい}さい{子|こ}どもだとわかります。')])
conv = ('Du berättar för en vän om stadsdelen där du bor.',
 ['Är din stadsdel livlig eller lugn?', 'Vad har du nära till där du bor?',
  'Vad gör ett område trivsamt, tycker du?', 'Skulle du hellre bo mitt i stan eller i ett område med mycket grönska? Varför?'])
vd(180, 'var-nya-stadsdel', 'Vår nya stadsdel', '{新|あたら}しく{住|す}み{始|はじ}めた{地区|ちく}',
   'Lär dig beskriva hur det är att bo i en stadsdel: om den är lugn eller livlig, hur husen ser ut och vad som finns nära.',
   '{住|す}んでいる{地区|ちく}が{静|しず}かかにぎやかか、{建物|たてもの}の{様子|ようす}、{近|ちか}くに{何|なに}があるかなど、{地区|ちく}での{暮|く}らしを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['samhälle', 'stad', 'boende'])
