import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.skattesats.1 (från m.skattefinansierad-service): utan kommunfullmäktige och regionfullmäktige
fix('s.skattesats.1',
    examples=[{'sv': 'Kommunen beslutade att höja skattesatsen.', 'ja': '{市|し}は{税率|ぜいりつ}を{上|あ}げることを{決|き}めました。'},
              {'sv': 'Skattesatsen är olika i olika kommuner.', 'ja': '{税率|ぜいりつ}は{市町村|しちょうそん}によって{違|ちが}います。'}],
    explanation={'sv': 'Skattesatsen räknas i procent. Varje år bestämmer politikerna i kommunen och regionen vilken skattesats som ska gälla. Om skattesatsen höjs får kommunen mer pengar, men invånarna får mindre kvar av lönen.',
                 'ja': '「skattesats」はパーセントで{示|しめ}されます。{毎年|まいとし}、{市町村|しちょうそん}と{県|けん}の{政治家|せいじか}がどの{税率|ぜいりつ}にするかを{決|き}めます。{税率|ぜいりつ}が{上|あ}がると{自治体|じちたい}のお{金|かね}は{増|ふ}えますが、{住民|じゅうみん}の{手元|てもと}に{残|のこ}る{給料|きゅうりょう}は{減|へ}ります。'})
# s.relativ.1 (från m.sanning-och-kunskap): förklaringen utan filosofin, sanning, moral
fix('s.relativ.1', explanation={
    'sv': 'Något som är relativt gäller inte på samma sätt överallt. Om man säger att det är varmt, beror det på vad man jämför med: tio grader är varmt i januari men kallt i juli. Motsatsen är absolut.',
    'ja': '「relativ」なものは、どこでも{同|おな}じように{成|な}り{立|た}つわけではありません。「{暖|あたた}かい」と{言|い}うとき、それは{何|なに}と{比|くら}べるかによります。10{度|ど}は1{月|がつ}なら{暖|あたた}かいですが、7{月|がつ}なら{寒|さむ}いです。{反対|はんたい}は「absolut（{絶対的|ぜったいてき}な）」です。'})
reading = ('Procentuell förändring', [
 'Om ett pris går upp från 100 till 120 kronor, är ökningen 20 kronor. Den procentuella förändringen är 20 procent, eftersom 20 är 20 procent av 100. Om priset sedan går ner från 120 till 90 kronor, är minskningen 30 kronor. Men minskningen i procent är 25 procent, eftersom 30 är en fjärdedel av 120.',
 'En förändring i procent är relativ: den beror på vad man jämför med. En ökning med 20 kronor är 20 procent av 100 kronor, men bara 2 procent av 1 000 kronor.',
 'Man kan också räkna med en förändringsfaktor. Det är det tal som man tar det gamla värdet gånger för att få det nya. En ökning med 5 procent ger förändringsfaktorn 1,05, och en minskning med 20 procent ger 0,8. Om ett pris på 800 kronor sjunker med 25 procent, blir det 800 × 0,75 = 600 kronor.',
 'Räntor och skatter räknas också i procent. Om räntan på ett lån går upp från 4 till 6 procent, har den ökat med två procentenheter. Men procentuellt har den ökat med 50 procent, eftersom 2 är hälften av 4. Samma sak gäller när en kommun ändrar skattesatsen.',
 'Procent används också för sannolikhet. Om sannolikheten för regn är 10 procent, regnar det sällan när vädret ser ut så. Om den är 90 procent, regnar det nästan alltid.'],
 [ch('q1', 'detail', 'Hur stor är minskningen i procent när priset går från 120 till 90 kronor?', ['25 procent', '30 procent', '20 procent', '75 procent'],
     'Men minskningen i procent är 25 procent, eftersom 30 är en fjärdedel av 120.', '30は120の4{分|ぶん}の1なので、{減少率|げんしょうりつ}は25パーセントです。'),
  ch('q2', 'inference', 'Vilken förändringsfaktor ger en ökning med 10 procent?', ['1,1', '0,9', '1,01', '10'],
     'En ökning med 5 procent ger förändringsfaktorn 1,05, och en minskning med 20 procent ger 0,8.', '10パーセント{増|ふ}えると、{元|もと}の{値|あたい}の1 + 0,1 = 1,1{倍|ばい}になります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Räntan gick från 3 till 4 procent. Den ökade med en …”', ['procentenhet', 'förändringsfaktor', 'sannolikhet', 'skattesats'],
     'Om räntan på ett lån går upp från 4 till 6 procent, har den ökat med två procentenheter.', '{二|ふた}つのパーセントの{差|さ}は「procentenhet（ポイント）」で{表|あらわ}します。3から4なら1ポイントです。'),
  tf('q4', 'inference', 'En ökning med 20 kronor är alltid 20 procent.', False,
     'En ökning med 20 kronor är 20 procent av 100 kronor, men bara 2 procent av 1 000 kronor.', '{何|なに}と{比|くら}べるかによって、{同|おな}じ20クローナでもパーセントは{変|か}わります。'),
  tf('q5', 'detail', 'Om sannolikheten för regn är 10 procent, regnar det ofta.', False,
     'Om sannolikheten för regn är 10 procent, regnar det sällan när vädret ser ut så.', '{降水確率|こうすいかくりつ}が10パーセントなら、{雨|あめ}はめったに{降|ふ}りません。')])
conv = ('Ni pratar om förändringar i procent, till exempel i priser, räntor och väder.',
 ['Vilka priser har ökat mest under de senaste åren, tycker du?', 'Varför kan det vara bättre att tala om en ökning i procent än i kronor?',
  'Hur många procents sannolikhet för regn behövs för att du tar med dig något mot regnet?', 'Hur ser räntan ut i Japan jämfört med i Sverige?'])
gk(109, 'procentuell-forandring', 'Procentuell förändring', '{変化率|へんかりつ}',
   'Lär dig räkna ut och förklara hur mycket något ökar eller minskar i procent, skilja på procent och procentenheter och använda procent för sannolikhet.',
   '{何|なに}かがパーセントでどれだけ{増|ふ}えたか{減|へ}ったかを{計算|けいさん}して{説明|せつめい}し、パーセントとポイントを{区別|くべつ}して、{確率|かくりつ}にパーセントを{使|つか}えるようになります。',
   'B2', reading, conv, tags=['matematik', 'procent'])
