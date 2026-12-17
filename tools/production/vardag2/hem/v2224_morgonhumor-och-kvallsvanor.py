import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Morgon och kväll hos familjen', [
 'Aiko är alltid tidigt uppe. Klockan sex dricker hon kaffe i köket medan resten av familjen sover. Hon har gott morgonhumör och sjunger lite för sig själv.',
 'Erik är annorlunda. När klockan ringer brukar han bara vända sig och somna igen. Hans morgonhumör är dåligt, och han vill inte prata förrän han har ätit frukost.',
 'I badrummet blir det kö. Mia duschar, och Leo står på tur. – Är du snart klar? ropar han genom dörren.',
 'På kvällen vill Mia titta på sin nya serie. – Bara ett avsnitt till! säger hon. Men hon har redan haft mycket skärmtid i dag, så Aiko säger nej. – Lägg ifrån dig mobilen nu.',
 'Sedan ska Erik läsa högt för Leo. Det är en spännande bok om en drake, och de tycker båda att det är kvällens bästa stund.',
 'När barnen sover vill Aiko och Erik koppla av. De sätter sig i soffan med varsin kopp te och pratar om dagen.',
 ], [
  ch('q1', 'detail', 'Vem är tidigt uppe på morgonen?', ['Aiko', 'Erik', 'Mia', 'Leo'],
     'Aiko är alltid tidigt uppe.', 'アイコはいつも{早起|はやお}きです。'),
  tf('q2', 'usage', 'Erik har gott morgonhumör.', False,
     'Hans morgonhumör är dåligt, och han vill inte prata förrän han har ätit frukost.', 'エリックは{朝|あさ}の{機嫌|きげん}が{悪|わる}く、{朝|あさ}ごはんを{食|た}べるまで{話|はな}したくありません。'),
  ch('q3', 'detail', 'Vem står på tur till duschen efter Mia?', ['Leo', 'Erik', 'Aiko', 'Ingen'],
     'Mia duschar, och Leo står på tur.', 'ミアのあとにシャワーを{使|つか}うのはレオです。'),
  ch('q4', 'inference', 'Varför får Mia inte se ett avsnitt till?', ['Hon har redan haft mycket skärmtid.', 'Serien är slut.', 'Tv:n är trasig.', 'Hon ska läsa högt.'],
     'Men hon har redan haft mycket skärmtid i dag, så Aiko säger nej.', '{今日|きょう}はもうたくさん{画面|がめん}を{見|み}たので、アイコはだめだと{言|い}います。'),
  tf('q5', 'detail', 'Aiko och Erik dricker te när barnen sover.', True,
     'De sätter sig i soffan med varsin kopp te och pratar om dagen.', '{二人|ふたり}はソファに{座|すわ}って、それぞれお{茶|ちゃ}を{飲|の}みながら{一日|いちにち}のことを{話|はな}します。'),
 ])
conv = ('Ni pratar om morgnar och kvällar hemma.',
 ['Har du gott eller dåligt morgonhumör?', 'Hur mycket skärmtid har du på en vanlig dag?', 'Vilken serie tittar du på just nu?', 'Hur kopplar du av på kvällen?'])
v2(224, 'morgonhumor-och-kvallsvanor', 'Morgonhumör och kvällsvanor', '{朝|あさ}の{機嫌|きげん}と{夜|よる}の{習慣|しゅうかん}',
   'Lär dig berätta hur du är på morgonen, vem som står på tur hemma och hur du kopplar av på kvällen.',
   '{朝|あさ}の{自分|じぶん}の{様子|ようす}や、{家|いえ}で{次|つぎ}は{誰|だれ}の{番|ばん}か、{夜|よる}どうくつろぐかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'morgon', 'kväll'])
