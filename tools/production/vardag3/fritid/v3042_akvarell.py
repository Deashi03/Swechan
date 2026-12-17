import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.måla.2', defSv='Göra en bild med färg, till exempel på papper.', defJa='{紙|かみ}などに{絵|え}の{具|ぐ}で{絵|え}を{描|か}く。')
fix('s.måla.3', defSv='Måla sig: sätta färg på ansiktet, till exempel runt ögonen, eller på naglarna.')
fix('s.kursledare.1', examples=[{'sv': 'Kursledaren visar hur man blandar färgerna.', 'ja': '{講師|こうし}が{絵|え}の{具|ぐ}の{混|ま}ぜ{方|かた}を{見|み}せてくれます。'}])
fix('s.blöta.1', examples=[{'sv': 'Blöt papperet med lite vatten innan du målar.', 'ja': '{絵|え}を{描|か}く{前|まえ}に、{紙|かみ}を{少|すこ}し{水|みず}でぬらしてください。'}])
fix('s.tusch.1', defSv='Ett mycket svart bläck som man tecknar, målar eller skriver med.',
    defJa='{絵|え}や{字|じ}をかくのに{使|つか}う、とても{黒|くろ}いインク。',
    examples=[{'sv': 'Han skriver sitt namn med tusch.', 'ja': '{彼|かれ}は{墨|すみ}で{自分|じぶん}の{名前|なまえ}を{書|か}きます。'}])
fix('s.tuschmålning.1', defSv='En målning som man har gjort med svart tusch och vatten, som man gör i Japan och Kina.',
    defJa='{黒|くろ}い{墨|すみ}と{水|みず}で{描|か}いた{絵|え}。{日本|にほん}や{中国|ちゅうごく}の{水墨画|すいぼくが}など。',
    explanation={'sv': 'En tuschmålning har bara svart och grått: konstnären blandar tuschet med olika mycket vatten och målar snabbt. Många japanska och kinesiska tavlor är tuschmålningar. En akvarell målar man på samma sätt med vatten, men med många färger.',
                 'ja': '{水墨画|すいぼくが}には{黒|くろ}と{灰色|はいいろ}しかありません。{画家|がか}は{墨|すみ}を{水|みず}でいろいろな{濃|こ}さに{薄|うす}め、すばやく{描|か}きます。{日本|にほん}や{中国|ちゅうごく}の{絵|え}の{多|おお}くは{水墨画|すいぼくが}です。{水彩画|すいさいが}（akvarell）も{同|おな}じように{水|みず}を{使|つか}って{描|か}きますが、たくさんの{色|いろ}を{使|つか}います。'})

reading = ('Aiko målar akvarell', [
 'Aiko har alltid tyckt om att måla. I januari började hon på en kurs i akvarell på ett studieförbund i stan. Kursledaren heter Per, och de flesta i gruppen är nybörjare, precis som Aiko.',
 'Första kvällen tejpar alla fast ett tjockt papper på en skiva. – Då bubblar papperet inte när det blir blött, säger Per. Sedan öppnar de lådorna med vattenfärger. Färgen är torr och hård, så man måste blöta den med lite vatten.',
 'Per visar hur man späder ut färgen med vatten. Ju mer vatten, desto ljusare och mer genomskinlig blir färgen. – Måla himlen vått i vått, säger han. Blöt papperet först och lägg sedan på färgen, så flyter den ut av sig själv. Om det blir för mycket färg kan man ta upp den med en svamp.',
 'Aiko tycker att akvarell påminner om japansk tuschmålning, som hennes mormor höll på med. I båda måste man vara snabb och våga lämna vita ytor. Men det tusch som Per visar är vattenfast när det har torkat, medan akvarellfärg går att lösa upp igen med vatten.',
 'Efter tio veckor har Aiko målat ett tjugotal akvareller. Den bästa visar en sjö med björkar. Erik vill hänga den i vardagsrummet, men Mia vill ha den i sitt rum.',
 ], [
  ch('q1', 'detail', 'Vem är Per?', ['Kursledaren', 'Aikos granne', 'En annan nybörjare', 'Aikos mormor'],
     'Kursledaren heter Per, och de flesta i gruppen är nybörjare, precis som Aiko.', 'ペールは{講座|こうざ}の{講師|こうし}です。'),
  ch('q2', 'detail', 'Vad gör alla första kvällen innan de målar?', ['De tejpar fast ett papper på en skiva', 'De köper nya färger', 'De går på museum', 'De blandar egna färger'],
     'Första kvällen tejpar alla fast ett tjockt papper på en skiva.', '{最初|さいしょ}の{夜|よる}、みんな{厚|あつ}い{紙|かみ}を{板|いた}にテープで{留|と}めます。'),
  ch('q3', 'usage', 'Vad händer när man späder ut färgen med mer vatten?', ['Den blir ljusare och mer genomskinlig', 'Den blir mörkare', 'Den blir vattenfast', 'Den torkar snabbare'],
     'Ju mer vatten, desto ljusare och mer genomskinlig blir färgen.', '{水|みず}が{多|おお}いほど、{色|いろ}は{明|あか}るく{透|す}き{通|とお}ります。'),
  tf('q4', 'detail', 'Aikos mormor höll på med tuschmålning.', True,
     'Aiko tycker att akvarell påminner om japansk tuschmålning, som hennes mormor höll på med.', 'アイコの{祖母|そぼ}は{水墨画|すいぼくが}をしていました。'),
  tf('q5', 'inference', 'Torkad akvarellfärg går inte att lösa upp igen.', False,
     '… akvarellfärg går att lösa upp igen med vatten.', '{水彩絵|すいさいえ}の{具|ぐ}は{乾|かわ}いても、また{水|みず}で{溶|と}かすことができます。'),
 ])
conv = ('Ni pratar om att måla med vatten och färg.',
 ['Har du målat med vattenfärger? När var det senast?', 'Vad skulle du vilja måla i akvarell?', 'Känner du till japansk tuschmålning? Vad tycker du om den?', 'Är det lättare att lära sig något nytt på en kurs eller på egen hand?'])
v3(42, 'akvarell', 'Akvarell', '{水彩画|すいさいが}',
   'Lär dig berätta om att måla akvarell på en kurs: hur man förbereder papperet, gör färgen ljusare med vatten och låter den flyta ut på blött papper, och hur akvarell skiljer sig från japansk tuschmålning.',
   '{講座|こうざ}で{水彩画|すいさいが}を{描|か}く：{紙|かみ}の{準備|じゅんび}のしかた、{水|みず}で{色|いろ}を{明|あか}るくする{方法|ほうほう}、ぬれた{紙|かみ}の{上|うえ}で{色|いろ}をにじませる{方法|ほうほう}、そして{水彩画|すいさいが}と{日本|にほん}の{水墨画|すいぼくが}の{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['konst', 'måleri', 'kultur'],
   factSources=[{'text': 'Akvarellfärg kan lösas upp med vatten igen efter att den har torkat, medan tusch av det slag som säljs som vattenfast tål vatten när det har torkat.', 'source': 'Nationalencyklopedin, uppslagen ”akvarell” och ”tusch”', 'checked': '2026-11-27', 'recheck': 'aldrig'}])
