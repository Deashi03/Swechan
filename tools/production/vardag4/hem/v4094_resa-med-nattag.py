import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En natt på tåget', [
 'Markus och hans vän Takeshi ska åka nattåg från Stockholm till Luleå. Takeshi har aldrig sovit på ett tåg förut. – Det är som ett litet hotell som kör, säger Markus.',
 'När de bokade kunde de välja mellan sovvagn och liggvagn. I liggvagnen är det billigare, men man ligger i enkla bäddar och får ofta dela kupé med andra resenärer. De valde en egen sovkupé i sovvagnen i stället, med två bäddar och ett litet handfat.',
 'På kvällen kommer en konduktör och kontrollerar deras biljetter. Han visar hur man fäller ner överbädden från väggen. – Vem vill sova uppe? frågar Markus. Takeshi tar överbädden, och Markus får underbädden.',
 'I kupén bredvid reser en familj med tre barn. Barnen springer i gången och skrattar, men efter en stund blir det tyst. Tåget kör lugnt genom skogen, och det enda ljudet kommer från spåren.',
 'Takeshi vaknar flera gånger på natten, men han tycker om det. På morgonen ser han snö och sjöar utanför fönstret. – Nästa gång vill jag åka ännu längre norrut, säger han.'],
 [ch('q1', 'detail', 'Varför valde de inte liggvagnen?', ['Där får man ofta dela kupé med andra.', 'Den var dyrare.', 'Den var full.', 'Den saknade bäddar.'],
     'I liggvagnen är det billigare, men man ligger i enkla bäddar och får ofta dela kupé med andra resenärer.', '{簡易|かんい}{寝台車|しんだいしゃ}は{安|やす}いですが、ほかの{乗客|じょうきゃく}と{個室|こしつ}を{共有|きょうゆう}することが{多|おお}いからです。'),
  ch('q2', 'usage', 'Vad är en sovkupé?', ['En kupé med sängar', 'En vagn där man äter', 'En plats på perrongen', 'En stol vid fönstret'],
     'De valde en egen sovkupé i sovvagnen i stället, med två bäddar och ett litet handfat.', '「sovkupé」はベッドのある{個室|こしつ}です。'),
  tf('q3', 'detail', 'Markus sover i överbädden.', False,
     'Takeshi tar överbädden, och Markus får underbädden.', '{上段|じょうだん}はタケシで、マルクスは{下段|げだん}です。'),
  ch('q4', 'detail', 'Vad gör konduktören?', ['Han kontrollerar biljetterna och visar bädden.', 'Han säljer mat.', 'Han kör tåget.', 'Han väcker familjen.'],
     'På kvällen kommer en konduktör och kontrollerar deras biljetter.', '{車掌|しゃしょう}は{切符|きっぷ}を{確認|かくにん}し、{上段|じょうだん}ベッドの{出|だ}し{方|かた}を{教|おし}えます。'),
  tf('q5', 'inference', 'Takeshi tyckte om resan.', True,
     '– Nästa gång vill jag åka ännu längre norrut, säger han.', '{次|つぎ}はもっと{北|きた}へ{行|い}きたいと{言|い}っているので、{楽|たの}しかったのです。')])
conv = ('Ni pratar om att resa med nattåg.',
 ['Har du åkt nattåg? Vart?', 'Skulle du vilja dela kupé med människor du inte känner?',
  'Sover du helst i överbädden eller i underbädden?', 'Finns det nattåg i Japan i dag?'])
v4(94, 'resa-med-nattag', 'Resa med nattåg', '{夜行列車|やこうれっしゃ}の{旅|たび}',
   'Lär dig boka och berätta om en resa med nattåg och välja rätt sorts plats att sova på.',
   '{夜行列車|やこうれっしゃ}の{旅|たび}を{予約|よやく}し、{寝|ね}る{場所|ばしょ}の{種類|しゅるい}を{選|えら}んで、その{旅|たび}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'tåg'])
