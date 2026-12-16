import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.födobrist.1', explanation={'sv': 'Födobrist betyder att det finns för lite föda, alltså mat för djur. Ordet används mest om djur och natur: vid födobrist dör många djur, och de som klarar sig bäst får fler ungar. Om människor säger man hellre matbrist.',
 'ja': '「födobrist」は、「föda」（{動物|どうぶつ}の{食|た}べ{物|もの}）が{足|た}りないことです。おもに{動物|どうぶつ}や{自然|しぜん}について{使|つか}います。えさが{足|た}りないと{多|おお}くの{動物|どうぶつ}が{死|し}に、うまく{生|い}き{延|の}びたものがより{多|おお}くの{子|こ}を{残|のこ}します。{人間|にんげん}については、ふつう「matbrist」と{言|い}います。'})
fix('s.giraff.1', defSv='Ett mycket högt djur från Afrika med lång hals och bruna fläckar.',
 defJa='{首|くび}がとても{長|なが}く、{茶色|ちゃいろ}のまだら{模様|もよう}がある、アフリカの{背|せ}の{高|たか}い{動物|どうぶつ}。')
fix('s.selektion.1', examples=[
 {'sv': 'I kalla områden sker en selektion som gynnar djur som tål kyla bra.', 'ja': '{寒|さむ}い{地域|ちいき}では、{寒|さむ}さに{強|つよ}い{動物|どうぶつ}に{有利|ゆうり}な{淘汰|とうた}が{起|お}こります。'},
 {'sv': 'Genom konstgjord selektion har människan fått fram hundratals hundraser.', 'ja': '{人為選択|じんいせんたく}によって、{人間|にんげん}は{何百|なんびゃく}もの{犬種|けんしゅ}を{生|う}み{出|だ}してきました。'}])
reading = ('Fjärilen på björken', [
 'Charles Darwin beskrev år 1859 hur evolutionen går till. Hans idé kallas naturligt urval, eller naturlig selektion. Djur och växter av samma art är inte exakt likadana. Några har en egenskap som är gynnsam där de lever, och de överlever lättare.',
 'Djur får oftast fler ungar än som kan överleva. När det blir födobrist måste djuren konkurrera om maten. Rovdjuren tar de bytesdjur som är lättast att fånga. De som överlever kan föröka sig och föra vidare sina egenskaper till sin avkomma.',
 'Ett känt exempel är björkmätaren, en fjäril som vilar på trädstammar. I 1800-talets England blev stammarna svarta av sot från fabrikerna. De ljusa fjärilarna syntes tydligt, och fåglarna åt upp dem. De mörka fjärilarna klarade sig bättre och blev fler. När luften blev renare blev de ljusa fjärilarna vanliga igen.',
 'Naturen gallrar alltså ungefär som när man gallrar morötter i trädgården: bara en del får växa vidare. Skillnaden är att ingen väljer. Nya egenskaper uppstår slumpmässigt, och miljön bestämmer vilka som är bra.',
 'Förändringen sker gradvis, under många generationer. Darwin trodde inte att giraffen fick lång hals för att den sträckte sig efter löven. Han menade att giraffer med lite längre hals fick mer mat och fler ungar.'],
 [ch('q1', 'detail', 'Vad kallas Darwins idé?', ['Naturligt urval', 'Konstgjort urval', 'Slumpmässig förändring', 'Gradvis odling'],
     'Hans idé kallas naturligt urval, eller naturlig selektion.', 'ダーウィンの{考|かんが}えは「{自然選択|しぜんせんたく}」と{呼|よ}ばれます。'),
  ch('q2', 'inference', 'Varför blev de mörka björkmätarna fler i England?', ['Fåglarna såg dem inte lika lätt på de svarta stammarna', 'De mörka fjärilarna åt mer sot', 'Fabrikerna målade fjärilarna', 'De ljusa fjärilarna flyttade till Sverige'],
     'De ljusa fjärilarna syntes tydligt, och fåglarna åt upp dem.', '{白|しろ}っぽいガは{目立|めだ}って{鳥|とり}に{食|た}べられ、{黒|くろ}っぽいガは{生|い}き{延|の}びたからです。'),
  ch('q3', 'usage', 'Vad händer när det blir födobrist?', ['Djuren måste konkurrera om maten', 'Djuren får fler ungar', 'Rovdjuren slutar jaga', 'Alla djur blir mörka'],
     'När det blir födobrist måste djuren konkurrera om maten.', 'えさが{足|た}りないと、{動物|どうぶつ}たちはえさを{奪|うば}い{合|あ}います。'),
  tf('q4', 'detail', 'Enligt texten väljer någon vilka djur som ska överleva, precis som när man gallrar i trädgården.', False,
     'Skillnaden är att ingen väljer.', '{自然|しぜん}の{中|なか}では、{誰|だれ}も{選|えら}んでいません。'),
  tf('q5', 'inference', 'Darwin menade att giraffens långa hals kom fram under många generationer.', True,
     'Förändringen sker gradvis, under många generationer.', '{変化|へんか}は{何世代|なんせだい}もかけて{少|すこ}しずつ{起|お}こると{考|かんが}えました。')])
conv = ('Ni pratar om naturligt urval och om exempel från naturen och vardagen.',
 ['Vilka egenskaper hjälper ett djur att överleva där du bor?', 'Känner du till något annat exempel på naturligt urval?',
  'Varför tror du att många djur får så många ungar?', 'Har du gallrat plantor i en trädgård eller på en balkong?'])
fo(259, 'darwin-och-det-naturliga-urvalet', 'Darwin och det naturliga urvalet', 'ダーウィンと{自然選択|しぜんせんたく}',
   'Lär dig förklara hur naturligt urval fungerar och ge exempel på hur djur förändras under många generationer.',
   '{自然選択|しぜんせんたく}のしくみを{説明|せつめい}し、{動物|どうぶつ}が{何世代|なんせだい}もかけてどう{変|か}わるかの{例|れい}を{挙|あ}げられるようになります。',
   'B2', reading, conv, tags=['natur', 'biologi', 'evolution'])
