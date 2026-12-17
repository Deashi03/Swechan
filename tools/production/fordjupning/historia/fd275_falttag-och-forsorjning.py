import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.packdjur.1', explanation={'sv': 'Ett packdjur är ett djur som man använder för att bära eller dra saker, inte för att rida på i strid. Vanliga packdjur var hästar och mulor. En armé behövde många packdjur för att bära mat, tält och tunga vapen, och djuren behövde i sin tur själva mycket mat.',
    'ja': '「packdjur」は、{戦|たたか}いで{乗|の}るためではなく、ものを{運|はこ}んだり{引|ひ}いたりするために{使|つか}う{動物|どうぶつ}です。よく{使|つか}われた{駄獣|だじゅう}は{馬|うま}やラバでした。{軍隊|ぐんたい}は{食料|しょくりょう}、テント、{重|おも}い{武器|ぶき}を{運|はこ}ぶために{多|おお}くの{駄獣|だじゅう}を{必要|ひつよう}とし、その{動物|どうぶつ}たちもまた{自分|じぶん}たちのためにたくさんの{食|た}べ{物|もの}を{必要|ひつよう}としました。'})
reading = ('En armé marscherar på magen', [
 'Det sägs att Napoleon menade att en armé marscherar på magen. Han ville säga att soldater som inte får mat inte kan kämpa. Under ett fälttåg var försörjningen därför lika viktig som själva slagen, och den var ofta det största problemet för den som hade befälet.',
 'Varje soldat bar lite proviant själv, till exempel bröd och torkat kött för några dagar. Men det räckte inte långt. Bakom armén kom därför trossen: vagnar med mat, tält, verktyg och extra vapen. Trossen var tung och långsam, och den gjorde att hela armén rörde sig långsammare. En fiende som tog trossen kunde göra en armé mycket svag.',
 'Vagnarna drogs av hästar, och i bergen använde man mulor som packdjur, eftersom de klarar svår mark bättre än hästar. Men djuren måste också äta. En armé med tusentals hästar behövde enorma mängder foder varje dag, och det var ofta svårare att hitta foder till djuren än mat till soldaterna.',
 'När förnödenheterna tog slut tog arméerna det de behövde från bönderna längs vägen. Det kunde leda till svält i hela områden. Därför var krig förr oftast något man förde under sommaren. På hösten gick armén i vinterkvarter, i en stad eller i byar, och väntade på våren.',
 'Ansvaret för allt detta låg hos officerarna. En general måste inte bara kunna leda ett slag. Han måste också veta var maten skulle komma ifrån, hur långt armén kunde gå på en dag och när det var dags att stanna.',
 ], [
  ch('q1', 'detail', 'Vad menade Napoleon med att en armé marscherar på magen?', ['Soldater som inte får mat kan inte kämpa', 'Soldater ska gå långsamt', 'Soldater äter för mycket', 'Soldater måste bära mycket proviant'],
     'Han ville säga att soldater som inte får mat inte kan kämpa.', '{食|た}べ{物|もの}がない{兵士|へいし}は{戦|たたか}えない、という{意味|いみ}です。'),
  ch('q2', 'usage', 'Vad var trossen?', ['Vagnar med mat, tält, verktyg och extra vapen', 'Soldaternas egen proviant', 'Platsen där armén bodde på vintern', 'En grupp officerare'],
     'Bakom armén kom därför trossen: vagnar med mat, tält, verktyg och extra vapen.', '{軍|ぐん}の{後|うし}ろには、{食料|しょくりょう}、テント、{道具|どうぐ}、{予備|よび}の{武器|ぶき}を{積|つ}んだ{荷車|にぐるま}、つまり{輜重|しちょう}が{続|つづ}きました。'),
  tf('q3', 'detail', 'I bergen använde man hellre mulor än hästar som packdjur.', True,
     'Vagnarna drogs av hästar, och i bergen använde man mulor som packdjur, eftersom de klarar svår mark bättre än hästar.', 'ラバは{馬|うま}より{険|けわ}しい{地面|じめん}に{強|つよ}いので、{山|やま}では{駄獣|だじゅう}として{使|つか}われました。'),
  tf('q4', 'inference', 'Det var oftast lättare att hitta foder till djuren än mat till soldaterna.', False,
     'En armé med tusentals hästar behövde enorma mängder foder varje dag, och det var ofta svårare att hitta foder till djuren än mat till soldaterna.', '{兵士|へいし}の{食料|しょくりょう}より、{動物|どうぶつ}のえさを{見|み}つけるほうが{難|むずか}しいことがよくありました。'),
  ch('q5', 'inference', 'Varför förde man oftast krig på sommaren?', ['Det var svårt att få mat och foder på vintern', 'Generalerna ville vila på vintern', 'Det var förbjudet att kämpa på vintern', 'Bönderna behövde soldaterna på vintern'],
     'Därför var krig förr oftast något man förde under sommaren.', '{冬|ふゆ}には{食料|しょくりょう}やえさを{手|て}に{入|い}れるのが{難|むずか}しかったので、{戦争|せんそう}はたいてい{夏|なつ}に{行|おこな}われました。'),
 ])
conv = ('Ni pratar om hur arméer fick mat och förnödenheter förr.',
 ['Vad tror du var svårast för en soldat under ett långt fälttåg?', 'Hur tror du att det var för bönderna när en armé kom till deras by?', 'Vad vet du om hur samurajarméer fick mat i Japan?', 'Vilken proviant skulle du ta med dig på en lång vandring i dag?'])
fd(275, 'falttag-och-forsorjning', 'Fälttåg och försörjning', '{遠征|えんせい}と{補給|ほきゅう}',
   'Lär dig berätta hur arméer förr fick mat och förnödenheter under ett fälttåg och varför det var så svårt. Du kan också förklara på svenska varför man oftast förde krig på sommaren.',
   '{昔|むかし}の{軍隊|ぐんたい}が{遠征|えんせい}{中|ちゅう}にどのように{食料|しょくりょう}や{物資|ぶっし}を{手|て}に{入|い}れたか、そしてそれがなぜ{難|むずか}しかったかを{説明|せつめい}できるようになります。また、{戦争|せんそう}がたいてい{夏|なつ}に{行|おこな}われた{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'krig', 'försörjning'])
