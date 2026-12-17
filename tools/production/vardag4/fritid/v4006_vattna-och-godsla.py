import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.vattenkanna.1',
    defSv='Något med en lång pip som man fyller med vatten och vattnar blommor och växter med.',
    defJa='{水|みず}を{入|い}れて{花|はな}や{植物|しょくぶつ}に{水|みず}をやるための、{長|なが}い{注|そそ}ぎ{口|ぐち}がついた{道具|どうぐ}。')
fix('s.jordförbättring.1', explanation={
    'sv': 'Jordförbättring kan vara kompost eller något annat som man blandar ner i jorden. Det gör jorden mer luftig, och den håller bättre kvar vatten och näring. Ordet används både om själva arbetet och om det man köper i säck.',
    'ja': '「jordförbättring」は、{土|つち}に{混|ま}ぜ{込|こ}む{堆肥|たいひ}などのことです。{土|つち}がふかふかになり、{水|みず}や{栄養|えいよう}をよく{保|たも}てるようになります。この{作業|さぎょう}そのものにも、{袋|ふくろ}で{買|か}う{資材|しざい}にも{使|つか}う{言葉|ことば}です。'})
reading = ('Karins trädgård i maj', [
 'I maj åker Karin till plantskolan utanför stan. Hon köper tomatplantor, några rosor och en påse jordförbättring. I höstas satte hon blomlökar i trädgården, och nu kommer de första blommorna upp.',
 'Karins trädgård ligger nära havet, och där är det mest sandjord. Den blir varm tidigt på våren, men den blir också snabbt torr. Därför måste Karin vattna ofta. Hon blandar jordförbättring i jorden innan hon planterar tomaterna.',
 'Inne i huset har hon många krukväxter. Dem vattnar hon med en vattenkanna. Hennes son Oskar vill hjälpa till, men han ger dem vatten varje dag. – Du får inte övervattna dem, säger Karin. Känn på jorden först.',
 'En kruka har inget dräneringshål, och där står vattnet kvar i botten. Karin flyttar växten till en annan kruka med hål och ställer ett fat under.',
 'På kvällen tar hon fram vattenslangen och vattnar rosorna och tomaterna. Sedan ska hon gödsla potatisen. Hon har köpt gödsel i säck. – Med lite näring blir det mer potatis i sommar, säger hon till Oskar.'],
 [ch('q1', 'detail', 'Vad köper Karin på plantskolan?', ['Tomatplantor, rosor och jordförbättring', 'Blomlökar och en vattenkanna', 'Potatis och gödsel', 'En vattenslang och krukor'],
     'Hon köper tomatplantor, några rosor och en påse jordförbättring.', 'トマトの{苗|なえ}、バラ、{土壌改良材|どじょうかいりょうざい}を{一袋|ひとふくろ}{買|か}います。'),
  tf('q2', 'detail', 'Sandjorden i Karins trädgård håller kvar vattnet länge.', False,
     'Den blir varm tidigt på våren, men den blir också snabbt torr.', '{砂質|さしつ}の{土|つち}はすぐに{乾|かわ}くので、カリンはよく{水|みず}をやらなければなりません。'),
  ch('q3', 'usage', 'Vad menar Karin med ”Du får inte övervattna dem”?', ['Ge dem inte för mycket vatten.', 'Ge dem vatten varje dag.', 'Flytta dem till en annan kruka.', 'Ge dem mer näring.'],
     '– Du får inte övervattna dem, säger Karin.', '「övervattna」は{水|みず}をやりすぎることです。オスカルは{毎日|まいにち}{水|みず}をやっているので、カリンは「やりすぎないで」と{言|い}っています。'),
  tf('q4', 'inference', 'Krukan utan dräneringshål är inte bra för växten.', True,
     'En kruka har inget dräneringshål, och där står vattnet kvar i botten.', '{水抜|みずぬ}き{穴|あな}がないと{水|みず}が{底|そこ}にたまるので、カリンは{穴|あな}のある{鉢|はち}に{植|う}え{替|か}えます。'),
  ch('q5', 'inference', 'Varför vill Karin gödsla potatisen?', ['Hon vill att det ska bli mer potatis.', 'Jorden är för blöt.', 'Potatisen har blivit gul.', 'Oskar har bett henne om det.'],
     '– Med lite näring blir det mer potatis i sommar, säger hon till Oskar.', '{肥料|ひりょう}をやると、{夏|なつ}にじゃがいもがたくさんとれると{考|かんが}えているからです。')])
conv = ('Ni pratar om växter, trädgårdar och krukväxter hemma.',
 ['Har du krukväxter hemma? Hur ofta vattnar du dem?', 'Har du odlat något själv? Hur gick det?',
  'Vad tror du är svårast med en trädgård?', 'Vilka blommor och växter är vanliga i Japan och i Sverige?'])
v4(6, 'vattna-och-godsla', 'Vattna och gödsla', '{水|みず}やりと{肥料|ひりょう}',
   'Lär dig prata om att ta hand om växter i trädgården och hemma: vatten, jord och näring.',
   '{庭|にわ}や{家|いえ}の{植物|しょくぶつ}の{世話|せわ}について、{水|みず}、{土|つち}、{肥料|ひりょう}の{話|はなし}ができるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'trädgård'])
