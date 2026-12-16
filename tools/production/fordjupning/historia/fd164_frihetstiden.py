import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.partistrid.1', explanation={'sv': 'En partistrid är en hård kamp mellan partier. Under frihetstiden var striderna mellan de två partierna i riksdagen så hårda att många människor till slut blev trötta på riksdagen. Ordet används också om konflikter mellan partier i dag.',
    'ja': '「partistrid」は、{政党|せいとう}どうしの{激|はげ}しい{争|あらそ}いです。{自由|じゆう}の{時代|じだい}には、{議会|ぎかい}の{二|ふた}つの{党|とう}の{争|あらそ}いがとても{激|はげ}しく、{最後|さいご}には{多|おお}くの{人|ひと}が{議会|ぎかい}にうんざりしました。いまの{政党|せいとう}どうしの{対立|たいりつ}についても{使|つか}います。'})
fix('s.ostindiefarare.1', explanation={'sv': 'En ostindiefarare var ett skepp som seglade till Asien för att handla. Ett svenskt handelsföretag i Göteborg skickade ostindiefarare till Kina från 1732. Resan tog ungefär ett och ett halvt år, och skeppen kom hem med te, siden och porslin.',
    'ja': '「ostindiefarare」は、{交易|こうえき}のためにアジアへ{航海|こうかい}した{船|ふね}です。ヨーテボリのスウェーデンの{貿易会社|ぼうえきがいしゃ}は、1732{年|ねん}から{中国|ちゅうごく}へ{東|ひがし}インド{貿易船|ぼうえきせん}を{送|おく}りました。{航海|こうかい}にはおよそ1{年半|ねんはん}かかり、{船|ふね}はお{茶|ちゃ}、{絹|きぬ}、{磁器|じき}を{持|も}ち{帰|かえ}りました。'})
reading = ('När riksdagen styrde', [
 'När Karl XII dog år 1718 var Sverige trött på krig, och få ville ha envälde igen. Genom nya regeringsformer år 1719 och 1720 fick riksdagen den största makten, och kungen fick mycket lite att säga till om. Tiden från 1719 till 1772 kallas frihetstiden.',
 'Riksdagen var en ståndsriksdag med fyra stånd: adeln, prästerna, borgarna och bönderna. Från slutet av 1730-talet fanns det två partier som kämpade om makten. Partistriderna var hårda, och det fanns mycket korruption. Andra länder, till exempel Frankrike och Ryssland, gav pengar till riksdagsmän för att få dem att rösta på ett visst sätt.',
 'Det ena partiet styrde under lång tid och trodde på merkantilism. Sverige skulle sälja mer till andra länder än det köpte. Därför fick manufakturer som tillverkade tyg och andra varor stöd av staten. År 1731 grundades ett företag i Göteborg för handel med Asien. Ostindiefararna seglade till Kina och kom hem med te, siden och porslin.',
 'Det var också tiden för upplysningen, och många ville att människor skulle få tänka och skriva fritt. År 1766 kom den första tryckfrihetsförordningen. Den tog bort censuren av de flesta politiska texter, och den gav alla rätt att läsa statens handlingar. Det var början på offentlighetsprincipen. Prästen Anders Chydenius från Österbotten i Finland arbetade mycket för lagen. Sverige blev ett av de första länderna i världen med tryckfrihet i lag.',
 'Men många var trötta på partistriderna. Den 19 augusti 1772 gjorde den unge kungen Gustav III en statskupp, och ingen blev dödad. Han gav landet en ny regeringsform som gav kungen mycket mer makt. Frihetstiden var slut.',
 'Under 1800-talet förändrades Sverige igen. År 1814 hamnade Norge i en personalunion med Sverige: länderna hade samma kung men egna lagar. Sverige var fortfarande ett agrarsamhälle, och de flesta levde av jordbruk. Genom laga skifte från 1827 slogs böndernas små åkrar ihop, och många gårdar flyttades ut från byarna. Ståndsriksdagen fanns kvar ända till 1866.',
 ], [
  ch('q1', 'detail', 'Vem hade den största makten under frihetstiden?', ['Riksdagen', 'Kungen', 'Kyrkan', 'Handelsföretagen'],
     'Genom nya regeringsformer år 1719 och 1720 fick riksdagen den största makten, och kungen fick mycket lite att säga till om.', '{議会|ぎかい}がもっとも{大|おお}きな{権力|けんりょく}をもっていました。', correct=2),
  ch('q2', 'detail', 'Vilka var de fyra stånden?', ['Adeln, prästerna, borgarna och bönderna', 'Kungen, adeln, soldaterna och prästerna', 'Kungen, riksrådet, prästerna och bönderna', 'Adeln, soldaterna, köpmännen och arbetarna'],
     'Riksdagen var en ståndsriksdag med fyra stånd: adeln, prästerna, borgarna och bönderna.', '{貴族|きぞく}、{聖職者|せいしょくしゃ}、{市民|しみん}、{農民|のうみん}の{四|よっ}つです。', correct=0),
  ch('q3', 'usage', 'Vad var målet med merkantilismen?', ['Att sälja mer till andra länder än man köpte', 'Att köpa så mycket te som möjligt', 'Att ta bort alla skatter', 'Att ge makten till kungen'],
     'Sverige skulle sälja mer till andra länder än det köpte.', '{外国|がいこく}から{買|か}うより{多|おお}く{売|う}ることでした。', correct=2),
  tf('q4', 'detail', 'Tryckfrihetsförordningen från 1766 tog bort censuren av de flesta politiska texter.', True,
     'Den tog bort censuren av de flesta politiska texter, och den gav alla rätt att läsa statens handlingar.', '1766{年|ねん}の{出版自由法|しゅっぱんじゆうほう}は、{多|おお}くの{政治的|せいじてき}な{文章|ぶんしょう}の{検閲|けんえつ}をなくしました。'),
  tf('q5', 'inference', 'Gustav III ville att riksdagen skulle få ännu mer makt.', False,
     'Han gav landet en ny regeringsform som gav kungen mycket mer makt.', 'グスタフ3{世|せい}は{王|おう}の{権力|けんりょく}を{強|つよ}めました。'),
 ])
conv = ('Ni pratar om frihetstiden, om partier och om tryckfrihet.',
 ['Vad var bra och dåligt med att riksdagen hade så mycket makt?', 'Varför är det farligt när andra länder betalar politiker?', 'Varför tror du att tryckfrihet och offentlighetsprincip är viktiga?', 'Hur är det med tryckfriheten i ditt land i dag?', 'Hur förändrades landsbygden i ditt land när jordbruket blev modernt?'])
fd(164, 'frihetstiden', 'Frihetstiden och 1800-talet', '{自由|じゆう}の{時代|じだい}と1800{年代|ねんだい}',
   'Lär dig hur Sverige styrdes under frihetstiden, när riksdagen hade mer makt än kungen. Du får veta hur ståndsriksdagen och partierna fungerade, varför staten stödde handel och manufakturer hur Sverige fick en av världens första lagar om tryckfrihet och hur landet förändrades under 1800-talet.',
   '{議会|ぎかい}が{王|おう}よりも{強|つよ}い{力|ちから}をもっていた「{自由|じゆう}の{時代|じだい}」に、スウェーデンがどのように{治|おさ}められていたかを{学|まな}びます。{身分制議会|みぶんせいぎかい}と{政党|せいとう}のしくみ、{国|くに}が{貿易|ぼうえき}やマニュファクチュアを{支援|しえん}した{理由|りゆう}、そしてスウェーデンが{世界|せかい}で{最初|さいしょ}の{出版|しゅっぱん}の{自由|じゆう}の{法律|ほうりつ}の{一|ひと}つをどのようにもったか、そして1800{年代|ねんだい}に{国|くに}がどう{変|か}わったかがわかります。',
   'B2', reading, conv, tags=['historia', '1700-talet', 'politik'])
