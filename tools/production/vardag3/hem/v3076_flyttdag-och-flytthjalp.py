import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Flyttdagen', [
 'Sara och Ali har fått en större lägenhet att hyra, och nu är det flyttdag. De får nycklarna till den nya lägenheten klockan tio, och utflyttningen från den gamla måste vara klar samma dag.',
 'Ali hämtar en hyrbil med släpvagn klockan sju. Fyra vänner kommer och ger flytthjälp. Alla lastar kartonger och möbler.',
 'De kör tre flyttlass. Vid den nya lägenheten börjar de lasta av och bär upp allt i trappan, för hissen är för liten för soffan.',
 'På eftermiddagen är alla trötta och svettiga. Köksstolarna ska komma med det sista flyttlasset, så Sara tar fram några fällbara stolar från balkongen. Hon bjuder på pizza som tack för hjälpen.',
 'Sedan åker Ali tillbaka till den gamla lägenheten och städar. Vid besiktningen tittar vicevärden på golven och väggarna. Allt ser bra ut, och Ali lämnar över nycklarna.',
 'På kvällen gör Sara en adressändring på nätet. – Nästa gång vi flyttar köper vi färre saker, säger hon och skrattar.'],
 [ch('q1', 'detail', 'Vad hämtar Ali klockan sju?', ['En hyrbil med släpvagn', 'Nycklarna', 'Pizza', 'Kartonger'],
     'Ali hämtar en hyrbil med släpvagn klockan sju.', 'アリは7{時|じ}に、トレーラー{付|つ}きのレンタカーを{取|と}りに{行|い}きます。'),
  ch('q2', 'detail', 'Hur många flyttlass kör de?', ['Tre', 'Ett', 'Två', 'Fyra'],
     'De kör tre flyttlass.', '{荷物|にもつ}を3{回|かい}に{分|わ}けて{運|はこ}びます。'),
  tf('q3', 'inference', 'Soffan får inte plats i hissen.', True,
     'Vid den nya lägenheten börjar de lasta av och bär upp allt i trappan, för hissen är för liten för soffan.', 'エレベーターがソファには{小|ちい}さすぎるので、{階段|かいだん}で{運|はこ}びます。'),
  ch('q4', 'usage', 'Varför är det bra att stolarna är fällbara?', ['Man kan vika ihop dem när man inte använder dem.', 'De är mycket tunga.', 'De har hjul.', 'De är svettiga.'],
     'Köksstolarna ska komma med det sista flyttlasset, så Sara tar fram några fällbara stolar från balkongen.', '{折|お}りたたみ{椅子|いす}は、{使|つか}わないときにたためるので{場所|ばしょ}をとりません。'),
  tf('q5', 'detail', 'Vicevärden hittar skador vid besiktningen.', False,
     'Allt ser bra ut, och Ali lämnar över nycklarna.', '{点検|てんけん}では{問題|もんだい}はなく、アリは{鍵|かぎ}を{返|かえ}します。')])
conv = ('Ni pratar om flyttdagen: att hyra bil, få flytthjälp, lasta och bära, och vad man gör med den gamla bostaden, i Sverige och i Japan.',
 ['Hur många gånger har du flyttat?', 'Vem hjälpte dig när du flyttade senast?', 'Hyr man ofta en bil eller ett företag när man flyttar i Japan?', 'Vad är det jobbigaste med en flyttdag?'])
v3(76, 'flyttdag-och-flytthjalp', 'Flyttdag och flytthjälp', '{引|ひ}っ{越|こ}しの{日|ひ}と{手伝|てつだ}い',
   'Du lär dig att planera och prata om en flyttdag, från att hyra bil och lasta till att städa och lämna den gamla bostaden.',
   'レンタカーを{借|か}りて{荷物|にもつ}を{積|つ}むことから、{掃除|そうじ}をして{古|ふる}い{住|す}まいを{出|で}ることまで、{引|ひ}っ{越|こ}しの{日|ひ}の{計画|けいかく}を{立|た}てて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet'])
