import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.järnfilspån.1', explanation={'sv': 'Järnfilspån är mycket små bitar som blir över när man arbetar med järn. Varje liten bit blir en liten magnet och vänder sig efter magnetfältet. På så sätt kan man se fältet, som man annars inte kan se. Ordet används oftast i plural.',
 'ja': '{鉄粉|てっぷん}は、{鉄|てつ}を{加工|かこう}したときに{出|で}るとても{小|ちい}さなくずです。くずの{一|ひと}つ{一|ひと}つが{小|ちい}さな{磁石|じしゃく}になり、{磁場|じば}に{沿|そ}って{向|む}きを{変|か}えます。そのため、ふだんは{見|み}えない{磁場|じば}を{見|み}ることができます。この{言葉|ことば}はふつう{複数形|ふくすうけい}で{使|つか}います。'})
fix('s.magnetkamera.1', usageNote={'sv': 'Röntgen visar bäst skelettet, medan en magnetkamera visar mjuka delar som muskler och hjärnan bättre.',
 'ja': '「röntgen（レントゲン）」は{骨|ほね}をよく{写|うつ}しますが、MRIは{筋肉|きんにく}や{脳|のう}のようなやわらかい{部分|ぶぶん}をよりよく{写|うつ}します。'})
reading = ('Ett fält man inte kan se', [
 'Ett magnetfält kan man inte se, men man kan göra det synligt. Om man lägger ett papper över en magnet och strör järnfilspån på papperet, lägger sig de små bitarna i linjer. Varje bit blir en liten magnet och vänder sig efter fältet.',
 'Järn kan också bli en magnet. Om man drar en magnet många gånger åt samma håll längs en spik, blir spiken magnetiserad. Då kan den själv dra till sig gem. Förr gjorde man kompasser på det sättet.',
 'Även jorden har ett magnetfält, och det skyddar oss. Från solen kommer hela tiden en ström av partiklar med laddning, som kallas solvind. Jordens magnetfält leder bort det mesta av den. Nära nordpolen och sydpolen kommer en del partiklar in i luften högt uppe, och då kan man se norrsken.',
 'Människan använder också magnetfält. En magnetkamera tar noggranna bilder av mjuka delar i kroppen, som hjärnan och musklerna. I ett kraftverk snurrar magneter nära spolar av tråd, och då blir det el. En transformator höjer sedan spänningen, så att mindre energi går förlorad i ledningarna.',
 'En elmotor gör tvärtom mot kraftverket: den gör rörelse av el. På en induktionshäll gör ett magnetfält att kastrullen själv blir varm. Kastrullen måste därför ha en botten som en magnet fastnar på.',
 'En vevradio har en liten generator inne i sig. När man snurrar på handtaget rör sig en magnet, och radion laddas. Därför kan den fungera vid ett strömavbrott.'],
 [ch('q1', 'detail', 'Hur kan man se ett magnetfält?', ['Man strör järnfilspån runt magneten', 'Man tittar genom en magnetkamera', 'Man snurrar på en vevradio', 'Man värmer magneten'],
     'Om man lägger ett papper över en magnet och strör järnfilspån på papperet, lägger sig de små bitarna i linjer.', '{磁石|じしゃく}の{上|うえ}に{紙|かみ}を{置|お}いて{鉄粉|てっぷん}をまくと、{小|ちい}さなくずが{線|せん}のように{並|なら}びます。'),
  ch('q2', 'usage', 'Vad händer med en spik om man drar en magnet längs den många gånger åt samma håll?', ['Den blir magnetiserad', 'Den blir varm', 'Den går sönder', 'Den blir en transformator'],
     'Om man drar en magnet många gånger åt samma håll längs en spik, blir spiken magnetiserad.', '{磁石|じしゃく}で{釘|くぎ}を{同|おな}じ{方向|ほうこう}に{何度|なんど}もこすると、{釘|くぎ}は{磁化|じか}されます。'),
  tf('q3', 'detail', 'Det mesta av solvinden kommer ner till jorden.', False,
     'Jordens magnetfält leder bort det mesta av den.', '{地球|ちきゅう}の{磁場|じば}が、{太陽風|たいようふう}のほとんどをそらしています。'),
  tf('q4', 'inference', 'Man kan inte använda vilken kastrull som helst på en induktionshäll.', True,
     'Kastrullen måste därför ha en botten som en magnet fastnar på.', 'IHクッキングヒーターでは、{磁石|じしゃく}がくっつく{底|そこ}の{鍋|なべ}を{使|つか}わなければなりません。'),
  ch('q5', 'inference', 'Varför kan en vevradio fungera vid ett strömavbrott?', ['Man laddar den själv med handtaget', 'Den får el från kraftverket', 'Den har en transformator', 'Den laddas av solvinden'],
     'När man snurrar på handtaget rör sig en magnet, och radion laddas.', 'ハンドルを{回|まわ}すと{中|なか}の{磁石|じしゃく}が{動|うご}いて、ラジオが{充電|じゅうでん}されます。')])
conv = ('Ni pratar om magneter och magnetfält i naturen och i vardagen.',
 ['Har du sett norrsken? Var och när?', 'Vilka saker hemma har en elmotor?',
  'Har du undersökts med magnetkamera? Hur kändes det?', 'Vad skulle du behöva hemma om det blev ett långt strömavbrott?'])
fd(153, 'magnetfalt-i-natur-och-teknik', 'Magnetfält i natur och teknik', '{自然|しぜん}と{技術|ぎじゅつ}の{中|なか}の{磁場|じば}',
   'Lär dig förklara hur man gör ett magnetfält synligt, hur jordens magnetfält skyddar oss och hur magnetfält används i kraftverk, motorer och i köket.',
   '{磁場|じば}を{目|め}に{見|み}えるようにする{方法|ほうほう}、{地球|ちきゅう}の{磁場|じば}が{私|わたし}たちをどう{守|まも}っているか、そして{発電所|はつでんしょ}やモーター、{台所|だいどころ}で{磁場|じば}がどう{使|つか}われているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'magnetism'])
