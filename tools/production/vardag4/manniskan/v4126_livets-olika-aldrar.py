import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En vecka hos familjen Lind', [
 'Hos familjen Lind i Örebro bor tre generationer. Sara och Jonas har två barn, och Jonas mamma Birgitta bor i ett rum på bottenvåningen.',
 'Lilla Elsa är en ettåring, och just nu kommer hennes tänder. Under tandsprickningen sover hon dåligt och dreglar hela dagen. Hennes första mjölktand kom när hon var sju månader. Nu biter hon på en kall bitring för att det ska göra mindre ont.',
 'Elsa har också blivit främlingsrädd. När grannen vill hålla henne börjar hon gråta och sträcker armarna mot Sara.',
 'Storebror Oskar är femton. Han har just tagit körkort för moped och vill köra till fritidsgården varje kväll. Där spelar han i ett band, och en fritidsledare hjälper dem att öva.',
 'Birgitta har börjat glömma saker, till exempel om hon har tagit sina tabletter. Läkaren på vårdcentralen har skickat henne på en minnesutredning. Om utredningen visar att hon har demens, kan hon kanske få en bromsmedicin. – Vi tar en dag i taget, säger Jonas.'],
 [ch('q1', 'detail', 'Varför sover Elsa dåligt?', ['Hennes tänder kommer.', 'Hon är rädd för grannen.', 'Oskar spelar högt.', 'Hon är hungrig.'],
     'Under tandsprickningen sover hon dåligt och dreglar hela dagen.', '{歯|は}が{生|は}えてくる{時期|じき}なので、エルサはよく{眠|ねむ}れません。'),
  ch('q2', 'usage', 'Vad gör Elsa med bitringen?', ['Hon biter på den.', 'Hon kastar den.', 'Hon sover med den.', 'Hon ger den till Oskar.'],
     'Nu biter hon på en kall bitring för att det ska göra mindre ont.', '{痛|いた}みを{減|へ}らすために、{冷|つめ}たい{歯固|はがた}めをかんでいます。'),
  tf('q3', 'inference', 'Elsa vill gärna vara hos människor hon inte känner.', False,
     'När grannen vill hålla henne börjar hon gråta och sträcker armarna mot Sara.', 'エルサは{人見知|ひとみし}りするようになったので、{知|し}らない{人|ひと}に{抱|だ}かれると{泣|な}きます。'),
  tf('q4', 'detail', 'Oskar får köra moped.', True,
     'Han har just tagit körkort för moped och vill köra till fritidsgården varje kväll.', 'オスカルはモペッドの{免許|めんきょ}を{取|と}ったばかりです。'),
  ch('q5', 'detail', 'Vem har skickat Birgitta på en minnesutredning?', ['Läkaren på vårdcentralen', 'Jonas', 'Fritidsledaren', 'Sara'],
     'Läkaren på vårdcentralen har skickat henne på en minnesutredning.', '{保健|ほけん}センターの{医師|いし}が、ビルギッタに{記憶|きおく}の{精密検査|せいみつけんさ}を{受|う}けさせました。')])
conv = ('Ni pratar om barn, ungdomar och äldre och om hur det är att bo många generationer tillsammans.',
 ['Vad kan man göra när ett litet barn får tänder?', 'Vad gjorde du på fritiden när du var femton?',
  'Är det vanligt att flera generationer bor tillsammans i Japan?', 'Hur kan familjen hjälpa en äldre person som glömmer saker?'])
v4(126, 'livets-olika-aldrar', 'Livets olika åldrar', '{人生|じんせい}のいろいろな{年代|ねんだい}',
   'Lär dig prata om hur små barn, tonåringar och äldre har det och om vad familjen gör för dem i vardagen.',
   '{小|ちい}さな{子|こ}ども、{十代|じゅうだい}の{若者|わかもの}、{高齢者|こうれいしゃ}の{様子|ようす}や、{家族|かぞく}が{毎日|まいにち}の{生活|せいかつ}で{何|なに}をしているかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'barn'])
