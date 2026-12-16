import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.vigvatten.1', explanation={'sv': 'I katolska kyrkor finns det oftast en skål med vigvatten vid dörren. Katoliker doppar fingrarna i vattnet och gör sedan ett kors med handen. Vigvattnet ska påminna om dopet.',
    'ja': 'カトリックの{教会|きょうかい}では、たいてい{扉|とびら}のそばに{聖水|せいすい}の{入|はい}った{器|うつわ}があります。カトリック{教徒|きょうと}は{指|ゆび}を{水|みず}にひたし、{手|て}で{十字|じゅうじ}を{切|き}ります。{聖水|せいすい}は{洗礼|せんれい}を{思|おも}い{出|だ}させるものです。'})
fix('s.patriark.1', examples=[{'sv': 'Patriarken bar långa svarta kläder.', 'ja': '{総主教|そうしゅきょう}は{長|なが}い{黒|くろ}い{服|ふく}を{着|き}ていました。'},
    {'sv': 'Patriarken är den högsta ledaren i kyrkan.', 'ja': '{総主教|そうしゅきょう}は{教会|きょうかい}の{最高|さいこう}{指導者|しどうしゃ}です。'}])

reading = ('Kyrkan i öst och väst', [
 'Under medeltiden fanns det två stora delar av den kristna kyrkan. Västkyrkan hade påven i Rom som ledare, och där använde man latin. Östkyrkan hade sitt centrum i Konstantinopel, huvudstaden i det bysantinska riket, och där talade man grekiska.',
 'De två delarna var inte överens om påvens makt och om hur man skulle förstå vissa delar av tron. År 1054 kom den stora schismen, och kyrkan delades i en katolsk kyrka i väst och en ortodox kyrka i öst.',
 'De ortodoxa kyrkorna har ingen påve. I stället har flera kyrkor var sin patriark, till exempel i Konstantinopel och i Moskva. Bysantinska kyrkor är kända för sina runda tak och för mycket guld.',
 'Katolska kyrkan har andra traditioner. När katoliker kommer in i en kyrka tar många lite vigvatten med handen och gör ett kors. Många ber med en rosenkrans, ett band med pärlor.',
 'Katolska präster lever i celibat, alltså får de inte gifta sig. Det gäller också munkar och nunnor, som lever i en orden med egna regler. En svensk orden grundades av den heliga Birgitta på 1300-talet. I de ortodoxa kyrkorna får däremot många präster vara gifta.',
 ], [
 ch('q1', 'detail', 'Vilket språk talade man i östkyrkan?', ['Grekiska', 'Latin', 'Svenska', 'Engelska'],
    'Östkyrkan hade sitt centrum i Konstantinopel, huvudstaden i det bysantinska riket, och där talade man grekiska.',
    '{東方教会|とうほうきょうかい}ではギリシャ{語|ご}が{話|はな}されていました。'),
 ch('q2', 'usage', 'Vad betyder schism i texten?', ['Att kyrkan delades i två delar', 'Att kyrkan fick en ny påve', 'Att man byggde nya kyrkor', 'Att man bytte språk'],
    'År 1054 kom den stora schismen, och kyrkan delades i en katolsk kyrka i väst och en ortodox kyrka i öst.',
    '「schism」は、{意見|いけん}が{合|あ}わずに{教会|きょうかい}が{二|ふた}つに{分|わ}かれることです。'),
 tf('q3', 'detail', 'De ortodoxa kyrkorna har en påve.', False,
    'De ortodoxa kyrkorna har ingen påve.',
    '{正教会|せいきょうかい}には{教皇|きょうこう}はいません。{代|か}わりに{総主教|そうしゅきょう}がいます。'),
 ch('q4', 'inference', 'Vad använder många katoliker en rosenkrans till?', ['När de ber', 'Vid dopet', 'När de väljer påve', 'När de lagar mat'],
    'Många ber med en rosenkrans, ett band med pärlor.',
    'ロザリオは{祈|いの}るときに{使|つか}う、{珠|たま}をつないだものです。'),
 tf('q5', 'inference', 'En ortodox präst kan ha en familj.', True,
    'I de ortodoxa kyrkorna får däremot många präster vara gifta.',
    '{正教会|せいきょうかい}では{多|おお}くの{司祭|しさい}が{結婚|けっこん}できるので、{家族|かぞく}を{持|も}つことができます。'),
 ])
conv = ('Ni pratar om kristna kyrkor i öst och väst.',
 ['Har du varit i en ortodox eller katolsk kyrka? Hur såg den ut?', 'Varför tror du att kyrkan delades år 1054?',
  'Vad tycker du om att präster i vissa kyrkor inte får gifta sig?', 'Vilka religiösa traditioner finns i ditt land?'])
fo(152, 'ortodox-kristendom', 'Ortodox kristendom', '{正教会|せいきょうかい}のキリスト{教|きょう}',
   'Lär dig förklara hur kyrkan delades i öst och väst och jämföra traditioner i den ortodoxa och den katolska kyrkan.',
   '{教会|きょうかい}が{東|ひがし}と{西|にし}にどう{分|わ}かれたかを{説明|せつめい}し、{正教会|せいきょうかい}とカトリック{教会|きょうかい}の{伝統|でんとう}を{比|くら}べられるようになります。',
   'C1', reading, conv, tags=['historia', 'religion', 'kristendom'],
   factSources=[('Den stora schismen 1054 delade kyrkan i en västlig (katolsk) och en östlig (ortodox) del. De ortodoxa kyrkorna leds av patriarker, bland annat i Konstantinopel och Moskva.', 'Nationalencyklopedin, artiklarna schism och ortodoxa kyrkor', 'aldrig'),
    ('Birgittinorden grundades av den heliga Birgitta på 1300-talet. Ortodoxa präster får vara gifta om de gifter sig före prästvigningen.', 'Nationalencyklopedin, artiklarna birgittiner och celibat', 'aldrig')])
