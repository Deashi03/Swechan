import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.saga.2', defSv='En lång berättelse från medeltidens Island om släkter och kungar på vikingatiden.',
    defJa='ヴァイキング{時代|じだい}の{一族|いちぞく}や{王|おう}について{語|かた}った、{中世|ちゅうせい}アイスランドの{長|なが}い{物語|ものがたり}。')
fix('s.serie.3', explanation={'sv': 'På svenska heter det serie, och en tidning med serier är en serietidning. Japansk manga kallas också manga på svenska. På biblioteket finns serier för både barn och vuxna.',
    'ja': 'スウェーデン{語|ご}では「serie」と{言|い}い、{漫画|まんが}の{雑誌|ざっし}は「serietidning」です。{日本|にほん}のマンガは、スウェーデン{語|ご}でも「manga」と{呼|よ}ばれます。{図書館|としょかん}には{子|こ}ども{向|む}けにも{大人|おとな}{向|む}けにも{漫画|まんが}があります。'})
fix('s.bokslukare.1', explanation={'sv': 'En bokslukare läser böcker lika snabbt som en hungrig person äter. Ordet är positivt och lite skämtsamt. Japanskan säger i stället att någon är en bokmask, 本の虫.',
    'ja': '「bokslukare」は、お{腹|なか}をすかせた{人|ひと}が{食|た}べるように、{本|ほん}を{次々|つぎつぎ}と{速|はや}く{読|よ}む{人|ひと}です。よい{意味|いみ}の、{少|すこ}しユーモラスな{言葉|ことば}です。{日本語|にほんご}では「{本|ほん}の{虫|むし}」と{言|い}います。'})

reading = ('En lördag på barnavdelningen', [
 'Varje lördag går Aiko till biblioteket med Mia och Leo. Det kostar ingenting att låna böcker där. Leo lånar en bilderbok om en hund. Han är för stor för pekböcker nu, säger han. På kvällen vill han ha en godnattsaga, och Aiko ska läsa högt. Han vill höra en saga om ett troll.',
 'Leo tittar länge på bilderna. – Vem har ritat dem? frågar han. Aiko visar namnet på boken: boken har både en författare och en illustratör. I Japan läste Aiko också många bilderböcker som barn, och hon tycker att illustrationerna är lika viktiga som texten. – Bilderna levandegör berättelsen, säger hon.',
 'Mia har börjat läsa själv. Hon väljer en kapitelbok och några lättlästa serier. Hon gillar mest böcker om äventyr. Hon är en riktig bokslukare och läser ut en bok på två dagar. Bibliotekarien hjälper henne att hitta böcker i rätt läsålder.',
 'Aiko lånar en ungdomsbok åt sig själv. Det är en uppväxtskildring om en flicka som flyttar från Iran till Sverige. – Den är enkel att läsa men handlar om svåra saker, säger bibliotekarien.',
 'När de går hem har Mia också lånat Pippi Långstrump, en klassiker från 1945. Aiko läste den på japanska när hon var liten. – Nu kan vi läsa den på svenska tillsammans, säger Mia.',
 ], [
 ch('q1', 'detail', 'Vad lånar Leo?', ['En bilderbok om en hund', 'En pekbok', 'En kapitelbok', 'En serietidning'],
    'Leo lånar en bilderbok om en hund.',
    'レオは{犬|いぬ}の{絵本|えほん}を{借|か}ります。', correct=1),
 ch('q2', 'detail', 'Vad tycker Aiko om illustrationerna?', ['Att de är lika viktiga som texten', 'Att de är onödiga', 'Att de är för svåra för barn', 'Att de är bättre i Japan'],
    'I Japan läste Aiko också många bilderböcker som barn, och hon tycker att illustrationerna är lika viktiga som texten. – Bilderna levandegör berättelsen, säger hon.',
    'アイコは、{絵|え}は{文章|ぶんしょう}と{同|おな}じくらい{大切|たいせつ}だと{思|おも}っています。', correct=2),
 ch('q3', 'usage', 'Varför kallas Mia en bokslukare?', ['Hon läser mycket och fort', 'Hon tycker inte om böcker', 'Hon skriver egna böcker', 'Hon ritar i böckerna'],
    'Hon är en riktig bokslukare och läser ut en bok på två dagar.',
    'ミアは{本|ほん}を2{日|ふつか}で{読|よ}み{終|お}えてしまうほど、たくさん{速|はや}く{読|よ}むからです。', correct=1),
 tf('q4', 'detail', 'Aiko lånar en ungdomsbok åt sig själv.', True,
    'Aiko lånar en ungdomsbok åt sig själv.',
    'アイコは{自分|じぶん}のためにヤングアダルト{向|む}けの{本|ほん}を{借|か}ります。'),
 tf('q5', 'inference', 'Pippi Långstrump är en ny bok.', False,
    'När de går hem har Mia också lånat Pippi Långstrump, en klassiker från 1945.',
    '「{長|なが}くつ{下|した}のピッピ」は1945{年|ねん}の{古典|こてん}です。'),
 ])
conv = ('Ni pratar om böcker för barn och unga.', ['Vilken bok läste du som barn?', 'Läste någon högt för dig när du var liten?', 'Läser du serier eller manga? Vilka?', 'Vilken barnbok från ditt land tycker du att svenska barn borde läsa?'])
fo(242, 'barn-och-ungdomslitteratur', 'Barn- och ungdomslitteratur', '{児童|じどう}・ヤングアダルト{文学|ぶんがく}',
   'Du lär dig tala om böcker för barn och unga: vilka sorters böcker som passar i olika åldrar, hur bilder och text samarbetar och hur du hittar rätt bok på bibliotekets barnavdelning.',
   '{子|こ}どもや{若者|わかもの}{向|む}けの{本|ほん}について{話|はな}せるようになります。{年齢|ねんれい}に{合|あ}った{本|ほん}の{種類|しゅるい}、{絵|え}と{文章|ぶんしょう}がどのように{協力|きょうりょく}しているか、そして{図書館|としょかん}の{児童|じどう}コーナーで{合|あ}った{本|ほん}を{見|み}つける{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['litteratur', 'böcker', 'barn'], factSources=[{'text': 'Astrid Lindgrens Pippi Långstrump kom ut 1945.', 'source': 'Astrid Lindgren Company; Nationalencyklopedin', 'checked': '2026-11-26', 'recheck': 'aldrig'}, {'text': 'Det är gratis att låna böcker på folkbiblioteken i Sverige.', 'source': 'Bibliotekslagen (2013:801), 9 §', 'checked': '2026-11-26', 'recheck': 'årligen'}])
