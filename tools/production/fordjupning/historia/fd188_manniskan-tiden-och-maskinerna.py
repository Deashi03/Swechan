import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad gör oss till människor?', [
 'Mycket av det vi gör är reflexmässigt. Vi blundar när något kommer mot ögat och drar bort handen från en het spis innan vi hinner tänka. Men människan kan också göra det motsatta: hon kan avstå från något som hon vill göra, till exempel att äta en kaka eller att säga något elakt. Många filosofer menar att just denna förmåga att stanna upp och välja är typisk för människan.',
 'En annan sak som gör oss till människor är att vi lever i tiden. Vi minns det förflutna och kan blicka framåt mot framtiden. Vår självuppfattning, alltså bilden av vem vi är, bygger på båda. Jag är den som har gjort vissa saker, och jag är den som har vissa planer.',
 'Samtidigt är vår tidsupplevelse inte samma sak som klockans tid. En timme i en kö kan kännas mycket lång, medan en rolig kväll går fort. Många upplever att åren går snabbare när man blir äldre. Den som oroar sig mycket för det som har hänt eller det som ska komma kan få rådet att leva i nuet.',
 'I dag ställer vi samma frågor om maskiner. Datorer kan lösa problem, spela schack och skriva texter. Därför talar vi om artificiell intelligens, och vi säger ibland att en maskin är intelligent. Men har maskinen en självuppfattning? Minns den något, och känner den att tiden går?',
 'Många forskare säger nej. En dator kan simulera ett samtal så bra att det låter som en människa, men det betyder inte att den upplever något. Den kan inte avstå från något som den själv vill, eftersom den kanske inte vill något alls. Andra menar att vi inte kan veta säkert, eftersom vi aldrig kan se in i någon annans inre, varken en människas eller en maskins.',
 ], [
  ch('q1', 'detail', 'Vad är ett exempel på något vi gör reflexmässigt?', ['Vi blundar när något kommer mot ögat', 'Vi planerar en resa', 'Vi läser en bok', 'Vi röstar i ett val'],
     'Vi blundar när något kommer mot ögat och drar bort handen från en het spis innan vi hinner tänka.', '{何|なに}かが{目|め}に{向|む}かってくると、{反射的|はんしゃてき}に{目|め}をつぶります。', correct=0),
  ch('q2', 'usage', 'Vad bygger vår självuppfattning på enligt texten?', ['Både det förflutna och framtiden', 'Bara det vi äter', 'Bara klockans tid', 'Bara vad datorer säger'],
     'Vår självuppfattning, alltså bilden av vem vi är, bygger på båda.', '{自己認識|じこにんしき}は、{過去|かこ}と{未来|みらい}の{両方|りょうほう}にもとづいています。', correct=2),
  tf('q3', 'detail', 'Vår tidsupplevelse är alltid densamma som klockans tid.', False,
     'Samtidigt är vår tidsupplevelse inte samma sak som klockans tid.', '{体感時間|たいかんじかん}は、{時計|とけい}の{時間|じかん}と{同|おな}じではありません。'),
  ch('q4', 'inference', 'Varför säger många forskare att en dator inte upplever något?', ['Att simulera ett samtal är inte samma sak som att uppleva', 'Datorer kan inte lösa problem', 'Datorer kan inte spela schack', 'Datorer lever alltid i nuet'],
     'En dator kan simulera ett samtal så bra att det låter som en människa, men det betyder inte att den upplever något.', '{会話|かいわ}をシミュレートできても、{何|なに}かを{体験|たいけん}しているとはかぎらないからです。', correct=1),
  tf('q5', 'inference', 'Alla forskare är säkra på att maskiner aldrig kan uppleva något.', False,
     'Andra menar att vi inte kan veta säkert, eftersom vi aldrig kan se in i någon annans inre, varken en människas eller en maskins.', '{確|たし}かなことはわからない、と{考|かんが}える{研究者|けんきゅうしゃ}もいます。'),
 ])
conv = ('Ni pratar om tid, om hur man ser på sig själv och om datorer som kan tänka.',
 ['När går tiden snabbt för dig, och när går den långsamt?', 'Är det lätt eller svårt för dig att leva i nuet?', 'Vad har du någon gång valt att avstå från? Varför?', 'Tror du att en maskin någon gång kan få en självuppfattning?'])
fd(188, 'manniskan-tiden-och-maskinerna', 'Människan, tiden och maskinerna', '{人間|にんげん}、{時間|じかん}、そして{機械|きかい}',
   'Lär dig att diskutera vad som gör oss till människor: att vi kan välja, minnas och planera. Du kan beskriva hur tiden känns för oss och resonera om datorer verkligen kan tänka och uppleva.',
   '{選|えら}ぶこと、{覚|おぼ}えていること、{計画|けいかく}することなど、{人間|にんげん}を{人間|にんげん}にしているものについて{話|はな}し{合|あ}えるようになります。{時間|じかん}の{感|かん}じ{方|かた}を{説明|せつめい}し、コンピューターが{本当|ほんとう}に{考|かんが}えたり{体験|たいけん}したりできるのかを{考|かんが}えられます。',
   'B2', reading, conv, tags=['filosofi', 'tid', 'artificiell intelligens'])
