import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Allt måste skrivas ner', [
 'En utgrävning förstör det som man gräver. När jorden är borta kan ingen lägga tillbaka den. Därför säger Karin alltid samma sak till nya arkeologer: – Det vi inte dokumenterar finns inte längre. Dokumentationen är platsens minne.',
 'Varje morgon lägger Yuki ut ett rutnät med snören över ytan. Varje ruta är två meter på varje sida. När hon hittar något skriver hon en anteckning om fyndet och om lagret det låg i. Allt detta är fyndets kontext. Jorden från rutan bär hon bort i en hink.',
 'Sedan fotograferar hon fyndet där det ligger, med en skalstock bredvid. På så sätt ser man hur stort föremålet är. Profilerna ritar hon på millimeterpapper, med måttband och linjal som hjälp. En sektionsritning visar alla lager från sidan.',
 'Till sist kommer Ali med totalstationen. Han mäter in fyndet, och apparaten ger tre koordinater: två för platsen och en för höjden. Först då får Yuki lägga fyndet i en fyndpåse med ett nummer.',
 'Under det första årtusendet efter Kristus låg det en by på platsen. På kvällen registrerar Ali allt i en databas på datorn: nummer, koordinater, lager och foton. – Om hundra år kan någon fortfarande se exakt var varje skärva låg, säger han. Det är därför vi har så mycket papper.',
 ], [
  ch('q1', 'inference', 'Varför är dokumentationen så viktig?', ['Utgrävningen förstör det som man gräver', 'Länsstyrelsen vill ha många foton', 'Arkeologerna tycker om att rita', 'Fynden kan säljas senare'],
     'En utgrävning förstör det som man gräver. När jorden är borta kan ingen lägga tillbaka den.', '{発掘|はっくつ}は{掘|ほ}ったものを{壊|こわ}してしまうからです。', correct=3),
  ch('q2', 'usage', 'Varför ligger det en skalstock bredvid fyndet på fotot?', ['För att man ska se hur stort det är', 'För att fyndet inte ska flytta sig', 'För att markera vem som hittade det', 'För att skydda fyndet mot solen'],
     'På så sätt ser man hur stort föremålet är.', '{物|もの}の{大|おお}きさがわかるようにするためです。', correct=1),
  ch('q3', 'detail', 'Vad gör Ali med totalstationen?', ['Han mäter in fyndet', 'Han fotograferar fyndet', 'Han sållar jorden', 'Han daterar fyndet'],
     'Han mäter in fyndet, och apparaten ger tre koordinater: två för platsen och en för höjden.', 'トータルステーションで{遺物|いぶつ}の{位置|いち}を{測量|そくりょう}します。', correct=0),
  tf('q4', 'detail', 'Yuki lägger fyndet i en fyndpåse innan det har mätts in.', False,
     'Först då får Yuki lägga fyndet i en fyndpåse med ett nummer.', '{測量|そくりょう}が{終|お}わってから、{遺物|いぶつ}{袋|ぶくろ}に{入|い}れます。'),
  tf('q5', 'inference', 'Även efter utgrävningen kan man veta var fynden låg.', True,
     '– Om hundra år kan någon fortfarande se exakt var varje skärva låg, säger han.', 'データベースに{記録|きろく}があるので、{後|あと}からでも{位置|いち}がわかります。'),
 ])
conv = ('Ni pratar om hur man dokumenterar en utgrävning och varför det är viktigt.',
 ['Hur dokumenterar du viktiga saker i ditt eget liv?', 'Tycker du att foton eller ritningar är bäst för att visa hur något var?', 'Varför är fyndets kontext så viktig?', 'Vad skulle hända om en arkeolog glömde att mäta in sina fynd?'])
fd(160, 'dokumentation-i-falt', 'Dokumentation i fält', '{現場|げんば}での{記録|きろく}',
   'Lär dig varför allt måste dokumenteras när man gräver, och hur det går till. Du får veta hur arkeologer fotograferar, ritar och mäter in fynd, varför kontexten är viktig och hur allt sparas i en databas.',
   '{発掘|はっくつ}のときになぜすべてを{記録|きろく}しなければならないのか、そしてそれをどう{行|おこな}うのかを{学|まな}びます。{考古学者|こうこがくしゃ}が{遺物|いぶつ}をどう{撮影|さつえい}し、{描|か}き、{測量|そくりょう}するのか、なぜ{出土|しゅつど}{状況|じょうきょう}が{大切|たいせつ}なのか、そしてすべてがどうデータベースに{保存|ほぞん}されるのかがわかります。',
   'B2', reading, conv, tags=['arkeologi', 'kulturarv', 'dokumentation'])
