import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En laboration steg för steg', [
 'I en laboration ska studenterna göra en saltlösning och sedan rena den från sand. Först går läraren igenom säkerheten. Ämnen som luktar starkt eller ger farliga gaser ska man alltid arbeta med i dragskåpet. Där sugs luften hela tiden ut, så att gaserna inte kommer ut i rummet.',
 'Sedan ska studenterna väga upp tio gram salt. De ställer en tom bägare på vågen och tarerar den, alltså ställer vågen på noll. Då visar vågen bara massan av det salt som de häller i, och inte bägarens.',
 'Nästa steg är att mäta 100 milliliter vatten i en mätcylinder. Det är svårare än det låter. I ett smalt glas är vattenytan inte rak, utan den böjer sig upp mot glaset. Den böjda ytan kallas menisk. Man ska läsa av vid meniskens lägsta punkt och hålla mätcylindern i ögonhöjd. Om man tittar uppifrån, blir värdet fel.',
 'Nu blandar studenterna saltet och vattnet, och läraren häller i lite sand. Uppgiften är att separera sanden från saltlösningen. Det gör man genom att filtrera blandningen.',
 'Studenterna viker ett filterpapper och lägger det i en tratt. Tratten står i en kolv. När de häller blandningen genom tratten, rinner saltlösningen igenom filterpappret, men sandkornen är för stora och stannar kvar. Saltet kan man däremot inte filtrera bort, eftersom det har löst sig i vattnet. För att få tillbaka saltet måste man värma lösningen, så att vattnet blir ånga.'],
 [ch('q1', 'detail', 'Var ska man arbeta med ämnen som ger farliga gaser?', ['I dragskåpet', 'Vid vågen', 'Vid fönstret', 'I en mätcylinder'],
     'Ämnen som luktar starkt eller ger farliga gaser ska man alltid arbeta med i dragskåpet.', '{強|つよ}いにおいや{危険|きけん}なガスを{出|だ}す{物質|ぶっしつ}は、ドラフトの{中|なか}で{扱|あつか}います。'),
  ch('q2', 'usage', 'Vad betyder det att tarera vågen?', ['Att ställa vågen på noll med bägaren på', 'Att väga bägaren', 'Att göra vågen ren', 'Att väga upp tio gram salt'],
     'De ställer en tom bägare på vågen och tarerar den, alltså ställer vågen på noll.', '「tarera」は、{空|から}のビーカーをのせたままはかりをゼロにすることです。'),
  tf('q3', 'detail', 'Man ska läsa av volymen vid meniskens högsta punkt.', False,
     'Man ska läsa av vid meniskens lägsta punkt och hålla mätcylindern i ögonhöjd.', 'メニスカスのいちばん{低|ひく}いところで{目盛|めも}りを{読|よ}みます。'),
  ch('q4', 'detail', 'Varför stannar sanden kvar i filterpappret?', ['Sandkornen är för stora', 'Sanden har löst sig i vattnet', 'Sanden är för tung', 'Filterpappret är vått'],
     'När de häller blandningen genom tratten, rinner saltlösningen igenom filterpappret, men sandkornen är för stora och stannar kvar.', '{砂|すな}の{粒|つぶ}は{大|おお}きすぎて{濾紙|ろし}を{通|とお}れないので、{紙|かみ}の{上|うえ}に{残|のこ}ります。'),
  tf('q5', 'inference', 'Man kan få bort saltet ur vattnet med ett filterpapper.', False,
     'Saltet kan man däremot inte filtrera bort, eftersom det har löst sig i vattnet.', '{塩|しお}は{水|みず}に{溶|と}けているので、{濾過|ろか}では{取|と}り{除|のぞ}けません。')])
conv = ('Ni pratar om att mäta och väga i laboratoriet och i köket.',
 ['Väger du upp mjöl och socker när du bakar, eller mäter du med deciliter?', 'Hur mäter man mat i japanska recept?',
  'Har du filtrerat något hemma, till exempel kaffe eller buljong?', 'Vad tycker du är svårast när man gör en laboration?'])
fd(340, 'vaga-mata-och-filtrera', 'Väga, mäta och filtrera', '{量|はか}る、{測|はか}る、{濾過|ろか}する',
   'Lär dig beskriva hur man väger, mäter volym och filtrerar i ett laboratorium, och förklara vad man måste tänka på för att få rätt resultat.',
   '{実験室|じっけんしつ}で{重|おも}さや{体積|たいせき}を{量|はか}り、{濾過|ろか}する{方法|ほうほう}を{説明|せつめい}し、{正|ただ}しい{結果|けっか}を{得|え}るために{何|なに}に{気|き}をつけるべきかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'laboratorium'])
