import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kabinpersonal.1', defSv='De som arbetar inne i flygplanet och tar hand om dem som reser.',
    defJa='{飛行機|ひこうき}の{中|なか}で{働|はたら}き、{乗客|じょうきゃく}の{世話|せわ}をする{人|ひと}たち。')
fix('s.syrgasmask.1', usageNote={'sv': 'Syrgasmasken använder man om det blir för lite luft i planet. Flytvästen ligger under stolen och används bara om planet måste landa på vatten.',
    'ja': '「syrgasmask」は、{機内|きない}の{空気|くうき}が{足|た}りなくなったときに{使|つか}います。「flytväst（{救命胴衣|きゅうめいどうい}）」は{座席|ざせき}の{下|した}にあり、{飛行機|ひこうき}が{水|みず}の{上|うえ}に{降|お}りなければならないときだけ{使|つか}います。'})
reading = ('Tretton timmar i luften', [
 'Yuki sitter vid fönstret på flyget till Tokyo. Bredvid henne, vid mittgången, sitter en äldre man.',
 'Före start visar kabinpersonalen hur flytvästen fungerar och vad man gör med syrgasmasken. Alla ska sätta mobilen i flygläge.',
 'Kaptenen säger hej i högtalaren. Han och den andra piloten ska flyga i tretton timmar.',
 'Efter en timme blir det turbulens, och planet skakar. Yuki håller hårt i stolen. Sedan blir det lugnt. Hon tar ner fällbordet och äter middag. Efter maten tar hon fram sin nackkudde och sover en stund.',
 'Mannen frågar om han får fälla tillbaka stolen. – Visst, säger Yuki. Själv låter hon stolen stå rakt, för hon vill läsa.',
 'Före landningen räknar Yuki på tidsskillnaden. Det är sommar, så klockan är sju timmar mer i Japan. – I morgon kommer jag att vara trött mitt på dagen, tänker hon.'],
 [ch('q1', 'detail', 'Var sitter Yuki?', ['Vid fönstret', 'Vid mittgången', 'Längst bak', 'Bredvid piloten'],
     'Yuki sitter vid fönstret på flyget till Tokyo.', 'ユキは{窓側|まどがわ}の{席|せき}に{座|すわ}っています。'),
  ch('q2', 'detail', 'Vad visar kabinpersonalen före start?', ['Hur flytvästen och syrgasmasken fungerar', 'En film', 'Maten', 'Tidsskillnaden'],
     'Före start visar kabinpersonalen hur flytvästen fungerar och vad man gör med syrgasmasken.', '{離陸前|りりくまえ}に、{客室乗務員|きゃくしつじょうむいん}が{救命胴衣|きゅうめいどうい}と{酸素|さんそ}マスクの{使|つか}い{方|かた}を{見|み}せます。'),
  ch('q3', 'usage', 'Varför skakar planet efter en timme?', ['Det är turbulens.', 'Det är landning.', 'Mannen fäller tillbaka stolen.', 'Piloten säger hej.'],
     'Efter en timme blir det turbulens, och planet skakar.', '「turbulens」は{空気|くうき}が{乱|みだ}れて{動|うご}くことで、そのとき{飛行機|ひこうき}が{揺|ゆ}れます。'),
  ch('q4', 'detail', 'Vad gör Yuki efter middagen?', ['Sover med nackkudden', 'Ser en film', 'Pratar med piloten', 'Fäller tillbaka stolen'],
     'Efter maten tar hon fram sin nackkudde och sover en stund.', '{食事|しょくじ}のあと、ユキはネックピローを{出|だ}して{少|すこ}し{眠|ねむ}ります。'),
  tf('q5', 'inference', 'Yuki tror att hon kommer att må som vanligt dagen efter.', False,
     '– I morgon kommer jag att vara trött mitt på dagen, tänker hon.', '{時差|じさ}が7{時間|じかん}あるので、ユキは{明日|あした}、{昼間|ひるま}に{眠|ねむ}くなるだろうと{思|おも}っています。')])
conv = ('Ni pratar om att flyga: vad man gör på planet och hur man mår efteråt.',
 ['Vad gör du på en lång flygresa?', 'Är du rädd för turbulens?', 'Fäller du tillbaka stolen?', 'Hur gör du när du är trött efter en lång resa till ett annat land?'])
v3(47, 'ombord-pa-flyget', 'Ombord på flyget', '{機内|きない}で',
   'Lär dig förstå personalen och säkerhetsinformationen ombord, göra det bekvämt på din plats och prata om tidsskillnaden efter resan.',
   '{機内|きない}で{乗務員|じょうむいん}の{言|い}うことや{安全|あんぜん}の{案内|あんない}が{分|わ}かり、{自分|じぶん}の{席|せき}で{快適|かいてき}に{過|す}ごせるようになります。{旅行後|りょこうご}の{時差|じさ}についても{話|はな}せるようになります。',
   'B1', reading, conv, tags=['resor', 'flyg'],
   factSources=[{'text': 'Tidsskillnaden mellan Sverige och Japan är sju timmar på sommaren och åtta på vintern (Japan har ingen sommartid).', 'source': 'Förordning (2001:127) om sommartid; NICT, japansk normaltid (JST, UTC+9)', 'checked': '2026-12-02', 'recheck': 'årligen'}])
