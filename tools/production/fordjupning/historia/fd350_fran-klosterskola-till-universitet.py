import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kunskap på latin', [
 'När det romerska riket föll på 400-talet försvann mycket av antikens lärdom i Europa. Under den tidiga medeltiden var det framför allt i klostren som kunskapen levde kvar. Där fanns munkar och nunnor som kunde läsa latin, och i klosterskolorna lärde de barn och unga att läsa och skriva.',
 'Från 1000-talet byggdes katedralskolor vid domkyrkorna, och snart startade de första universiteten, till exempel i Bologna och Paris. Uppsala universitet grundades år 1477. Överallt undervisade man på latin, och därför kunde studenter från hela Europa förstå varandra.',
 'Först läste studenterna sju grundämnen, bland annat grammatik, logik, räkning och musik. Sedan kunde de gå vidare till juridik, medicin eller teologi, som var det finaste ämnet. Bibeln och Aristoteles, en filosof från Grekland, var de stora auktoriteterna.',
 'De lärda ville visa att tron och förnuftet hörde ihop. Den riktningen kallas skolastik. Studenterna övade på att tänka genom disputationer, där de diskuterade inför publik. Den traditionen finns kvar på universiteten än i dag: den som ska bli doktor försvarar sin avhandling på en disputation.',
 'I slutet av medeltiden ville en ny grupp lärda, humanisterna, gå tillbaka till antikens egna texter. De lärde sig grekiska för att kunna läsa de gamla filosoferna utan att gå via latin. De beundrade också de romerska talarna och tyckte att vältalighet var lika viktig som kunskap. Man måste kunna uttrycka sig väl, både i tal och i skrift.',
 ], [
  ch('q1', 'detail', 'Var levde kunskapen kvar under den tidiga medeltiden?', ['I klostren', 'På marknaderna', 'I kungens borg', 'I armén'],
     'Under den tidiga medeltiden var det framför allt i klostren som kunskapen levde kvar.', '{中世|ちゅうせい}の{初|はじ}めには、{知識|ちしき}はおもに{修道院|しゅうどういん}で{受|う}け{継|つ}がれました。'),
  ch('q2', 'inference', 'Varför kunde studenter från hela Europa förstå varandra?', ['Man undervisade på latin överallt', 'Alla talade grekiska', 'Alla kom från Paris', 'De läste bara musik'],
     'Överallt undervisade man på latin, och därför kunde studenter från hela Europa förstå varandra.', 'どこでもラテン{語|ご}で{教|おし}えていたので、ヨーロッパ{中|じゅう}の{学生|がくせい}が{互|たが}いに{理解|りかい}し{合|あ}えました。'),
  tf('q3', 'detail', 'Teologi var det första ämnet som studenterna läste.', False,
     'Sedan kunde de gå vidare till juridik, medicin eller teologi, som var det finaste ämnet.', '{学生|がくせい}はまず{基礎|きそ}{科目|かもく}を{学|まな}び、そのあとで{神学|しんがく}などに{進|すす}むことができました。'),
  ch('q4', 'usage', 'Vad gör man på en disputation i dag?', ['Försvarar sin avhandling', 'Lär sig läsa och skriva', 'Skriver av en bok för hand', 'Blir munk'],
     'Den traditionen finns kvar på universiteten än i dag: den som ska bli doktor försvarar sin avhandling på en disputation.', '{今|いま}でも、{博士|はかせ}になる{人|ひと}は{公開審査|こうかいしんさ}で{自分|じぶん}の{論文|ろんぶん}を{弁護|べんご}します。'),
  tf('q5', 'inference', 'Humanisterna tyckte att det räckte att ha mycket kunskap.', False,
     'De beundrade också de romerska talarna och tyckte att vältalighet var lika viktig som kunskap.', '{人文主義者|じんぶんしゅぎしゃ}は、{雄弁|ゆうべん}さも{知識|ちしき}と{同|おな}じくらい{大切|たいせつ}だと{考|かんが}えました。'),
 ])
conv = ('Ni pratar om hur man studerade på medeltiden och hur det är i dag.',
 ['Vilka likheter ser du mellan medeltidens universitet och universitet i dag?', 'Vad tror du att det var svårast med att studera på latin?', 'Är vältalighet viktigt i ditt ämne? Varför eller varför inte?', 'Hur gamla är de äldsta universiteten i Japan?'])
fd(350, 'fran-klosterskola-till-universitet', 'Från klosterskola till universitet', '{修道院|しゅうどういん}の{学校|がっこう}から{大学|だいがく}へ',
   'Lär dig hur kunskap levde kvar i Europa under medeltiden, hur de första universiteten fungerade och vad studenterna läste. Du kan också förklara vad humanisterna ville ändra och varför disputationen finns kvar i dag.',
   '{中世|ちゅうせい}のヨーロッパで{知識|ちしき}がどのように{受|う}け{継|つ}がれ、{最初|さいしょ}の{大学|だいがく}がどのように{運営|うんえい}され、{学生|がくせい}が{何|なに}を{学|まな}んだかを{知|し}ります。また、{人文主義者|じんぶんしゅぎしゃ}が{何|なに}を{変|か}えようとしたのか、なぜ{公開審査|こうかいしんさ}が{今|いま}も{残|のこ}っているのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'utbildning'])
