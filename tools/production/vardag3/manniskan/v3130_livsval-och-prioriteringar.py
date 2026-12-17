import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.livsval.1', explanation={'sv': 'Ett livsval påverkar livet länge, till exempel att flytta, byta yrke eller få barn. Ofta måste man välja bort något annat.', 'ja': '「livsval」は、{引|ひ}っ{越|こ}し、{転職|てんしょく}、{子|こ}どもを{持|も}つことなど、{長|なが}く{人生|じんせい}に{影響|えいきょう}する{選択|せんたく}です。たいてい、ほかの{何|なに}かをあきらめなければなりません。'})
reading = ('Ett svårt livsval', [
 'Elsa och Anders är fyrtio år och har två barn. Det är svårt att hitta en bra livsbalans: båda jobbar mycket, och yngsta barnet ska hämtas på förskolan varje dag. Deras son Max är tretton och har börjat skjuta i höjden. På nätterna vaknar han ibland av växtvärk i benen. De känner att de lever i ett ekorrhjul.',
 'Nu har Elsa fått ett jobberbjudande. Hon kan göra karriär på ett stort företag i Stockholm och få en hög lön. Men då måste hon offra mycket tid med barnen.',
 'Anders vill hellre jobba på deltid. Han tycker att livskvalitet är viktigare än materiella saker. Hans dröm är att bo på landet och ha en stor trädgård.',
 'De sätter sig ner och pratar om sina prioriteringar. Vad vill de prioritera, och vad kan de välja bort? Barnen kommer i första rummet för dem båda.',
 'Till slut bestämmer sig Elsa för att avstå från jobbet i Stockholm. Det är en uppoffring, men det är ett livsval som hon inte tror att hon kommer att ångra.'],
 [ch('q1', 'detail', 'Var ligger jobbet som Elsa har fått erbjudande om?', ['I Stockholm', 'I Göteborg', 'På landet', 'I Norge'],
     'Hon kan göra karriär på ett stort företag i Stockholm och få en hög lön.', 'ストックホルムの{大|おお}きな{会社|かいしゃ}で、{出世|しゅっせ}して{高|たか}い{給料|きゅうりょう}をもらえます。'),
 ch('q2', 'detail', 'Vad vill Anders göra?', ['Jobba på deltid', 'Göra karriär i Stockholm', 'Jobba mer', 'Köpa en större bil'],
     'Anders vill hellre jobba på deltid.', 'アンデシュはパートタイムで{働|はたら}きたいと{思|おも}っています。'),
 ch('q3', 'usage', 'Vad betyder det att Elsa och Anders lever i ett ekorrhjul?', ['De jobbar och stressar varje dag utan att komma framåt', 'De har ett djur som springer i ett hjul', 'De bor på landet', 'De har mycket fritid'],
     'De känner att de lever i ett ekorrhjul.', 'ここでの「ekorrhjul」は、{仕事|しごと}とストレスで{毎日|まいにち}が{同|おな}じように{過|す}ぎる{生活|せいかつ}のことです。'),
 ch('q4', 'inference', 'Varför avstår Elsa från jobbet i Stockholm?', ['Barnen är viktigast för henne', 'Lönen är för låg', 'Anders vill flytta till Stockholm', 'Hon tycker inte om företaget'],
     'Barnen kommer i första rummet för dem båda.', '{二人|ふたり}にとって{子|こ}どもが{最優先|さいゆうせん}なので、エルサは{仕事|しごと}を{断|ことわ}ります。'),
 tf('q5', 'inference', 'Elsa tror att hon har gjort fel val.', False,
     'Det är en uppoffring, men det är ett livsval som hon inte tror att hon kommer att ångra.', 'エルサは、この{選択|せんたく}を{後悔|こうかい}しないと{思|おも}っています。')])
conv = ('Ni pratar om livsval och prioriteringar.',
 ['Vad kommer i första rummet för dig just nu?', 'Vad har du valt bort för att få tid till det som är viktigt?', 'Skulle du vilja kliva av ekorrhjulet? Hur?', 'Har du gjort ett livsval som du har ångrat?'])
v3(130, 'livsval-och-prioriteringar', 'Livsval och prioriteringar', '{人生|じんせい}の{選択|せんたく}と{優先順位|ゆうせんじゅんい}',
   'Lär dig prata om stora val i livet och om att prioritera: jobb eller familj, pengar eller tid, och vad man är beredd att ge upp.',
   '{人生|じんせい}の{大|おお}きな{選択|せんたく}と{優先|ゆうせん}{順位|じゅんい}について{話|はな}せるようになります：{仕事|しごと}か{家族|かぞく}か、お{金|かね}か{時間|じかん}か、そして{何|なに}をあきらめる{覚悟|かくご}があるかです。',
   'B1', reading, conv, tags=['vuxenliv', 'val', 'livsfaser'])
