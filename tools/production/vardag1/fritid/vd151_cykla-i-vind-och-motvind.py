import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.vindby.1', examples=[{'sv': 'En vindby tog hans mössa.', 'ja': '{突風|とっぷう}で{彼|かれ}の{帽子|ぼうし}が{飛|と}ばされました。'}])
fix('s.isig.1', examples=[{'sv': 'Gatan är isig i dag.', 'ja': '{今日|きょう}は{道|みち}が{凍|こお}っています。'}])
reading = ('En blåsig dag i mars', [
 'Lars cyklar varje dag till jobbet i Malmö. Det är mars, och vädret ändrar sig snabbt. På morgonen är det blåsigt och kallt, och vägen är isig på några ställen, så han måste vara försiktig.',
 'Lars har motvind hela vägen. Han får cykla långsamt, och han är trött när han kommer fram. Vid en bro kommer en vindby, och Lars håller nästan på att ramla.',
 'På lunchen läser hans kollega Elin om vädret i mobilen. – Vinden friskar i ännu mer i eftermiddag, säger hon. Ta bussen hem i stället! Men Lars vill inte lämna cykeln på jobbet.',
 'När han cyklar hem har vinden vänt. Nu har han vinden i ryggen, och det går fort. Det är fortfarande blåst, men nu hjälper den honom.',
 'På kvällen mojnar vinden. Lars sitter på balkongen och känner bara en lätt bris. Vid tio är det helt vindstilla. – Så här skulle det vara varje dag, tänker han.'],
 [ch('q1', 'detail', 'Hur var vägen på några ställen på morgonen?', ['Isig', 'Blöt', 'Varm', 'Full av löv'],
     'På morgonen är det blåsigt och kallt, och vägen är isig på några ställen, så han måste vara försiktig.', '{朝|あさ}は、{道|みち}が{何|なん}か{所|しょ}か{凍|こお}っていました。'),
  ch('q2', 'usage', 'Vad betyder det att vinden friskar i?', ['Det börjar blåsa hårdare', 'Vinden blir svagare', 'Vinden blir varmare', 'Det slutar blåsa'],
     '– Vinden friskar i ännu mer i eftermiddag, säger hon.', '「friska i」は、{風|かぜ}がもっと{強|つよ}くなることです。'),
  tf('q3', 'inference', 'Lars var trött när han kom till jobbet eftersom vinden blåste mot honom.', True,
     'Han får cykla långsamt, och han är trött när han kommer fram.', '{向|む}かい{風|かぜ}の{中|なか}をゆっくりこいだので、{着|つ}いたときには{疲|つか}れていました。'),
  ch('q4', 'inference', 'Varför gick det fort när Lars cyklade hem?', ['Han hade vinden i ryggen', 'Det var vindstilla', 'Han tog bussen', 'Han hade motvind'],
     'Nu har han vinden i ryggen, och det går fort.', '{帰|かえ}りは{追|お}い{風|かぜ}だったので、{速|はや}く{走|はし}れました。'),
  tf('q5', 'detail', 'På kvällen blåste det mer än på morgonen.', False,
     'På kvällen mojnar vinden.', '{夜|よる}には{風|かぜ}が{弱|よわ}まりました。')])
conv = ('Ni pratar om vind och om hur vädret påverkar hur man tar sig fram.',
 ['Cyklar eller går du hellre när det är blåsigt?', 'Har du varit med om en vindby som tog något från dig?',
  'Var i Japan eller Sverige blåser det mycket?', 'Vad gör du helst en vindstilla sommarkväll?'])
vd(151, 'cykla-i-vind-och-motvind', 'Cykla i vind och motvind', '{風|かぜ}と{向|む}かい{風|かぜ}の{中|なか}を{自転車|じてんしゃ}で',
   'Lär dig att beskriva vinden, från en lätt bris till hård blåst, och säga om vinden blir starkare eller svagare.',
   'そよ{風|かぜ}から{強|つよ}い{風|かぜ}まで{風|かぜ}の{様子|ようす}を{説明|せつめい}し、{風|かぜ}が{強|つよ}まるのか{弱|よわ}まるのかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['natur', 'väder'])
