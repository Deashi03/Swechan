import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.i-storlek-med.1', usageNote={'sv': 'Efter i storlek med kommer en sak som alla känner till. Verbet motsvara jämför också, men det kan handla om mycket mer än storlek, till exempel pengar och mått. Ungefär lika stor säger samma sak med enklare ord.',
    'ja': 'i storlek med のあとには、だれでも{知|し}っている{物|もの}が{来|き}ます。{動詞|どうし}の motsvara も{比|くら}べるときに{使|つか}いますが、{大|おお}きさだけでなく、お{金|かね}や{量|りょう}など、もっといろいろなことに{使|つか}えます。ungefär lika stor は{同|おな}じことをもっと{簡単|かんたん}な{言葉|ことば}で{言|い}います。'})
reading = ('Loppet i parken', [
 'I lördags var det ett stort lopp i stadens park. Tusentals människor sprang fem kilometer. Elsa hjälpte till tillsammans med ett tiotal kollegor från jobbet.',
 'Först delade de ut lappar med nummer som man satte på tröjan. Lapparna låg i nummerordning i stora lådor, så det gick fort att hitta rätt. Totalt sprang över tre tusen personer.',
 'Ett flertal personer sprang mycket fort, men de flesta höll ett lugnt tempo och pratade med varandra. Några gick hela vägen och tittade på träden.',
 'Vid målet fick alla ett äpple i storlek med en liten boll. Elsa hade bakat ett dussin bullar till de andra som hjälpte till. Efter fem minuter var de slut.',
 'Elsas dotter Ida, som är sju år, tittade på alla människor. – Är det fler här än i hela världen? frågade hon. – Nej, sa Elsa och skrattade. I världen bor det över åtta miljarder människor. I jämförelse med det är vi inte så många.'],
 [ch('q1', 'detail', 'Hur många från jobbet hjälpte till tillsammans med Elsa?', ['Ungefär tio', 'Ungefär tusen', 'Tolv', 'Tre'],
     'Elsa hjälpte till tillsammans med ett tiotal kollegor från jobbet.', '「ett tiotal」は「10{人|にん}ぐらい」という{意味|いみ}です。'),
  tf('q2', 'usage', 'Det var svårt att hitta rätt nummer i lådorna.', False,
     'Lapparna låg i nummerordning i stora lådor, så det gick fort att hitta rätt.', '{番号|ばんごう}が{番号順|ばんごうじゅん}に{並|なら}んでいたので、すぐに{見|み}つかりました。'),
  ch('q3', 'detail', 'Hur sprang de flesta?', ['I lugnt tempo', 'Mycket fort', 'Baklänges', 'Bara en kilometer'],
     'Ett flertal personer sprang mycket fort, men de flesta höll ett lugnt tempo och pratade med varandra.', 'ほとんどの{人|ひと}は、ゆっくりしたペースで{話|はな}しながら{走|はし}りました。'),
  ch('q4', 'usage', 'Elsa bakade ett dussin bullar. Hur många var det?', ['Tolv', 'Tio', 'Tjugo', 'Hundra'],
     'Elsa hade bakat ett dussin bullar till de andra som hjälpte till.', '「ett dussin」は12{個|こ}です。'),
  tf('q5', 'inference', 'De andra som hjälpte till tyckte om Elsas bullar.', True,
     'Efter fem minuter var de slut.', 'パンは5{分|ふん}でなくなったので、みんなが{気|き}に{入|い}ったことがわかります。')])
conv = ('Ni pratar om stora och små antal: hur man säger ungefär hur många det är, och hur man beskriver storlek.',
 ['Har du varit med i ett lopp eller ett stort evenemang? Hur många var ni ungefär?', 'Köper man saker i dussin i Japan? Vad då?',
  'Vad brukar du jämföra en storlek med när du inte vet exakta mått?', 'Vilket tempo har du på morgonen: lugnt eller högt?'])
vd(161, 'antal-och-ordningstal', 'Säga hur många och hur stort', '{数|かず}と{大|おお}きさを{言|い}う',
   'Lär dig säga ungefär hur många det är, räkna ihop ett antal och beskriva storlek genom att jämföra med något du känner till.',
   'だいたい{何人|なんにん}・{何個|なんこ}あるかを{言|い}い、{数|かず}を{合計|ごうけい}し、よく{知|し}っているものと{比|くら}べて{大|おお}きさを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'tal', 'antal'],
   factSources=[{'text': 'Det bor över åtta miljarder människor på jorden.', 'source': 'FN, World Population Prospects 2024', 'checked': TODAY, 'recheck': 'aldrig'}])
