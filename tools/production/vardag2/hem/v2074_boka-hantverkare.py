import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ROT-avdrag.1', explanation={'sv': 'ROT-avdrag är en svensk regel som gör att man betalar mindre när man anlitar en hantverkare för att laga eller bygga om sitt hem. Staten betalar en del av arbetskostnaden, men inte materialet.',
 'ja': '「ROT-avdrag」は、{家|いえ}の{修理|しゅうり}や{改築|かいちく}で{職人|しょくにん}に{頼|たの}むと{支払|しはら}いが{少|すく}なくなるスウェーデンの{制度|せいど}です。{国|くに}が{工賃|こうちん}の{一部|いちぶ}を{負担|ふたん}しますが、{材料|ざいりょう}{費|ひ}は{対象外|たいしょうがい}です。'})

reading = ('Ett nytt golv', [
 'Lena och Ali har ett gammalt golv i vardagsrummet. Det är slitet, och de vill byta det. Ingen av dem kan arbeta med trä, så de bestämmer sig för att anlita en snickare.',
 'Lena ringer tre företag. Alla vill komma på hembesök först och titta på rummet. Hembesöken är gratis.',
 'En vecka senare har de fått tre kostnadsförslag. Det första har ett timpris, så de vet inte riktigt hur mycket det blir till slut. Det andra är mycket dyrt. Det tredje företaget erbjuder ett fast pris.',
 '– Det fasta priset är tryggast, säger Ali. Då vet vi vad det kostar, även om arbetet tar längre tid.',
 'I kostnadsförslaget står arbetskostnaden och materialkostnaden var för sig. Eftersom de använder ROT-avdrag betalar staten en del av arbetskostnaden, men inte materialet.',
 'Snickaren säger att de kan köpa golvet själva. Lena hittar ett fint trägolv på rea i en byggaffär. – Nu blir det ännu billigare, säger hon nöjd.',
 ], [
  ch('q1', 'detail', 'Vem anlitar Lena och Ali?', ['En snickare', 'En elektriker', 'En flyttfirma', 'En målare'],
     'Ingen av dem kan arbeta med trä, så de bestämmer sig för att anlita en snickare.', 'リーナとアリは{大工|だいく}さんに{依頼|いらい}することにします。'),
  tf('q2', 'detail', 'Lena och Ali måste betala för hembesöken.', False,
     'Hembesöken är gratis.', '{訪問|ほうもん}は{無料|むりょう}です。'),
  ch('q3', 'usage', 'Varför tycker Ali att ett fast pris är tryggast?', ['Priset ändras inte, även om arbetet tar längre tid.', 'Det är alltid billigast.', 'Man betalar per timme.', 'Staten betalar allt.'],
     'Då vet vi vad det kostar, även om arbetet tar längre tid.', '{固定|こてい}{料金|りょうきん}なら、{作業|さぎょう}が{長|なが}くかかっても{値段|ねだん}が{変|か}わらないからです。'),
  ch('q4', 'detail', 'Vad betalar staten en del av med ROT-avdrag?', ['Arbetskostnaden', 'Materialkostnaden', 'Hembesöket', 'Hela golvet'],
     'Eftersom de använder ROT-avdrag betalar staten en del av arbetskostnaden, men inte materialet.', 'ROT{控除|こうじょ}では、{国|くに}が{工賃|こうちん}の{一部|いちぶ}を{負担|ふたん}しますが、{材料|ざいりょう}{費|ひ}は{負担|ふたん}しません。'),
  tf('q5', 'inference', 'Lena sparar pengar på materialet.', True,
     'Lena hittar ett fint trägolv på rea i en byggaffär.', 'リーナは{床材|ゆかざい}をセールで{見|み}つけたので、{材料|ざいりょう}{費|ひ}が{安|やす}くなります。'),
 ])
conv = ('Ni pratar om att anlita hantverkare och om vad arbetet kostar.',
 ['Har du anlitat en hantverkare någon gång? Vad gjorde hen?', 'Vill du hellre ha ett fast pris eller betala per timme? Varför?', 'Vad gör du själv hemma, och vad låter du andra göra?', 'Hur hittar man en bra hantverkare i Japan?'])
v2(74, 'boka-hantverkare', 'Boka hantverkare', '{職人|しょくにん}を{頼|たの}む',
   'Lär dig boka en hantverkare, förstå ett kostnadsförslag och jämföra olika sätt att betala för ett arbete hemma.',
   '{職人|しょくにん}を{予約|よやく}し、{見積|みつ}もりを{理解|りかい}して、{家|いえ}の{工事|こうじ}のいろいろな{支払|しはら}い{方|かた}を{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['hemmet', 'hantverkare', 'pengar'])
