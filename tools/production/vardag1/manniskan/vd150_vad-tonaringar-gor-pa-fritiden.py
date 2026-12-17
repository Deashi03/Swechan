import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.fritidsintresse.1', explanation={
    'sv': 'Ett fritidsintresse kan vara sport, musik, att läsa eller att laga mat. Ordet är lite formellt och används ofta när man skriver om sig själv, till exempel när man söker jobb. I tal frågar man hellre vad någon gör på fritiden.',
    'ja': 'fritidsintresse には、スポーツ、{音楽|おんがく}、{読書|どくしょ}、{料理|りょうり}などがあります。{少|すこ}し{改|あらた}まった{言葉|ことば}で、{自己紹介|じこしょうかい}を{書|か}くとき、たとえば{仕事|しごと}に{応募|おうぼ}するときなどによく{使|つか}われます。{話|はな}すときは、{暇|ひま}なときに{何|なに}をしているかと{聞|き}くほうが{普通|ふつう}です。'})
fix('s.manga.1', defSv='Serier från Japan, ofta i tjocka böcker.')
fix('s.affisch.1', examples=[{'sv': 'Han har en affisch med sin idol ovanför sängen.', 'ja': '{彼|かれ}はベッドの{上|うえ}の{壁|かべ}に、{憧|あこが}れの{人|ひと}のポスターを{貼|は}っています。'}])
reading = ('Ett mejl till Saki', [
 'Hej Saki! Jag heter Albin och är femton år. Vår lärare har sagt att vi ska skriva till en elev i Japan, och jag fick ditt namn. Du frågade vad jag håller på med på fritiden, så här kommer ett långt svar.',
 'Mitt största fritidsintresse är att skejta. Varje dag efter skolan skejtar jag med mina kompisar i parken nära skolan. Jag har ramlat många gånger, men nu är jag ganska bra.',
 'Jag läser också mycket manga, så jag kan redan några ord på japanska! Min syster säger att jag är en nörd, men det gör inget. Jag samlar på samlarkort också, och jag har över tusen kort i en låda under sängen.',
 'På väggen i mitt rum har jag en stor affisch med min idol. Han skejtar i USA och är en riktig kändis på nätet. Jag vill bli lika bra som han en dag.',
 'Vad gör du på fritiden? Läser alla i Japan manga, eller är det bara vi i Sverige som tror det? Skriv snart! Hälsningar, Albin'],
 [ch('q1', 'detail', 'Hur gammal är Albin?', ['Femton år', 'Tretton år', 'Tjugo år', 'Tolv år'],
     'Jag heter Albin och är femton år.', 'アルビンは15{歳|さい}です。'),
  ch('q2', 'detail', 'Var skejtar Albin?', ['I parken nära skolan', 'På gatan hemma', 'I en stor hall', 'På skolgården'],
     'Varje dag efter skolan skejtar jag med mina kompisar i parken nära skolan.', '{毎日|まいにち}{放課後|ほうかご}、{学校|がっこう}の{近|ちか}くの{公園|こうえん}でスケートボードをします。'),
  ch('q3', 'usage', 'Albins syster kallar honom ”nörd”. Vad menar hon?', ['Att han är mycket intresserad av manga och kort', 'Att han är dålig på att skejta', 'Att han inte har några kompisar', 'Att han inte tycker om skolan'],
     'Min syster säger att jag är en nörd, men det gör inget.', '「nörd」は、{何|なに}かにとても{夢中|むちゅう}で{詳|くわ}しい{人|ひと}のことです。アルビンは{漫画|まんが}やカードが{大好|だいす}きです。'),
  tf('q4', 'detail', 'Albin har en affisch med sin idol i sitt rum.', True,
     'På väggen i mitt rum har jag en stor affisch med min idol.', '{部屋|へや}の{壁|かべ}に、{憧|あこが}れの{人|ひと}の{大|おお}きなポスターを{貼|は}っています。'),
  tf('q5', 'inference', 'Albin vill veta mer om vad Saki gör på fritiden.', True,
     'Vad gör du på fritiden?', 'アルビンはサキに、{暇|ひま}なときに{何|なに}をしているかを{聞|き}いています。')])
conv = ('Ni pratar om vad unga människor gör på fritiden.',
 ['Vad höll du på med på fritiden när du var femton?', 'Har du samlat på något? Vad?',
  'Är manga lika vanligt bland unga i Sverige som i Japan, tror du?', 'Vem var din idol när du var ung?'])
vd(150, 'vad-tonaringar-gor-pa-fritiden', 'Vad tonåringar gör på fritiden', '{十代|じゅうだい}の{若者|わかもの}の{余暇|よか}の{過|す}ごし{方|かた}',
   'Lär dig berätta om dina intressen och fråga andra vad de gör på fritiden, till exempel i ett mejl till en ny vän.',
   '{自分|じぶん}の{趣味|しゅみ}について{話|はな}し、{新|あたら}しい{友達|ともだち}へのメールなどで、{相手|あいて}が{暇|ひま}なときに{何|なに}をしているかを{聞|き}けるようになります。',
   'B1', reading, conv, tags=['fritid', 'ungdomar', 'intressen'])
