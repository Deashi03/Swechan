import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.montera.1', defSv='Sätta ihop något av flera delar, eller sätta fast något, till exempel på en vägg.',
    defJa='いくつかの{部分|ぶぶん}から{何|なに}かを{組|く}み{立|た}てたり、{壁|かべ}などに{何|なに}かを{取|と}りつけたりする。',
    examples=[{'sv': 'Vi monterar den nya sängen själva.', 'ja': '{新|あたら}しいベッドは{自分|じぶん}たちで{組|く}み{立|た}てます。'}],
    frame={'subject': 'Han', 'complement': 'sängen'})
fix('s.garanti.1', examples=[{'sv': 'Datorn har två års garanti.', 'ja': 'このパソコンには2{年|ねん}の{保証|ほしょう}がついています。'}])
fix('s.strykjärn.1', defSv='En varm sak som man använder för att göra kläder släta.',
    defJa='{服|ふく}のしわをのばすために{使|つか}う、{熱|あつ}くなる{道具|どうぐ}。')
reading = ('Sara slänger inte i onödan', [
 'Förr handlade Sara nya saker hela tiden. Om något gick sönder, slängde hon det och köpte nytt. Nu vill hon leva på ett annat sätt. Hon vill laga det som går att laga.',
 'I måndags tappade hon sin bästa kopp på golvet. Koppen gick i tre delar. Sara tog fram lim och limmade ihop den. Nu kan hon använda den igen.',
 'Men i tisdags slutade hennes strykjärn att fungera. Det var bara ett år gammalt. Hon hade kvar papperet från affären. Strykjärnet hade två års garanti, så hon tog med det till affären för att reklamera det.',
 '– Det ska inte gå sönder så fort, sa mannen i affären. Du får ett nytt. Billiga saker har ofta kort livslängd, men det här ska hålla länge.',
 'På helgen köpte Sara en gammal stol på en loppis. Den var i delar, så hon fick montera den själv. Det tog två timmar. – Den håller säkert i tjugo år till, sa hon nöjd.'],
 [ch('q1', 'detail', 'Vad gjorde Sara förr när något gick sönder?', ['Hon slängde det och köpte nytt.', 'Hon lagade det själv.', 'Hon reklamerade det.', 'Hon gav det till en vän.'],
     'Om något gick sönder, slängde hon det och köpte nytt.', '{以前|いぜん}は、{何|なに}かが{壊|こわ}れたら{捨|す}てて{新|あたら}しいものを{買|か}っていました。'),
  tf('q2', 'detail', 'Sara slängde koppen som gick sönder.', False,
     'Sara tog fram lim och limmade ihop den.', 'サラは{接着剤|せっちゃくざい}でカップをくっつけました。'),
  ch('q3', 'inference', 'Varför kunde Sara reklamera strykjärnet?', ['Det hade fortfarande garanti.', 'Hon hade köpt det i går.', 'Hon ville ha ett dyrare.', 'Hon hade tappat det.'],
     'Strykjärnet hade två års garanti, så hon tog med det till affären för att reklamera det.', 'アイロンには2{年|ねん}の{保証|ほしょう}があり、まだ1{年|ねん}しかたっていなかったからです。'),
  ch('q4', 'usage', 'Vad betyder det att billiga saker har kort livslängd?', ['De går sönder efter kort tid.', 'De är lätta att laga.', 'De är små.', 'Man får dem gratis.'],
     'Billiga saker har ofta kort livslängd, men det här ska hålla länge.', '{寿命|じゅみょう}が{短|みじか}いとは、{短|みじか}い{期間|きかん}で{壊|こわ}れるという{意味|いみ}です。'),
  tf('q5', 'detail', 'Sara fick sätta ihop stolen själv.', True,
     'Den var i delar, så hon fick montera den själv.', 'いすはばらばらだったので、サラは{自分|じぶん}で{組|く}み{立|た}てなければなりませんでした。')])
conv = ('Ni pratar om att laga, byta och slänga saker hemma.',
 ['Vad gör du när något hemma går sönder?', 'Har du någon gång reklamerat en vara? Vad hände?',
  'Vilka saker tycker du ska ha lång livslängd?', 'Monterar du möbler själv, eller ber du någon om hjälp?'])
vd(8, 'laga-i-stallet-for-att-slanga', 'Laga i stället för att slänga', '{捨|す}てずに{直|なお}す',
   'Lär dig berätta vad du gör när något går sönder: om du lagar det själv, reklamerar det eller köper nytt.',
   '{物|もの}が{壊|こわ}れたときに、{自分|じぶん}で{直|なお}すか、{店|みせ}に{申|もう}し{出|で}るか、{新|あたら}しく{買|か}うかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'reparationer', 'hållbarhet'])
