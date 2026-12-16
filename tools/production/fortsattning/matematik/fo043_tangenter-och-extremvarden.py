import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kvotregel.1', explanation={
 'sv': 'Kvotregeln används när en funktion är en kvot, f / g. Derivatan är (f′ · g − f · g′) / g². Regeln liknar produktregeln, men här finns ett minustecken, och man delar med nämnaren i kvadrat. Många slår upp regeln för att komma ihåg i vilken ordning termerna står.',
 'ja': '「kvotregel（{商|しょう}の{微分法|びぶんほう}）」は、{関数|かんすう}が f / g という{商|しょう}のときに{使|つか}います。{導関数|どうかんすう}は (f′ · g − f · g′) / g² です。{積|せき}の{微分法|びぶんほう}に{似|に}ていますが、マイナスの{記号|きごう}があり、{分母|ぶんぼ}の2{乗|じょう}で{割|わ}ります。{項|こう}の{順番|じゅんばん}を{覚|おぼ}えるために、{規則|きそく}を{調|しら}べる{人|ひと}も{多|おお}いです。'})
fix('s.formelsamling.1', defSv='En liten bok där man kan slå upp de viktigaste reglerna i ett ämne, till exempel i matematik eller fysik.',
 defJa='{数学|すうがく}や{物理|ぶつり}などの{科目|かもく}で、{大切|たいせつ}な{公式|こうしき}や{規則|きそく}を{調|しら}べられる{小|ちい}さな{本|ほん}。')
reading = ('Tangenter, toppar och dalar', [
 'När man ska derivera svårare funktioner behöver man fler regler. Kvotregeln används när funktionen är ett bråk med en funktion i täljaren och en annan i nämnaren. Kedjeregeln används när en funktion står inuti en annan, till exempel (3x + 1)⁵. Reglerna står i formelsamlingen, men man måste själv veta när man ska använda vilken.',
 'Derivatan kan användas för att hitta tangenten till en kurva. En tangent är en rät linje som nuddar kurvan i en punkt, tangeringspunkten. Där har linjen och kurvan samma lutning. Normalen är en linje genom samma punkt som är vinkelrät mot tangenten.',
 'Derivatan hjälper också till att hitta en funktions extremvärden. I en maximipunkt ser grafen ut som en topp: den går uppåt före punkten och nedåt efter den. I en minimipunkt är det tvärtom, och grafen ser ut som botten av en dal. I båda punkterna är tangenten vågrät, och derivatan är noll.',
 'Därför letar man efter derivatans nollställen, alltså de x där f′(x) = 0. Ta funktionen f(x) = x² − 4x. Derivatan är 2x − 4, som har nollstället x = 2. Före x = 2 är derivatan negativ och efter är den positiv, så punkten (2, −4) är en minimipunkt.',
 'Om man bara tittar på ett intervall kan ett extremvärde också finnas i en ändpunkt, fast derivatan inte är noll där. Man måste alltså alltid titta på ändpunkterna också.'],
 [ch('q1', 'usage', 'Vilken regel använder man för att derivera (3x + 1)⁵?', ['Kedjeregeln', 'Kvotregeln', 'Produktregeln', 'Ingen regel'],
     'Kedjeregeln används när en funktion står inuti en annan, till exempel (3x + 1)⁵.', '(3x + 1)⁵ は{関数|かんすう}の{中|なか}に{別|べつ}の{関数|かんすう}が{入|はい}っているので、{合成関数|ごうせいかんすう}の{微分法|びぶんほう}を{使|つか}います。'),
  tf('q2', 'detail', 'I tangeringspunkten har tangenten och kurvan samma lutning.', True,
     'Där har linjen och kurvan samma lutning.', '{接点|せってん}では、{接線|せっせん}と{曲線|きょくせん}の{傾|かたむ}きが{同|おな}じです。'),
  ch('q3', 'detail', 'Hur ser grafen ut i en maximipunkt?', ['Som en topp', 'Som botten av en dal', 'Som en rak linje uppåt', 'Som ett hopp'],
     'I en maximipunkt ser grafen ut som en topp: den går uppåt före punkten och nedåt efter den.', '{極大点|きょくだいてん}では、グラフは{山|やま}の{頂上|ちょうじょう}のような{形|かたち}になります。'),
  ch('q4', 'detail', 'Vilket nollställe har derivatan 2x − 4?', ['x = 2', 'x = −4', 'x = 4', 'x = 0'],
     'Derivatan är 2x − 4, som har nollstället x = 2.', '2x − 4 = 0 を{解|と}くと x = 2 です。'),
  tf('q5', 'inference', 'Ett extremvärde finns bara där derivatan är noll.', False,
     'Om man bara tittar på ett intervall kan ett extremvärde också finnas i en ändpunkt, fast derivatan inte är noll där.', '{区間|くかん}の{端|はし}では、{微分係数|びぶんけいすう}が 0 でなくても{極値|きょくち}になることがあります。')])
conv = ('Ni pratar om toppar och dalar i grafer och i verkligheten.',
 ['Vilka saker i vardagen har ett högsta eller lägsta värde under en dag?', 'Hur skulle du förklara skillnaden mellan en tangent och en normal?',
  'Använder du en formelsamling, eller vill du hellre kunna reglerna utantill?', 'Vilken deriveringsregel tycker du är svårast? Varför?'])
fo(43, 'tangenter-och-extremvarden', 'Tangenter och extremvärden', '{接線|せっせん}と{極値|きょくち}',
   'Lär dig använda derivatan för att hitta tangenter och normaler och för att bestämma var en funktion har sitt högsta eller lägsta värde.',
   '{導関数|どうかんすう}を{使|つか}って{接線|せっせん}や{法線|ほうせん}を{求|もと}め、{関数|かんすう}がどこで{最大|さいだい}・{最小|さいしょう}になるかを{調|しら}べられるようになります。',
   'C1', reading, conv, tags=['matematik', 'analys'])
