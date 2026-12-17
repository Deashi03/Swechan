import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.lift.2', examples=[{'sv': 'Kan jag få lift hem?', 'ja': '{家|いえ}まで{車|くるま}に{乗|の}せてもらえますか。'}])
fix('s.alpin.1', examples=[
    {'sv': 'Det alpina landskapet har höga berg med snö på toppen.', 'ja': 'アルプスのような{高山|こうざん}の{景色|けしき}には、{頂上|ちょうじょう}に{雪|ゆき}のある{高|たか}い{山|やま}があります。'},
    {'sv': 'Högt upp på berget växer små alpina växter.', 'ja': '{山|やま}の{高|たか}いところには、{小|ちい}さな{高山植物|こうざんしょくぶつ}が{生|は}えています。'}])
reading = ('Sportlov i fjällen', [
 'Aiko, Erik, Mia och Leo åker till fjällen på sportlovet. Aiko och Erik har åkt skidor sedan de var unga, men för Leo är det första gången. Mia tycker mest om utförsåkning.',
 'Första morgonen hyr de skidor, stavar och pjäxor. Leos pjäxor är för stora, så han får byta. Sedan köper Erik liftkort för hela veckan. – Liftkorten är dyra, säger han, men vi ska ju åka varje dag.',
 'Leo börjar i en liten backe för barn. Han håller hårt i stavarna och åker långsamt ner. Mia vill åka i de svåra pisterna högt upp. Hon tar liften upp till toppen med Erik.',
 'På eftermiddagen finns det en lek för barn vid backen. Barnen kastar snöbollar på en stor måltavla. Leo träffar mitt i och får ett litet pris.',
 'På kvällen äter familjen middag och pratar om dagen. – Alpin skidåkning är det roligaste som finns! säger Mia. Aiko berättar att skidåkning är populärt i Japan också. – På Hokkaido är snön mjuk och fin, säger hon.'],
 [ch('q1', 'detail', 'Varför fick Leo byta pjäxor?', ['De var för stora', 'De var för små', 'De var för dyra', 'De var för gamla'],
     'Leos pjäxor är för stora, så han får byta.', 'レオのスキーブーツは{大|おお}きすぎたので、{取|と}り{替|か}えてもらいました。'),
  ch('q2', 'usage', 'Vad köper man för att få åka liften?', ['Ett liftkort', 'Ett par stavar', 'En måltavla', 'Ett par pjäxor'],
     'Sedan köper Erik liftkort för hela veckan.', 'リフトに{乗|の}るには、リフト{券|けん}を{買|か}います。エリックは1{週間|しゅうかん}{分|ぶん}を{買|か}いました。'),
  tf('q3', 'inference', 'Mia har åkt skidor många gånger förut.', True,
     'Mia vill åka i de svåra pisterna högt upp.', 'ミアは{難|むずか}しいコースを{滑|すべ}りたがっているので、スキーに{慣|な}れていることがわかります。'),
  tf('q4', 'detail', 'Leo träffade inte måltavlan.', False,
     'Leo träffar mitt i och får ett litet pris.', 'レオは{的|まと}の{真|ま}ん{中|なか}に{当|あ}てて、{小|ちい}さな{賞品|しょうひん}をもらいました。'),
  ch('q5', 'detail', 'Var är snön mjuk och fin, enligt Aiko?', ['På Hokkaido', 'I de svenska fjällen', 'I backen för barn', 'I de svåra pisterna'],
     '– På Hokkaido är snön mjuk och fin, säger hon.', 'アイコは、{北海道|ほっかいどう}の{雪|ゆき}はやわらかくてきれいだと{言|い}っています。')])
conv = ('Ni pratar om skidåkning och vintersporter.',
 ['Har du åkt skidor? Var och när?', 'Tycker du mer om utförsåkning eller om att åka i spår?',
  'Vad behöver man ha med sig eller hyra när man åker skidor?', 'Vilka platser för skidåkning i Japan eller i Sverige känner du till?'])
vd(162, 'en-vecka-i-skidbacken', 'En vecka i skidbacken', 'スキー{場|じょう}での1{週間|しゅうかん}',
   'Lär dig att prata om en skidresa: vad man hyr och köper, hur man tar sig upp i backen och vad man tycker om att åka.',
   'スキー{旅行|りょこう}について、{何|なに}を{借|か}りて{何|なに}を{買|か}うか、どうやって{坂|さか}の{上|うえ}まで{行|い}くか、{滑|すべ}ってどう{感|かん}じたかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'vintersport'])
