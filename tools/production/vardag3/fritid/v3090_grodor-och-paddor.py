import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.pilgiftsgroda.1', explanation={'sv': 'Pilgiftsgrodor är små grodor som lever i regnskogar i varma länder. De har mycket klara färger, till exempel blått, gult eller rött. Färgerna visar andra djur att grodan är giftig och inte går att äta. Några folk i regnskogen har använt giftet från vissa arter på sina pilar när de jagar. Därför har grodorna fått sitt namn.',
    'ja': 'ヤドクガエルは{暖|あたた}かい{国|くに}の{熱帯雨林|ねったいうりん}にすむ{小|ちい}さなカエルです。{青|あお}、{黄色|きいろ}、{赤|あか}などのとても{鮮|あざ}やかな{色|いろ}をしています。その{色|いろ}は、{毒|どく}があって{食|た}べられないことをほかの{動物|どうぶつ}に{知|し}らせています。{熱帯雨林|ねったいうりん}のいくつかの{民族|みんぞく}は、{狩|か}りのときに、ある{種|しゅ}のカエルの{毒|どく}を{矢|や}に{塗|ぬ}って{使|つか}ってきました。それでこの{名前|なまえ}がつきました。'})
reading = ('Grodorna i dammen', [
 'Hassan bor i ett hus på landet med sin son Adam. Bakom huset finns en liten damm. En kväll i april hör de ett starkt ljud därifrån. – Det är grodorna som kväker, säger Hassan. De har vandrat hit från skogen, och de kommer till samma damm varje år.',
 'Nära kanten sitter en groda i gräset. Den är brun och slät och har långa bakben. – Med bakbenen kan den hoppa långt, säger Hassan. Nu ska grodorna lägga ägg i vattnet.',
 'På stigen tillbaka ser de en padda. Den är större än grodan och har torr, vårtig hud. Den går mer än den hoppar. I gräset bredvid ligger något som ser ut som en liten brun orm. – Det är en kopparödla, säger Hassan. Den är inte farlig. Den har inga ben, men den är en ödla.',
 'I maj går Adam till dammen igen. Nu simmar massor av nykläckta ungar i vattnet. Hassan berättar att groddjur är skyddade i Sverige. Man får inte döda dem, fånga dem eller flytta dem till ett annat ställe.',
 'På kvällen läser Adam om grodor i andra länder. I södra Sverige finns lövgrodan, som är klart grön och kan klättra i träd. I regnskogen finns pilgiftsgrodor, som är röda, blå eller gula. Deras färger varnar andra djur: Ät inte mig, jag är giftig!',
 ], [
  ch('q1', 'detail', 'Varifrån har grodorna kommit?', ['Från skogen', 'Från havet', 'Från en damm i staden', 'Från Hassans trädgård'],
     'De har vandrat hit från skogen, och de kommer till samma damm varje år.', 'カエルたちは{森|もり}から{移動|いどう}してきて、{毎年|まいとし}{同|おな}じ{池|いけ}に{来|き}ます。'),
  ch('q2', 'detail', 'Hur ser paddans hud ut?', ['Torr och vårtig', 'Brun och slät', 'Klart grön', 'Röd och blå'],
     'Den är större än grodan och har torr, vårtig hud.', 'ヒキガエルの{皮膚|ひふ}は{乾|かわ}いていて、いぼだらけです。'),
  ch('q3', 'usage', 'Vad är en kopparödla?', ['En ödla utan ben', 'En liten orm', 'En sorts groda', 'En padda med brun hud'],
     'Den har inga ben, men den är en ödla.', '{脚|あし}はありませんが、ヘビではなくトカゲです。'),
  tf('q4', 'detail', 'Man får flytta grodor till en annan damm i Sverige.', False,
     'Man får inte döda dem, fånga dem eller flytta dem till ett annat ställe.', 'スウェーデンでは{両生類|りょうせいるい}を{殺|ころ}したり、{捕|つか}まえたり、ほかの{場所|ばしょ}に{移|うつ}したりしてはいけません。'),
  tf('q5', 'inference', 'Pilgiftsgrodornas klara färger skyddar dem.', True,
     'Deras färger varnar andra djur: Ät inte mig, jag är giftig!', '{鮮|あざ}やかな{色|いろ}がほかの{動物|どうぶつ}に{毒|どく}があることを{知|し}らせます。'),
 ])
conv = ('Ni pratar om grodor och paddor.',
 ['Har du hört grodor kväka? Var och när?', 'Tycker du att grodor och paddor är söta eller obehagliga?', 'Varför tror du att groddjur är skyddade i Sverige?', 'Finns det grodor med klara färger där du kommer ifrån?'])
v3(90, 'grodor-och-paddor', 'Grodor och paddor', 'カエルとヒキガエル',
   'Lär dig skilja grodor från paddor, berätta hur groddjur lever i och vid vatten och förstå varför de är skyddade i Sverige.',
   'カエルとヒキガエルの{見分|みわ}け{方|かた}、{両生類|りょうせいるい}が{水|みず}の{中|なか}や{水辺|みずべ}でどのように{暮|く}らしているか、そしてスウェーデンですべての{両生類|りょうせいるい}が{保護|ほご}されている{理由|りゆう}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'groddjur'],
   factSources=[{'text': 'I Sverige finns tretton arter av groddjur. Alla är fridlysta: man får inte döda, skada eller fånga dem, och man får alltså inte heller flytta dem till ett annat ställe. Undantag: man får samla in lite rom av vanlig groda, åkergroda och vanlig padda för att studera den, om man sätter tillbaka djuren på samma plats.', 'source': 'Naturvårdsverket (fridlysta arter); artskyddsförordningen (2007:845) 6 §; Artdatabanken, SLU (Sveriges grod- och kräldjur)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Grodor har slät och fuktig hud och långa bakben. Paddor har torrare, vårtig hud och går eller kryper oftare än de hoppar. Paddans hudkörtlar innehåller ett ämne som är giftigt eller obehagligt för djur som försöker äta den.', 'source': 'Naturhistoriska riksmuseet (kräldjur och groddjur)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Grodor fångar insekter med en lång och klibbig tunga. Vanlig groda och vanlig padda samlas i dammar på våren för att leka, och hanarna låter då.', 'source': 'Naturhistoriska riksmuseet (kräldjur och groddjur)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Lövgrodan är klart grön och klättrar i buskar och träd. I Sverige finns den bara i söder, främst i Skåne.', 'source': 'Artdatabanken, SLU (Sveriges grod- och kräldjur)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Pilgiftsgrodor lever i tropiska regnskogar i Syd- och Mellanamerika. Deras klara färger varnar för giftet, och ursprungsfolk har använt gift från några arter på pilar.', 'source': 'Nationalencyklopedin (pilgiftsgrodor)', 'checked': '2026-12-03', 'recheck': 'aldrig'}])
