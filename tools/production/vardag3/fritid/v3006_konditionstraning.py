import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.pilates.1', defSv='En lugn träning på matta där man gör magen och ryggen starkare och tränar på att andas och röra sig kontrollerat.')
reading = ('Kenji på gymmet', [
 'Kenji vill få bättre kondition, och hans kollega Sara visar honom gymmet. Där finns löpband, motionscyklar och en roddmaskin. Kenji väljer roddmaskinen, eftersom den tränar armar, rygg och ben på samma gång.',
 'Efter fem minuter är han andfådd. – Ta i nu, bara en minut kvar! ropar Sara. Kenji tar i allt han kan. Sedan sätter han sig på en motionscykel och trampar lugnt en stund.',
 '– Om du tränar så här ett par gånger i veckan blir din syreupptagning bättre, säger Sara. Då kan kroppen använda mer syre, och du orkar längre.',
 'Efter passet känner Kenji att ryggen har stelnat. Sara visar hur han kan göra kroppen mjuk igen. Han böjer sig framåt mot tårna och vrider sedan överkroppen långsamt åt båda sidor. Sara själv går ner i spagat på mattan. – Det kommer jag aldrig att klara, skrattar Kenji.',
 'Deras kollega Karin tränar på ett annat sätt. Hon går på aerobics på onsdagar, eftersom hon tycker om att röra sig till musik. På söndagar går hon på pilates för att få en starkare rygg. – Prova pilates, säger hon till Kenji. Där tränar man på att röra sig lugnt och kontrollerat.',
 ], [
  ch('q1', 'detail', 'Varför väljer Kenji roddmaskinen?', ['Den tränar armar, rygg och ben på samma gång', 'Den är ny', 'Sara säger att den är lättast', 'Löpbandet är upptaget'],
     'Kenji väljer roddmaskinen, eftersom den tränar armar, rygg och ben på samma gång.', '{腕|うで}、{背中|せなか}、{脚|あし}を{同時|どうじ}に{鍛|きた}えられるからです。'),
  ch('q2', 'usage', 'Vad vill Sara säga när hon ropar ”Ta i nu”?', ['Att Kenji ska använda all sin kraft', 'Att Kenji ska ta en paus', 'Att Kenji ska hålla i handtaget', 'Att Kenji ska sluta nu'],
     '– Ta i nu, bara en minut kvar! ropar Sara.', '「Ta i」は「{力|ちから}を{全部|ぜんぶ}{出|だ}して」という{意味|いみ}です。'),
  tf('q3', 'inference', 'Kenji är lika rörlig som Sara.', False,
     '– Det kommer jag aldrig att klara, skrattar Kenji.', 'サラは{開脚|かいきゃく}ができますが、ケンジは「{自分|じぶん}には{絶対|ぜったい}できない」と{言|い}っています。'),
  ch('q4', 'detail', 'Vad gör Kenji när ryggen har stelnat?', ['Han böjer sig framåt och vrider överkroppen', 'Han går hem direkt', 'Han trampar på motionscykeln', 'Han går på pilates'],
     'Han böjer sig framåt mot tårna och vrider sedan överkroppen långsamt åt båda sidor.', 'つま{先|さき}に{向|む}かって{前|まえ}に{体|からだ}を{曲|ま}げ、それから{上半身|じょうはんしん}をゆっくり{左右|さゆう}にひねります。'),
  tf('q5', 'detail', 'Karin går på aerobics på söndagar.', False,
     'Hon går på aerobics på onsdagar, eftersom hon tycker om att röra sig till musik.', 'カリンがエアロビクスに{行|い}くのは{水曜日|すいようび}です。{日曜日|にちようび}はピラティスです。'),
 ])
conv = ('Ni pratar om hur ni tränar kondition och hur ni håller kroppen rörlig.',
 ['Hur motionerar du helst: på gym, ute eller hemma?', 'Vilken maskin på gymmet tycker du bäst om, och varför?', 'Stretchar du efter träningen? Vad gör du då?', 'Har du provat aerobics eller pilates? Hur var det?'])
v3(6, 'kondition-och-rorlighet', 'Kondition och rörlighet', '{持久力|じきゅうりょく}と{柔軟性|じゅうなんせい}',
   'Lär dig tala om hur man tränar kondition på gymmet, hur man märker att man orkar mer och hur man stretchar när kroppen har blivit stel.',
   'ジムでの{持久力|じきゅうりょく}の{鍛|きた}え{方|かた}、{体力|たいりょく}がついたことの{感|かん}じ{方|かた}、{体|からだ}がこわばったときのストレッチのしかたについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'träning', 'hälsa'])
