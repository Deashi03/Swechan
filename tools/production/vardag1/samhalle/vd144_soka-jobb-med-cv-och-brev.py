import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.platsannons.1', defSv='En text, ofta på nätet, där ett företag eller en myndighet berättar att de söker någon till ett jobb.',
    defJa='{会社|かいしゃ}や{役所|やくしょ}が、{仕事|しごと}をする{人|ひと}を{探|さが}していると{知|し}らせる、よくインターネットに{出|で}る{文章|ぶんしょう}。')
fix('s.söka-jobb.1', examples=[{'sv': 'Hon söker jobb som lärare.', 'ja': '{彼女|かのじょ}は{教師|きょうし}の{仕事|しごと}を{探|さが}しています。'}])
fix('s.anställa.1', examples=[{'sv': 'Företaget ska anställa två nya personer.', 'ja': '{会社|かいしゃ}は{新|あたら}しい{人|ひと}を2{人|ふたり}{雇|やと}う{予定|よてい}です。'}])
reading = ('Ett jobb med resor till Japan', [
 'Saki har bott i Stockholm i två år och söker jobb. En kväll hittar hon en platsannons på nätet. Ett företag som säljer resor till Japan söker en person som kan planera resor och svara på frågor från kunder.',
 'I platsannonsen står det att man måste ha god samarbetsförmåga och tycka om att prata med människor. Längst ner står det: ”Kunskaper i japanska är meriterande.” Saki ler. Det är hennes första språk.',
 'Först skriver hon sitt CV. Hon skriver om sin utbildning och sina jobb, och det nyaste jobbet står först. Under språkkunskaper skriver hon: japanska, engelska och svenska. Som referens skriver hon sin förra chef på ett hotell i Kyoto.',
 'Sedan skriver hon ett personligt brev på en sida. Hon berättar att hon har arbetat i en grupp på hotellet och att hon tycker om att hjälpa gäster. Hon skriver också varför hon vill ha just det här jobbet.',
 'Efter två veckor ringer företaget. Chefen säger att det är en stor merit att Saki känner både Sverige och Japan. Han har redan pratat med hennes förra chef. – Vi vill gärna anställa dig, säger han. Kan du börja i maj?'],
 [ch('q1', 'detail', 'Vad gör företaget i platsannonsen?', ['Det säljer resor till Japan', 'Det har ett hotell i Kyoto', 'Det säljer japansk mat', 'Det lär ut japanska'],
     'Ett företag som säljer resor till Japan söker en person som kan planera resor och svara på frågor från kunder.', 'その{会社|かいしゃ}は{日本|にほん}への{旅行|りょこう}を{売|う}っています。'),
  tf('q2', 'usage', 'Man måste kunna japanska för att få jobbet.', False,
     '”Kunskaper i japanska är meriterande.”', '「meriterande」は{必須|ひっす}ではなく、あれば{有利|ゆうり}だという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vem är Sakis referens?', ['Hennes förra chef på ett hotell', 'En lärare i Stockholm', 'En kund på företaget', 'Hennes svenska vän'],
     'Som referens skriver hon sin förra chef på ett hotell i Kyoto.', '{京都|きょうと}のホテルの{前|まえ}の{上司|じょうし}を{照会先|しょうかいさき}にしました。'),
  ch('q4', 'usage', 'Vad skriver Saki om i sitt personliga brev?', ['Varför hon vill ha jobbet', 'Sitt personnummer', 'Var hon bor i Stockholm', 'Hur mycket lön hon vill ha'],
     'Hon skriver också varför hon vill ha just det här jobbet.', 'カバーレターには、なぜその{仕事|しごと}をしたいのかを{書|か}きました。'),
  tf('q5', 'inference', 'Företaget har talat med Sakis referens innan chefen ringer henne.', True,
     'Han har redan pratat med hennes förra chef.', '{会社|かいしゃ}の{人|ひと}はサキに{電話|でんわ}する{前|まえ}に、{前|まえ}の{上司|じょうし}と{話|はな}していました。')])
conv = ('Du ska söka ett jobb i Sverige och pratar med en vän om ansökan.',
 ['Vad skriver man i ett CV i Sverige? Vad skriver man inte?', 'Vilka meriter har du som du kan skriva om?',
  'Vem skulle kunna vara din referens?', 'Hur är ett personligt brev annorlunda än en ansökan i Japan?'])
vd(144, 'soka-jobb-med-cv-och-brev', 'Söka jobb med CV och brev', '{履歴書|りれきしょ}と{手紙|てがみ}で{仕事|しごと}に{応募|おうぼ}する',
   'Lär dig läsa en platsannons och berätta om din utbildning, dina jobb och dina styrkor när du söker jobb i Sverige.',
   '{求人広告|きゅうじんこうこく}を{読|よ}み、スウェーデンで{仕事|しごと}に{応募|おうぼ}するときに、{自分|じぶん}の{学歴|がくれき}や{職歴|しょくれき}、{強|つよ}みについて{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['samhälle', 'arbete', 'ansökan'])
