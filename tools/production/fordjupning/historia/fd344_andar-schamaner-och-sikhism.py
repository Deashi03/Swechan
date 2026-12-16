import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mask.3', defSv='Färg i ansiktet, peruk och annat som ändrar utseendet på den som spelar en roll på teatern.',
    defJa='{劇場|げきじょう}で{役|やく}を{演|えん}じる{人|ひと}の{外見|がいけん}を{変|か}える、{顔|かお}に{塗|ぬ}る{色|いろ}やかつらなど。')
reading = ('Olika sätt att möta det heliga', [
 'Många religioner i världen har ingen helig skrift och ingen stor kyrka. De lever vidare genom berättelser och fester. I många traditioner i Afrika finns en skapargud, som skapade världen men som finns långt borta från människorna. Närmare finns andevärlden: andar i naturen och förfäderna, alltså släktingar som har dött.',
 'Därför är det viktigt att vörda sina förfäder. Man kan offra mat eller dryck till dem. Vid stora fester dansar man till trummor, och hos en del folk i Västafrika bär dansarna masker av trä. Enligt tron kan en ande komma till festen genom masken.',
 'Tron att djur, växter och stenar har en själ kallar forskare för animism. För den som har en sådan tro är berg, floder och träd besjälade. I Japan finns liknande tankar i den gamla japanska religionen.',
 'Hos många urfolk, till exempel i Sibirien och i norra Europa, fanns det en schaman. Enligt tron kunde schamanen få kontakt med andarna, till exempel för att bota en sjuk. Med hjälp av trummor och sång föll schamanen i trans och reste i tanken till andevärlden.',
 'En helt annan tradition är sikhismen, som började i Indien för drygt 500 år sedan. Många sikher klipper aldrig håret, och männen låter skägget växa. I varje gurdwara, sikhernas tempel, finns en langar. Där sitter rika och fattiga bredvid varandra på golvet och äter samma mat gratis. Tanken är att alla människor är lika mycket värda.',
 ], [
  ch('q1', 'detail', 'Var finns skaparguden i många traditioner i Afrika?', ['Långt borta från människorna', 'I varje hus', 'I floderna', 'I masken'],
     'I många traditioner i Afrika finns en skapargud, som skapade världen men som finns långt borta från människorna.', 'アフリカの{多|おお}くの{伝統|でんとう}では、{創造神|そうぞうしん}は{人間|にんげん}から{遠|とお}く{離|はな}れたところにいます。'),
  tf('q2', 'inference', 'Masken kan vara ett sätt att få kontakt med andevärlden.', True,
     'Enligt tron kan en ande komma till festen genom masken.', 'その{信仰|しんこう}によれば、{霊|れい}は{仮面|かめん}を{通|とお}して{祭|まつ}りにやって{来|く}ることができます。'),
  ch('q3', 'usage', 'Vad betyder det att ett berg är besjälat?', ['Att berget har en själ', 'Att berget är mycket högt', 'Att ingen får gå dit', 'Att det finns en kyrka där'],
     'För den som har en sådan tro är berg, floder och träd besjälade.', 'そのような{信仰|しんこう}を{持|も}つ{人|ひと}にとっては、{山|やま}や{川|かわ}や{木|き}に{魂|たましい}が{宿|やど}っています。'),
  ch('q4', 'detail', 'Hur föll schamanen i trans?', ['Med hjälp av trummor och sång', 'Genom att äta mycket', 'Genom att sova länge', 'Med hjälp av en helig skrift'],
     'Med hjälp av trummor och sång föll schamanen i trans och reste i tanken till andevärlden.', '{太鼓|たいこ}と{歌|うた}によって、シャーマンはトランス{状態|じょうたい}に{入|はい}りました。'),
  tf('q5', 'inference', 'I en langar får de rika sitta vid ett eget bord.', False,
     'Där sitter rika och fattiga bredvid varandra på golvet och äter samma mat gratis.', 'ランガルでは、{豊|ゆた}かな{人|ひと}も{貧|まず}しい{人|ひと}も{床|ゆか}に{並|なら}んで{座|すわ}り、{同|おな}じ{食事|しょくじ}を{無料|むりょう}で{食|た}べます。'),
 ])
conv = ('Ni pratar om olika religiösa traditioner och hur de syns i vardagen.',
 ['Finns det platser i naturen som du tycker känns heliga? Vilka?', 'Hur visar man respekt för sina förfäder i Japan?', 'Vad tycker du om tanken bakom langar, att alla äter samma mat tillsammans?', 'Varför tror du att trummor och dans är viktiga i så många religioner?'])
fd(344, 'andar-schamaner-och-sikhism', 'Andar, schamaner och sikhism', '{霊|れい}、シャーマン、シク{教|きょう}',
   'Lär dig hur människor i olika delar av världen tänker om andar, förfäder och naturen, och vad en schaman gör enligt tron. Du kan också berätta hur tanken om att alla är lika mycket värda syns hos sikherna.',
   '{世界|せかい}のさまざまな{地域|ちいき}の{人々|ひとびと}が{霊|れい}や{祖先|そせん}、{自然|しぜん}をどう{考|かんが}えているか、そして{信仰|しんこう}の{中|なか}でシャーマンが{何|なに}をするのかを{学|まな}びます。また、「すべての{人|ひと}は{同|おな}じように{価値|かち}がある」という{考|かんが}えが、シク{教徒|きょうと}の{間|あいだ}でどのように{表|あらわ}れているかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion'])
