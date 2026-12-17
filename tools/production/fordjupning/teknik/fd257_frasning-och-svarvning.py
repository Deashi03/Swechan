import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.operatör.2', explanation={'sv': 'En operatör arbetar ofta i ett kontrollrum och följer processen på skärmar: hur mycket som produceras, om något larm går och om allt går som det ska. Det är ett vanligt jobb i fabriker, pappersbruk och vattenverk. Ordet operatör kan också betyda det företag som säljer mobilabonnemang.',
 'ja': 'オペレーターは{制御室|せいぎょしつ}で{働|はたら}くことが{多|おお}く、どれだけ{生産|せいさん}されているか、{警報|けいほう}が{鳴|な}っていないか、すべて{順調|じゅんちょう}かを{画面|がめん}で{見守|みまも}ります。{工場|こうじょう}、{製紙|せいし}{工場|こうじょう}、{浄水場|じょうすいじょう}などでよくある{仕事|しごと}です。「operatör」は、{携帯電話|けいたいでんわ}の{契約|けいやく}を{売|う}る{通信|つうしん}{会社|がいしゃ}の{意味|いみ}にもなります。'})
reading = ('Att skära fram en form', [
 'Många delar i maskiner, bilar och cyklar börjar som ett block eller en stång av metall. Sedan tar man bort material tills bara den färdiga formen är kvar. De två vanligaste metoderna är att svarva och att fräsa.',
 'När man svarvar sitter arbetsstycket fast i maskinen och snurrar snabbt. Ett skärverktyg förs längs med det och skär bort tunna lager. Så får man runda delar, till exempel axlar och skruvar. När man fräser är det i stället verktyget som snurrar, medan arbetsstycket flyttas långsamt mot det. Så kan man göra platta ytor, spår och hål med raka kanter.',
 'I båda fallen lossnar mycket spån, alltså små tunna bitar av metall. Både verktyget och arbetsstycket blir varma. Därför sprutar maskinen skärvätska, som kyler, gör att verktyget glider lättare och spolar bort spånet.',
 'Förr styrde man verktyget med händerna. I dag är de flesta maskiner i industrin CNC-maskiner, som följer ett program i en dator. De kan göra exakt samma rörelser tusentals gånger och arbeta hela natten utan paus. Det ger en precision på hundradels millimeter, vilket behövs när delar ska passa ihop i en motor.',
 'Maskinerna sköter sig ändå inte själva. En industritekniker ställer in maskinen, skriver eller laddar in programmet och lagar fel. En operatör följer ofta produktionen på skärmar och ser till att allt går som det ska. Det finns ett stort behov av båda yrkena i svensk industri.'],
 [ch('q1', 'detail', 'Vad är det som snurrar när man svarvar?', ['Arbetsstycket', 'Skärverktyget', 'Skärvätskan', 'Operatören'],
     'När man svarvar sitter arbetsstycket fast i maskinen och snurrar snabbt.', '{旋盤|せんばん}で{削|けず}るとき、{加工物|かこうぶつ}は{機械|きかい}に{固定|こてい}されて{速|はや}く{回転|かいてん}します。'),
  tf('q2', 'detail', 'Skärvätskan används bara för att göra maskinen ren.', False,
     'Därför sprutar maskinen skärvätska, som kyler, gör att verktyget glider lättare och spolar bort spånet.', 'そのため{機械|きかい}は{切削油|せっさくゆ}を{吹|ふ}きつけます。{切削油|せっさくゆ}は{冷|ひ}やし、{工具|こうぐ}をすべりやすくし、{削|けず}りくずを{流|なが}します。'),
  ch('q3', 'usage', 'Vilken metod passar för att göra en platt yta med raka kanter?', ['Att fräsa', 'Att svarva', 'Att spruta', 'Att ladda'],
     'Så kan man göra platta ytor, spår och hål med raka kanter.', 'このようにして、{平|たい}らな{面|めん}や{溝|みぞ}、まっすぐな{縁|ふち}の{穴|あな}を{作|つく}ることができます。'),
  ch('q4', 'inference', 'Varför passar CNC-maskiner när man behöver många likadana delar?', ['De gör samma rörelser exakt likadant många gånger', 'De behöver inget program', 'De gör inga spån', 'De styrs med händerna'],
     'De kan göra exakt samma rörelser tusentals gånger och arbeta hela natten utan paus.', 'CNCマシンはまったく{同|おな}じ{動|うご}きを{何千回|なんぜんかい}もくり{返|かえ}し、{一晩中|ひとばんじゅう}{休|やす}まずに{動|うご}くことができます。'),
  tf('q5', 'inference', 'Även med CNC-maskiner behövs det människor i verkstaden.', True,
     'Maskinerna sköter sig ändå inte själva.', 'それでも、{機械|きかい}がひとりでに{何|なん}でもするわけではありません。')])
conv = ('Ni pratar om arbete i verkstäder och fabriker.',
 ['Har du någon gång arbetat med en maskin? Vad gjorde du?', 'Vad tror du är svårast i jobbet som industritekniker?',
  'Skulle du hellre arbeta med händerna eller framför en skärm?', 'Vilka saker omkring dig tror du är svarvade eller frästa?'])
fd(257, 'frasning-och-svarvning', 'Fräsning och svarvning', 'フライス{加工|かこう}と{旋盤加工|せんばんかこう}',
   'Lär dig förklara hur man formar metall genom att svarva och fräsa och vilka yrken som arbetar med maskinerna.',
   '{旋盤|せんばん}やフライスで{金属|きんぞく}の{形|かたち}をどう{作|つく}るか、そして{機械|きかい}を{扱|あつか}う{職業|しょくぎょう}について{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'industri'])
