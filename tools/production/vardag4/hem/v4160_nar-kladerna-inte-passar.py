import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Nya byxor till Oskar', [
 'Karins son Oskar har vuxit ur alla sina byxor igen. På lördag går de till en butik för att köpa nya. Oskar spelar fotboll varje dag, så han vill ha byxor med mycket rörelsefrihet.',
 'Den första modellen är liten i storleken. Oskar kan knappt sätta sig i byxorna. – Ta samma modell en storlek större, säger kvinnan i butiken.',
 'Nästa modell är i stället stor i storleken. Byxorna glappar runt magen, och tröjan pöser över dem. – Du ser ut som om du har lånat pappas byxor, skrattar Karin.',
 'Till sist hittar de ett par stretchiga jeans. Oskar sätter sig, springer en bit i butiken och sträcker på benen. – Den här modellen sitter som gjuten, säger kvinnan i butiken.',
 'Karin behöver också nya byxor till jobbet. Hon hittar ett par med ett snyggt veck framtill, men de är lite för långa.',
 '– Jag orkar inte leta mer i dag, säger hon. De får duga. Hemma kan jag förkorta dem själv.'],
 [ch('q1', 'detail', 'Varför behöver Oskar nya byxor?', ['Han har vuxit ur de gamla.', 'De gamla är trasiga.', 'Han ska börja spela fotboll.', 'De gamla är för stora.'],
     'Karins son Oskar har vuxit ur alla sina byxor igen.', 'オスカルは{大|おお}きくなって、ズボンがまた{全部|ぜんぶ}{小|ちい}さくなってしまいました。'),
  ch('q2', 'usage', 'Vad betyder det att den första modellen är liten i storleken?', ['De är mindre än storleken på lappen säger.', 'De är gjorda för små barn.', 'De är billiga.', 'De är för långa.'],
     'Den första modellen är liten i storleken.', '「liten i storleken」は、サイズ{表示|ひょうじ}より{小|ちい}さめに{作|つく}られているという{意味|いみ}です。だから{一|ひと}つ{大|おお}きいサイズをすすめられます。'),
  tf('q3', 'detail', 'Den andra modellen sitter för löst.', True,
     'Byxorna glappar runt magen, och tröjan pöser över dem.', '2{本目|ほんめ}のズボンはウエストがぶかぶかで、セーターがその{上|うえ}でだぶついています。'),
  tf('q4', 'inference', 'Oskar kan röra sig bra i de stretchiga jeansen.', True,
     'Oskar sätter sig, springer en bit i butiken och sträcker på benen.', 'オスカルは{座|すわ}ったり{走|はし}ったり{脚|あし}を{伸|の}ばしたりできるので、そのジーンズは{動|うご}きやすいとわかります。'),
  ch('q5', 'inference', 'Vad tycker Karin om sina nya byxor?', ['De är inte perfekta, men bra nog.', 'De sitter perfekt.', 'De är för korta.', 'De är för tajta.'],
     'De får duga.', 'ズボンは{少|すこ}し{長|なが}すぎますが、カリンはこれで{間|ま}に{合|あ}わせることにして、{家|いえ}で{自分|じぶん}で{短|みじか}くするつもりです。')])
conv = ('Ni pratar om att prova och köpa kläder som passar, för er själva och för barn.',
 ['Vilka märken är små eller stora i storleken, tycker du?', 'Är rörelsefrihet viktigt för dig när du köper kläder?',
  'Vad gör du med kläder som barnen har vuxit ur?', 'Köper du ibland kläder som inte passar perfekt men får duga?'])
v4(160, 'nar-kladerna-inte-passar', 'När kläderna inte passar', '{服|ふく}が{合|あ}わないとき',
   'Lär dig säga att ett plagg är för litet eller för stort, förklara hur det sitter och bestämma om det är bra nog.',
   '{服|ふく}が{小|ちい}さすぎる、{大|おお}きすぎると{言|い}い、どう{合|あ}っているかを{説明|せつめい}して、それで{十分|じゅうぶん}かどうかを{決|き}められるようになります。',
   'B1', reading, conv, tags=['kläder', 'handel'])
