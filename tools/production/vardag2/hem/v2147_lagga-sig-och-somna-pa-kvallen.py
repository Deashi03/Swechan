import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Läggdags hos Leo', [
 'Klockan halv åtta säger Erik: – Nu är det läggdags, Leo! Leo vill inte lägga sig. Han vill spela lite till. Men till slut borstar han tänderna och går in i sitt rum.',
 'I kväll är det Erik som ska natta honom. Leo kryper ner i sängen med sitt gosedjur, en gammal blå hund som han har haft sedan han var liten.',
 '– Får jag en godnattsaga? frågar Leo. Erik läser en bok om en katt som reser till månen. När boken är slut vill Leo höra en till.',
 'Efter den andra sagan vill Leo att pappa ska stoppa om honom. Erik gör det och tänder nattlampan. Leo tycker inte om när det är helt mörkt i rummet.',
 '– God natt, sov gott, säger Erik och går mot dörren. – God natt, pappa, säger Leo med låg röst.',
 'En halvtimme senare tittar Aiko in. Leo är fortfarande vaken och tittar på taket. – Jag kan inte sova, säger han. Aiko sätter sig bredvid honom en stund. Efter fem minuter sover han.',
 ], [
  ch('q1', 'detail', 'Vem nattar Leo i kväll?', ['Erik', 'Aiko', 'Mia', 'Leo själv'],
     'I kväll är det Erik som ska natta honom.', '{今夜|こんや}レオを{寝|ね}かしつけるのはエリックです。'),
  ch('q2', 'detail', 'Vad är Leos gosedjur?', ['En gammal blå hund', 'En katt', 'En ny björn', 'En häst'],
     'Leo kryper ner i sängen med sitt gosedjur, en gammal blå hund som han har haft sedan han var liten.', 'レオのぬいぐるみは、{小|ちい}さいころから{持|も}っている{古|ふる}い{青|あお}い{犬|いぬ}です。'),
  tf('q3', 'detail', 'Erik läser bara en godnattsaga.', False,
     'När boken är slut vill Leo höra en till.', 'レオはもう{一|ひと}つお{話|はなし}を{聞|き}きたがり、エリックは2{冊目|さつめ}も{読|よ}みます。'),
  ch('q4', 'usage', 'Varför tänder Erik nattlampan?', ['Leo tycker inte om när det är helt mörkt.', 'Erik vill läsa mer.', 'Leo vill spela.', 'Det är morgon.'],
     'Leo tycker inte om när det är helt mörkt i rummet.', 'レオは{部屋|へや}が{真|ま}っ{暗|くら}なのが{好|す}きではないので、{常夜灯|じょうやとう}をつけます。'),
  tf('q5', 'inference', 'Leo somnar när Aiko sitter hos honom.', True,
     'Efter fem minuter sover han.', 'アイコがそばに{座|すわ}ると、5{分|ふん}で{眠|ねむ}ってしまいます。'),
 ])
conv = ('Ni pratar om kvällar och om att gå och lägga sig.',
 ['När lägger du dig en vanlig kväll?', 'Fick du godnattsagor när du var barn?', 'Hade du ett gosedjur som barn?', 'Vad säger man i Japan när man ska sova?'])
v2(147, 'lagga-sig-och-somna-pa-kvallen', 'Lägga sig och somna', '{寝|ね}る{支度|したく}と{眠|ねむ}り',
   'Lär dig prata om kvällen när barnen ska sova: säga att det är dags, hjälpa någon att somna och önska god natt.',
   '{子|こ}どもが{寝|ね}る{夜|よる}の{時間|じかん}について{話|はな}し、{寝|ね}る{時間|じかん}だと{伝|つた}え、{寝|ね}かしつけて、おやすみを{言|い}えるようになります。',
   'B1', reading, conv, tags=['familj', 'barn', 'sömn'])
