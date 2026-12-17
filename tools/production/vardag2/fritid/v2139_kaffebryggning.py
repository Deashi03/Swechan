import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.mörkrostad.1', explanation={'sv': 'Mörkrostat kaffe har rostats länge. Bönorna blir mycket mörka och kaffet smakar starkt och nästan lite bränt. Motsatsen är ljusrostat kaffe, som smakar mer syrligt.',
    'ja': '{深煎|ふかい}りのコーヒーは{長|なが}く{煎|い}ってあります。{豆|まめ}はとても{黒|くろ}っぽくなり、{味|あじ}は{強|つよ}く、{少|すこ}し{焦|こ}げたような{味|あじ}がします。{反対|はんたい}は{浅煎|あさい}り（ljusrostat）で、{酸味|さんみ}が{強|つよ}めです。'})
fix('s.pressobryggare.1', defSv='En sorts kaffebryggare av glas där kaffe och varmt vatten får stå en stund, innan man trycker ner ett filter av metall.',
    defJa='コーヒーの{粉|こな}とお{湯|ゆ}を{入|い}れてしばらく{置|お}き、{金属|きんぞく}のフィルターを{押|お}し{下|さ}げて{使|つか}う、ガラスのコーヒー{器具|きぐ}。',
    usageNote={'sv': 'Man kan också säga fransk press.', 'ja': '「fransk press（フレンチプレス）」とも{言|い}います。'})
fix('s.malningsgrad.1', explanation={'sv': 'Malningsgraden talar om hur stora bitarna är när kaffet är malet. Till espresso behöver man fint malet kaffe, nästan som mjöl, och till en pressobryggare grovt malet kaffe. Med fel malningsgrad blir kaffet lätt för starkt eller för svagt. På kaffepaket i affären står det ofta bryggmalet eller kokmalet.',
    'ja': '「malningsgrad」は、ひいたコーヒーの{粒|つぶ}の{大|おお}きさのことです。エスプレッソには{小麦粉|こむぎこ}のように{細|こま}かい{粉|こな}、フレンチプレスには{粗|あら}い{粉|こな}が{必要|ひつよう}です。{挽|ひ}き{目|め}が{合|あ}わないと、コーヒーは{濃|こ}すぎたり{薄|うす}すぎたりしやすくなります。お{店|みせ}のコーヒーの{袋|ふくろ}には、よく「bryggmalet（ドリップ{用|よう}）」や「kokmalet（{煮出|にだ}し{用|よう}）」と{書|か}いてあります。'})

reading = ('Kenji brygger för hand', [
 'Det är lördag morgon, och Kenji brygger kaffe för hand. Det är något nytt som han tycker om att göra på fritiden. Förut drack han bara bryggkaffe från kaffebryggaren på jobbet. Nu vill han lära sig hur kaffet blir så gott som möjligt.',
 'Först väger han kaffebönorna. Butiken rostar dem själv varje vecka. De är mörkrostade och luktar starkt. Sedan mal han dem i en liten kaffekvarn. Malningsgraden är viktig: om kaffet är för fint malet smakar det lätt för starkt.',
 'Kenji ställer en hållare med ett kaffefilter över en stor kopp och häller lite varmt vatten över kaffet. Han väntar en halv minut. Sedan häller han resten av vattnet långsamt. Kaffet droppar ner i koppen.',
 'Hans sambo Sara tycker bättre om sin pressobryggare. Där får kaffet och vattnet stå i fyra minuter innan man trycker ner filtret. – Det är enklare, och man behöver inga filter av papper, säger hon.',
 'På eftermiddagen går de till ett kafé. Där får Kenji en espresso, och Sara får en kaffe med mycket mjölkskum. – På mitt favoritkafé i Osaka brygger de också för hand, berättar Kenji.',
 'Hemma igen slänger han det gamla kaffet och diskar koppen. – Vill du ha påtår i kväll? frågar Sara. – Ja tack, men då brygger jag!',
 ], [
  ch('q1', 'detail', 'Vad gör Kenji gärna på fritiden nu?', ['Han brygger kaffe för hand', 'Han bakar bröd', 'Han jobbar på kafé', 'Han samlar kaffekoppar'],
     'Det är lördag morgon, och Kenji brygger kaffe för hand.', 'ケンジは{最近|さいきん}、{自由|じゆう}な{時間|じかん}に{手|て}でコーヒーをいれるのが{好|す}きです。'),
  ch('q2', 'inference', 'Varför är malningsgraden viktig?', ['För fint malet kaffe smakar lätt för starkt', 'Grovt kaffe är dyrare', 'Kvarnen kan gå sönder', 'Bönorna blir mörkare'],
     'Malningsgraden är viktig: om kaffet är för fint malet smakar det lätt för starkt.', '{粉|こな}が{細|こま}かすぎると、コーヒーの{味|あじ}が{強|つよ}くなりすぎやすいからです。'),
  ch('q3', 'detail', 'Hur länge får kaffet stå i Saras pressobryggare?', ['Fyra minuter', 'En halv minut', 'Tio minuter', 'En timme'],
     'Där får kaffet och vattnet stå i fyra minuter innan man trycker ner filtret.', '4{分|ぷん}{置|お}いてから、フィルターを{押|お}し{下|さ}げます。'),
  tf('q4', 'usage', 'Sara behöver filter av papper till sin pressobryggare.', False,
     '– Det är enklare, och man behöver inga filter av papper, säger hon.', 'フレンチプレスには{金属|きんぞく}のフィルターがあるので、{紙|かみ}のフィルターはいりません。'),
  tf('q5', 'inference', 'Kenji tänker brygga kaffe en gång till samma dag.', True,
     '– Ja tack, men då brygger jag!', 'ケンジは{夜|よる}にもう{一度|いちど}{自分|じぶん}でコーヒーをいれるつもりです。'),
 ])
conv = ('Ni pratar om hur ni brygger och dricker kaffe hemma och på kafé.',
 ['Hur brygger du kaffe hemma: med kaffebryggare, pressobryggare eller för hand?', 'Tycker du bäst om mörkrostat eller ljusrostat kaffe? Varför?', 'Vad beställer du helst på ett kafé?', 'Hur dricker man kaffe i Japan jämfört med i Sverige?'])
v2(139, 'kaffebryggning-hemma', 'Kaffebryggning', 'コーヒーのいれ{方|かた}',
   'Lär dig beskriva hur du brygger kaffe hemma, från bönor till färdig kopp, och beställa det du vill ha på ett kafé.',
   '{豆|まめ}からできあがった{一杯|いっぱい}まで、{家|いえ}でのコーヒーのいれ{方|かた}を{説明|せつめい}し、カフェで{好|す}きなものを{注文|ちゅうもん}できるようになります。',
   'B1', reading, conv, tags=['mat', 'hobby', 'kaffe'])
