import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.standardsvenska.1', defSv='Den svenska som räknas som normal och korrekt i hela landet, till exempel i skolan, i nyheterna och i texter.')
fix('s.ljudenlig.1', examples=[
    {'sv': 'I finska stavas nästan alla ord ljudenligt.', 'ja': 'フィンランド{語|ご}では、ほとんどすべての{言葉|ことば}が{発音|はつおん}どおりにつづられます。'},
    {'sv': 'Reformen gjorde stavningen mer ljudenlig.', 'ja': 'その{改革|かいかく}で、つづりがより{発音|はつおん}どおりになりました。'}],
    explanation={'sv': 'En ljudenlig stavning har en bokstav för varje ljud och ett ljud för varje bokstav. Svenskans stavning är bara delvis ljudenlig: samma ljud stavas på olika sätt i orden sju och stjärna. Japanska tecken som あ och か är nästan helt ljudenliga, men några partiklar uttalas inte som de skrivs.',
                 'ja': '{発音|はつおん}どおりのつづりでは、{一|ひと}つの{音|おと}に{一|ひと}つの{文字|もじ}、{一|ひと}つの{文字|もじ}に{一|ひと}つの{音|おと}が{対応|たいおう}します。スウェーデン{語|ご}のつづりは{部分的|ぶぶんてき}にしか{発音|はつおん}どおりではなく、sju（7）と stjärna（{星|ほし}）では{同|おな}じ{音|おと}が{違|ちが}うつづりで{書|か}かれます。{日本語|にほんご}の「あ」や「か」はほぼ{完全|かんぜん}に{発音|はつおん}どおりですが、{助詞|じょし}の{中|なか}には{書|か}いたとおりに{発音|はつおん}しないものもあります。'})

reading = ('En bibel, en tryckpress och en akademi', [
 'Hiroshi läser till lärare i Uppsala. Inför ett seminarium läser han om standardsvenskans historia. Han undrar hur alla svenskar till slut fick ett gemensamt skriftspråk.',
 'Under medeltiden skrev man på olika sätt i olika delar av landet, och det fanns ingen enhetlig stavning. När Gustav Vasa blev kung ville han ha en bibel på svenska. Hela bibelöversättningen kom 1541, och den blev en förebild för hur man skulle skriva i flera hundra år.',
 'Tryckpressen var också viktig. Den första boken i Sverige trycktes 1483. Boktryckarna använde samma stavning i alla böcker, så att samma former spreds över hela landet.',
 'År 1786 grundade Gustav III Svenska Akademien. Akademien skulle arbeta för det svenska språket, och sedan 1874 ger den ut Svenska Akademiens ordlista. Ordlistor och en stor ordbok gav en tydligare språknorm. Att tala och skriva som de bildade i städerna gav hög prestige.',
 'År 1842 beslutade riksdagen att det skulle finnas en folkskola i varje socken, och med tiden fick alla barn skolplikt. Allt fler blev läskunniga, och standardsvenskan växte fram.',
 'Stavningen ändrades också. Vid stavningsreformen 1906 slutade man till exempel att skriva h före v i ord som vad, och stavningen blev mer ljudenlig. I dag arbetar Språkrådet med språkvård. – I Japan fick vi vårt gemensamma språk på ett liknande sätt, tänker Hiroshi, genom skolan, tidningarna och radion.',
 ], [
  ch('q1', 'detail', 'Vad var problemet med stavningen under medeltiden?', ['Det fanns ingen enhetlig stavning', 'Ingen kunde skriva', 'Man skrev bara på latin', 'Stavningen var för enkel'],
     'Under medeltiden skrev man på olika sätt i olika delar av landet, och det fanns ingen enhetlig stavning.', '{地域|ちいき}によって{書|か}き{方|かた}が{違|ちが}い、{統一|とういつ}されたつづりがありませんでした。'),
  ch('q2', 'detail', 'När kom hela bibelöversättningen?', ['1541', '1483', '1786', '1842'],
     'Hela bibelöversättningen kom 1541, och den blev en förebild för hur man skulle skriva i flera hundra år.', '{聖書|せいしょ}の{翻訳|ほんやく}は1541{年|ねん}に{完成|かんせい}しました。'),
  ch('q3', 'inference', 'Hur hjälpte boktryckarna till att göra språket mer enhetligt?', ['De använde samma stavning i alla böcker', 'De skrev nya lagar', 'De undervisade i skolan', 'De reste runt och talade'],
     'Boktryckarna använde samma stavning i alla böcker, så att samma former spreds över hela landet.', 'すべての{本|ほん}で{同|おな}じつづりを{使|つか}ったからです。'),
  ch('q4', 'usage', 'Vad betyder det att stavningen blev mer ljudenlig?', ['Man skrev orden mer som man säger dem', 'Orden blev längre', 'Man slutade använda vissa ord', 'Stavningen blev svårare'],
     'Vid stavningsreformen 1906 slutade man till exempel att skriva h före v i ord som vad, och stavningen blev mer ljudenlig.', '{言葉|ことば}を、{発音|はつおん}にもっと{近|ちか}い{形|かたち}で{書|か}くようになったという{意味|いみ}です。'),
  tf('q5', 'inference', 'Hiroshi tycker att Japan fick sitt gemensamma språk på ett helt annat sätt än Sverige.', False,
     '– I Japan fick vi vårt gemensamma språk på ett liknande sätt, tänker Hiroshi, genom skolan, tidningarna och radion.', 'ヒロシは「{日本|にほん}も{似|に}た{方法|ほうほう}で{標準語|ひょうじゅんご}ができた」と{考|かんが}えています。'),
 ])
conv = ('Ni pratar om standardspråk och om hur man lär sig att skriva rätt.',
 ['Finns det ett standardspråk i ditt land? Hur växte det fram?', 'Vilken dialekt eller vilket sätt att tala har hög prestige i ditt land?', 'Använder du en ordbok eller en ordlista när du skriver svenska?', 'Tycker du att det behövs språkvård? Varför eller varför inte?'])
fd(56, 'standardsvenskans-framvaxt', 'Standardsvenskans framväxt', '{標準|ひょうじゅん}スウェーデン{語|ご}の{成立|せいりつ}',
   'Lär dig förklara hur ett gemensamt svenskt skriftspråk växte fram och hur man talar om språknormer, prestige och språkvård.',
   'スウェーデン{語|ご}の{共通|きょうつう}の{書|か}き{言葉|ことば}がどのように{生|う}まれたかを{説明|せつめい}し、{言語規範|げんごきはん}、{威信|いしん}、{言語|げんご}の{整備|せいび}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['språk', 'språkhistoria'])
