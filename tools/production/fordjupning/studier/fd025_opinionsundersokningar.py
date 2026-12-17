import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.gå-till-angrepp.1', examples=[
    {'sv': 'Hon gick till angrepp mot regeringens politik.', 'ja': '{彼女|かのじょ}は{政府|せいふ}の{政策|せいさく}に{激|はげ}しい{批判|ひはん}を{浴|あ}びせました。'},
    {'sv': 'Båda politikerna ville gå till angrepp mot varandra i debatten.', 'ja': '{討論|とうろん}で、{両方|りょうほう}の{政治家|せいじか}が{互|たが}いに{攻撃|こうげき}しようとしていました。'}],
    explanation={'sv': 'Uttrycket kommer från krig. I en debatt kan man gå till angrepp i stället för att försvara sig: då kritiserar man motståndaren hårt. Man säger gå till angrepp mot någon eller något.',
                 'ja': 'この{表現|ひょうげん}は{戦争|せんそう}から{来|き}ています。{討論|とうろん}では、{自分|じぶん}を{守|まも}る{代|か}わりに{攻撃|こうげき}に{出|で}ることができます。つまり、{相手|あいて}を{激|はげ}しく{批判|ひはん}するのです。「gå till angrepp mot ～（～を{攻撃|こうげき}する）」の{形|かたち}で{使|つか}います。'})

reading = ('Vad visar mätningen?', [
 'På måndagsmorgonen har lokaltidningen en stor rubrik: Gröna partiet går framåt! Enligt en ny opinionsmätning har partiet ökat från 8 till 10 procent. Johan, som läser statistik på universitetet, blir nyfiken och läser mer.',
 'Opinionsundersökningen är gjord av ett opinionsinstitut åt tidningen. Opinionsinstitutet har tillfrågat 1 000 personer i kommunen på telefon. Urvalet är slumpmässigt, och opinionsinstitutet skriver att det är representativt för alla vuxna i kommunen.',
 'Men Johan ser också att svarsfrekvensen bara var 35 procent. De flesta som opinionsinstitutet ringde till ville alltså inte svara. Han undrar om respondenterna verkligen tycker som alla andra.',
 'Längst ner i artikeln står det att felmarginalen är ungefär 2 procentenheter. Att partiet har ökat är alltså inte statistiskt säkerställt. Det röda partiet backar med en procentenhet, men inte heller det är säkert.',
 'På kvällen är det debatt på tv. Debattledaren frågar politikerna vad de tycker om mätningen. Det röda partiets ledare går till angrepp mot Gröna partiet och säger att deras senaste utspel om gratis bussar är alldeles för dyrt. Gröna partiets ledare tillbakavisar kritiken.',
 'Johan visar artikeln för sin pappa. – Väljarstödet har nog inte ändrats så mycket, säger Johan. Vi får vänta på nästa väljarbarometer. Opinionen kan ändras snabbt, men en enda mätning säger inte allt.',
 ], [
  ch('q1', 'detail', 'Hur många personer tillfrågades?', ['1 000', '350', '10', '2 000'],
     'Opinionsinstitutet har tillfrågat 1 000 personer i kommunen på telefon.', '{電話|でんわ}で1,000{人|にん}に{質問|しつもん}しました。'),
  ch('q2', 'detail', 'Hur stor var svarsfrekvensen?', ['35 procent', '10 procent', '2 procent', '100 procent'],
     'Men Johan ser också att svarsfrekvensen bara var 35 procent.', '35パーセントでした。'),
  ch('q3', 'inference', 'Varför är det inte statistiskt säkerställt att partiet har ökat?', ['Skillnaden är mindre än felmarginalen', 'Opinionsinstitutet frågade för många', 'Tidningen skrev fel', 'Mätningen gjordes på nätet'],
     'Att partiet har ökat är alltså inte statistiskt säkerställt.', '{増加|ぞうか}が{誤差|ごさ}の{範囲内|はんいない}だからです。'),
  ch('q4', 'usage', 'Vad gör Gröna partiets ledare när hen tillbakavisar kritiken?', ['Säger bestämt att kritiken inte stämmer', 'Håller med om kritiken', 'Ber om mer tid att svara', 'Lämnar debatten'],
     'Gröna partiets ledare tillbakavisar kritiken.', '{批判|ひはん}は{正|ただ}しくないと、きっぱり{言|い}い{返|かえ}します。'),
  tf('q5', 'inference', 'Johan är säker på att Gröna partiet har fått fler väljare.', False,
     '– Väljarstödet har nog inte ändrats så mycket, säger Johan.', 'ヨハンは{支持|しじ}はあまり{変|か}わっていないだろうと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om opinionsundersökningar och hur man läser dem.',
 ['Har du någon gång blivit tillfrågad i en undersökning? Svarade du?', 'Litar du på opinionsmätningar? Varför eller varför inte?', 'Hur gör man ett urval som är representativt?', 'Kan opinionsmätningar påverka hur människor röstar?'])
fd(25, 'opinionsundersokningar', 'Opinionsundersökningar', '{世論調査|よろんちょうさ}',
   'Lär dig läsa och kritiskt förstå en opinionsmätning och följa hur politikerna diskuterar resultatet.',
   '{世論調査|よろんちょうさ}を{読|よ}んで{批判的|ひはんてき}に{理解|りかい}し、{政治家|せいじか}がその{結果|けっか}についてどう{議論|ぎろん}するかを{追|お}えるようになります。',
   'B2', reading, conv, tags=['debatt', 'opinion', 'statistik'])
