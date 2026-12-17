import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.beräkning.1', explanation={
    'sv': 'En beräkning är när man räknar ut något, till exempel ett pris eller en sträcka. Ordet är lite formellt; i vardagen säger man ofta att man räknar ut något. Enligt en beräkning betyder att någon har räknat fram en siffra, som inte alltid är helt säker.',
    'ja': '「beräkning」は、{値段|ねだん}や{距離|きょり}などを{計算|けいさん}することです。{少|すこ}しかたい{言葉|ことば}で、ふだんは「räkna ut」をよく{使|つか}います。「enligt en beräkning（ある{試算|しさん}によると）」は、{誰|だれ}かが{計算|けいさん}して{出|だ}した{数字|すうじ}で、いつも{確実|かくじつ}とはかぎりません。'})
# Orden hade inga okända ordformer längs vägen; bara texten skrivs om.
reading = ('Räkna i rätt ordning', [
 'När ett uttryck har flera räknesätt, måste alla räkna i samma ordning. Annars kan två personer få olika svar på samma uppgift. Därför finns det prioriteringsregler. De säger att det som står inom parentes går före allt annat. Sedan kommer potenser, därefter gånger och delat med, och sist plus och minus.',
 'En potens består av ett tal och en exponent. Exponenten är det lilla talet uppe till höger. I 5³ är exponenten 3, och 5³ = 5 · 5 · 5 = 125. När exponenten är 2, säger man att talet står i kvadrat. Sju i kvadrat är alltså 7 · 7 = 49.',
 'Om två räknesätt har samma plats i reglerna, räknar man från vänster till höger. Titta på 12 − 4 + 3. Först räknar man 12 − 4 = 8, och sedan 8 + 3 = 11. Den som börjar med 4 + 3 får 12 − 7 = 5, och det är fel.',
 'Ett långt uttryck kan se krångligt ut. Då kan man förenkla det, alltså skriva om det kortare utan att värdet ändras. Uttrycket 3x + 2 + 4x − 1 kan man skriva om till 7x + 1. Då blir varje beräkning lättare. Om x = 2, blir värdet 7 · 2 + 1 = 15.',
 'På ett prov vill läraren se hela uträkningen, inte bara svaret. Om man skriver ett steg på varje rad, är det lätt att hitta ett fel. Läraren kan också se att man har följt prioriteringsreglerna.'],
 [ch('q1', 'detail', 'Vad går före allt annat enligt prioriteringsreglerna?', ['Det som står inom parentes', 'Potenser', 'Gånger och delat med', 'Plus och minus'],
     'De säger att det som står inom parentes går före allt annat.', 'かっこの{中|なか}の{計算|けいさん}が{何|なに}よりも{先|さき}です。'),
  ch('q2', 'inference', 'Vad blir fyra i kvadrat?', ['16', '8', '6', '44'],
     'Sju i kvadrat är alltså 7 · 7 = 49.', '{同|おな}じように、4の2{乗|じょう}は4 × 4 = 16です。'),
  tf('q3', 'detail', 'I 12 − 4 + 3 ska man först räkna ut 4 + 3.', False,
     'Först räknar man 12 − 4 = 8, och sedan 8 + 3 = 11.', '{左|ひだり}から{右|みぎ}へ{計算|けいさん}するので、まず12 − 4をします。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Läraren vill se hela …, inte bara svaret.”', ['uträkningen', 'exponenten', 'potensen', 'parentesen'],
     'På ett prov vill läraren se hela uträkningen, inte bara svaret.', '{答|こた}えだけでなく、{計算|けいさん}の{途中|とちゅう}を{全部|ぜんぶ}{見|み}たいので「uträkningen」です。'),
  tf('q5', 'inference', 'När man förenklar ett uttryck, ändras dess värde.', False,
     'Då kan man förenkla det, alltså skriva om det kortare utan att värdet ändras.', '{式|しき}を{簡単|かんたん}にしても、{値|あたい}は{変|か}わりません。')])
conv = ('Ni pratar om hur man räknar och skriver när man löser uppgifter.',
 ['Vilken ordning lärde du dig för räknesätten i skolan i Japan?', 'Skriver du hela uträkningen, eller räknar du mest i huvudet? Varför?',
  'Vad tycker du är krångligt i matematik? Hur brukar du göra det enklare?', 'Vilka saker går före allt annat för dig när du studerar?'])
gk(134, 'rakna-i-ratt-ordning-och-forenkla', 'Räkna i rätt ordning och förenkla', '{正|ただ}しい{順序|じゅんじょ}での{計算|けいさん}と{式|しき}の{簡略化|かんりゃくか}',
   'Lär dig i vilken ordning man räknar när ett uttryck har flera räknesätt, hur potenser fungerar och hur man skriver ett uttryck kortare utan att värdet ändras.',
   '{式|しき}にいくつもの{計算|けいさん}があるときにどの{順序|じゅんじょ}で{計算|けいさん}するか、{累乗|るいじょう}のしくみ、そして{値|あたい}を{変|か}えずに{式|しき}を{短|みじか}く{書|か}く{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['matematik', 'algebra'])
