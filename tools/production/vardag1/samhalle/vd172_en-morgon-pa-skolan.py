import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.skolgård.1', defSv='Platsen utomhus runt en skola där eleverna är när de inte har lektion.',
    defJa='{学校|がっこう}のまわりの、{授業|じゅぎょう}がないときに{生徒|せいと}が{過|す}ごす{屋外|おくがい}の{場所|ばしょ}。')
fix('s.skolbibliotek.1', defSv='Ett rum i en skola där elever och lärare kan låna böcker.',
    defJa='{学校|がっこう}の{中|なか}にある、{生徒|せいと}と{先生|せんせい}が{本|ほん}を{借|か}りられる{部屋|へや}。')
fix('s.bibliotekarie.1', defSv='En person som arbetar på ett ställe där man lånar böcker, till exempel ett skolbibliotek.',
    defJa='{学校図書館|がっこうとしょかん}など、{本|ほん}を{借|か}りられる{場所|ばしょ}で{働|はたら}く{人|ひと}。')
fix('s.läsesal.1', defSv='Ett tyst rum där man kan sitta och läsa, till exempel i ett skolbibliotek.',
    defJa='{学校図書館|がっこうとしょかん}などにある、{座|すわ}って{本|ほん}を{読|よ}むための{静|しず}かな{部屋|へや}。')
fix('s.skönlitteratur.1', examples=[
    {'sv': 'Hon läser mest skönlitteratur på semestern.', 'ja': '{彼女|かのじょ}は{休暇|きゅうか}には{主|おも}に{小説|しょうせつ}を{読|よ}みます。'},
    {'sv': 'Skolbiblioteket köper in mer skönlitteratur för unga.', 'ja': '{学校図書館|がっこうとしょかん}は{若|わか}い{人|ひと}{向|む}けの{文学|ぶんがく}をもっと{買|か}い{入|い}れています。'}],
    explanation={'sv': 'Skönlitteratur är böcker som en författare har hittat på: långa och korta berättelser, sagor och spännande böcker om brott. I ett skolbibliotek står skönlitteraturen ofta för sig, och böckerna står i ordning efter författarens efternamn.',
    'ja': '「skönlitteratur」は、{作家|さっか}が{考|かんが}え{出|だ}した{作品|さくひん}の{本|ほん}です。{長|なが}い{物語|ものがたり}や{短|みじか}い{物語|ものがたり}、{童話|どうわ}、{推理小説|すいりしょうせつ}などがあります。{学校図書館|がっこうとしょかん}では、{文学|ぶんがく}の{本|ほん}はたいてい{別|べつ}の{棚|たな}にあり、{作家|さっか}の{名字|みょうじ}の{順|じゅん}に{並|なら}んでいます。'})
fix('s.facklitteratur.1', explanation={'sv': 'Facklitteratur är böcker som handlar om verkligheten och som man läser för att lära sig något. Det kan vara kokböcker, böcker om historia, biografier eller handböcker. Motsatsen är skönlitteratur. I svenska skolbibliotek står facklitteraturen ofta i ordning efter ämne, och varje ämne har en egen bokstav på hyllan.',
    'ja': '「facklitteratur」は、{現実|げんじつ}のことを{扱|あつか}い、{何|なに}かを{学|まな}ぶために{読|よ}む{本|ほん}です。{料理|りょうり}の{本|ほん}、{歴史|れきし}の{本|ほん}、{伝記|でんき}、{手引|てび}き{書|しょ}などがあります。{反対|はんたい}の{言葉|ことば}は「skönlitteratur」です。スウェーデンの{学校図書館|がっこうとしょかん}では、ノンフィクションはたいてい{分野|ぶんや}ごとに{並|なら}べられ、{分野|ぶんや}ごとに{棚|たな}に{決|き}まったアルファベットが{付|つ}いています。'})
reading = ('Vaktmästarens morgon', [
 'Klockan sex på morgonen låser Olle upp skolbyggnaden. Han är vaktmästare på skolan och kommer alltid först. Det har snöat i natt, så han börjar med att ta bort snön på skolgården innan eleverna kommer.',
 'Sedan går han in. I ett klassrum på andra våningen fungerar inte lampan. Olle byter den och ställer stolarna i ordning. Efter det går han till gymnastiksalen och lägger fram bollar till den första lektionen.',
 'Vid åtta kommer Maria. Hon är bibliotekarie och arbetar i skolbiblioteket. Olle bär in två stora lådor med nya böcker till henne. – Tack! säger Maria. Nu har vi äntligen fler böcker för de äldre eleverna.',
 'Maria öppnar lådorna. Böckerna med berättelser ställer hon bland skönlitteraturen, i ordning efter författarens namn. Böckerna om djur, historia och matlagning hör till facklitteraturen och får en plats efter ämne.',
 'Längst in i skolbiblioteket finns en liten läsesal. Där sitter redan två elever och läser före lektionen. Olle går tyst förbi och dricker sitt kaffe i personalrummet. Nu börjar skoldagen.'],
 [ch('q1', 'detail', 'Vad gör Olle först på morgonen?', ['Tar bort snön på skolgården', 'Byter en lampa', 'Lägger fram bollar', 'Dricker kaffe'],
     'Det har snöat i natt, så han börjar med att ta bort snön på skolgården innan eleverna kommer.', '{夜|よる}に{雪|ゆき}が{降|ふ}ったので、まず{校庭|こうてい}の{雪|ゆき}をどけます。'),
  ch('q2', 'detail', 'Var arbetar Maria?', ['I skolbiblioteket', 'I gymnastiksalen', 'I ett klassrum', 'På skolgården'],
     'Hon är bibliotekarie och arbetar i skolbiblioteket.', 'マリアは{司書|ししょ}で、{学校図書館|がっこうとしょかん}で{働|はたら}いています。'),
  tf('q3', 'usage', 'En bok om djur hör till skönlitteraturen.', False,
     'Böckerna om djur, historia och matlagning hör till facklitteraturen och får en plats efter ämne.', '{動物|どうぶつ}の{本|ほん}は{事実|じじつ}を{伝|つた}える{本|ほん}なので、ノンフィクションです。'),
  ch('q4', 'usage', 'Hur ställer Maria böckerna med berättelser?', ['I ordning efter författarens namn', 'I ordning efter ämne', 'Efter hur stora de är', 'Efter färgen på boken'],
     'Böckerna med berättelser ställer hon bland skönlitteraturen, i ordning efter författarens namn.', '{物語|ものがたり}の{本|ほん}は{作家|さっか}の{名前|なまえ}の{順|じゅん}に{並|なら}べます。'),
  tf('q5', 'inference', 'Olle går tyst förbi läsesalen för att inte störa eleverna.', True,
     'Olle går tyst förbi och dricker sitt kaffe i personalrummet.', '{閲覧室|えつらんしつ}では{静|しず}かにしなければならないので、オッレは{静|しず}かに{通|とお}ります。')])
conv = ('Ni pratar om skolor ni har gått i, i Japan och i Sverige.',
 ['Hur såg skolbyggnaden och skolgården ut i din skola?', 'Fanns det ett skolbibliotek? Vad lånade du där?',
  'Läser du hellre skönlitteratur eller facklitteratur? Varför?', 'Vem tog hand om skolbyggnaden i din skola i Japan? Vem städade?'])
vd(172, 'en-morgon-pa-skolan', 'En morgon på skolan', '{学校|がっこう}の{朝|あさ}',
   'Lär dig berätta om rummen och platserna i en skola, vem som arbetar där och hur böckerna står i skolbiblioteket.',
   '{学校|がっこう}の{部屋|へや}や{場所|ばしょ}、そこで{働|はたら}く{人|ひと}、{学校図書館|がっこうとしょかん}での{本|ほん}の{並|なら}べ{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'skola', 'böcker'])
