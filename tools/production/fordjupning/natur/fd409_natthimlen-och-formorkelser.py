import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att läsa himlen', [
 'Förr trodde många att himlen var ett fast tak över en platt jord. Det kallades himlavalvet, och stjärnorna satt fast på det. Därför kallade man vanliga stjärnor fixstjärnor. De höll sig på samma plats i förhållande till varandra, medan planeterna långsamt vandrade mellan dem.',
 'Redan för tusentals år sedan delade människor in stjärnorna i grupper som de tyckte liknade djur eller personer. En sådan grupp kallas en stjärnbild. I dag finns det 88 officiella stjärnbilder. Stjärnorna i en stjärnbild ligger ofta mycket långt från varandra, men från jorden ser de ut att höra ihop.',
 'En del stjärnor är ljusstarka och syns även inne i en stad. Andra är ljussvaga och syns bara när det är riktigt mörkt. En stjärnklar natt långt från staden kan man se flera tusen stjärnor med blotta ögat. I Sverige är Karlavagnen lätt att hitta. Det är sju ljusstarka stjärnor på den norra himlen, och de syns hela året.',
 'Ibland händer det något ovanligt på himlen. Vid en solförmörkelse kommer månen mellan jorden och solen. Om månen täcker hela solen mörknar himlen mitt på dagen, och fåglarna slutar sjunga. Man får aldrig titta direkt på solen, inte ens när den är nästan helt täckt. Då behöver man förmörkelseglasögon.',
 'Vid en månförmörkelse hamnar jorden mellan solen och månen, och jordens skugga faller på månen. Månen försvinner ändå inte. En del av solljuset böjs genom jordens luft och når månen, och då ser den mörkt röd ut. Det kallas en blodmåne, och en sådan månförmörkelse kan man titta på utan skydd.'],
 [ch('q1', 'detail', 'Hur många officiella stjärnbilder finns det i dag?', ['88', '7', '12', 'Flera tusen'],
     'I dag finns det 88 officiella stjärnbilder.', '{現在|げんざい}、{公式|こうしき}の{星座|せいざ}は88あります。'),
  tf('q2', 'inference', 'Stjärnorna i en stjärnbild ligger alltid nära varandra.', False,
     'Stjärnorna i en stjärnbild ligger ofta mycket långt från varandra, men från jorden ser de ut att höra ihop.', '{星座|せいざ}の{星|ほし}はとても{離|はな}れていることが{多|おお}く、{地球|ちきゅう}からまとまって{見|み}えるだけです。'),
  ch('q3', 'usage', 'Vilket ord beskriver en stjärna som är svår att se?', ['Ljussvag', 'Ljusstark', 'Stjärnklar', 'Mörk'],
     'Andra är ljussvaga och syns bara när det är riktigt mörkt.', '「ljussvag」な{星|ほし}は、{本当|ほんとう}に{暗|くら}いときにしか{見|み}えません。'),
  ch('q4', 'detail', 'Vad behöver man för att titta på en solförmörkelse?', ['Förmörkelseglasögon', 'Ingenting', 'En vanlig lampa', 'En karta'],
     'Då behöver man förmörkelseglasögon.', '{日食|にっしょく}を{見|み}るには{日食|にっしょく}グラスが{必要|ひつよう}です。'),
  tf('q5', 'detail', 'En blodmåne kan man titta på utan skydd.', True,
     'Det kallas en blodmåne, och en sådan månförmörkelse kan man titta på utan skydd.', '{赤|あか}い{月|つき}（{皆既月食|かいきげっしょく}）は、{何|なに}も{使|つか}わずに{見|み}てもかまいません。')])
conv = ('Ni pratar om stjärnhimlen och om förmörkelser.',
 ['Vilka stjärnbilder känner du till, och vad heter de på japanska?', 'Har du sett en solförmörkelse eller en blodmåne?',
  'Var kan man se en riktigt stjärnklar himmel där du bor?', 'Finns det berättelser om stjärnor i Japan, till exempel Tanabata?'])
fd(409, 'natthimlen-och-formorkelser', 'Natthimlen och förmörkelser', '{夜空|よぞら}と{食|しょく}',
   'Lär dig beskriva vad man kan se på natthimlen och förklara vad som händer vid en sol- och en månförmörkelse.',
   '{夜空|よぞら}に{見|み}えるものを{説明|せつめい}し、{日食|にっしょく}と{月食|げっしょく}のときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['astronomi', 'stjärnor'])
