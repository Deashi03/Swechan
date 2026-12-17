import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Släktträff på landet', [
 'Varje sommar har Karins släkt en stor släktträff. Det är den viktigaste familjehögtiden på hela året, och hela tjocka släkten kommer, ungefär fyrtio personer. I år är sammankomsten hos Karins moster Eva på landet.',
 'Släktingarna kommer från Kiruna, från Malmö och till och med från Japan, där Kenjis föräldrar bor. Kusiner som inte har setts på flera år återförenas. Karin kommer från en storfamilj med sju syskon, så det blir mycket folk.',
 'De långväga gästerna övernattar i huset, och barnen sover på luftmadrass på vinden. Värdparet, moster Eva och hennes man Mats, har planerat i flera veckor. Alla turas om att laga mat och diska.',
 'På lördagen äter de vid ett långbord i trädgården. De minsta sitter vid ett eget barnbord. När de har ätit springer barnen fram och tackar för maten. Sedan tar de ett stort familjefoto på trappan.',
 'Förr var det ofta familjebråk på träffarna, men i år har alla bestämt sig för att hålla sams. – Det är sammanhållningen som är det bästa med vår släkt, säger moster Eva.'],
 [ch('q1', 'detail', 'Hur många personer kommer till släktträffen?', ['Ungefär fyrtio', 'Ungefär tio', 'Ungefär hundra', 'Sju'],
     'Det är den viktigaste familjehögtiden på hela året, och hela tjocka släkten kommer, ungefär fyrtio personer.', '{親戚|しんせき}{一同|いちどう}、{約|やく}40{人|にん}が{集|あつ}まります。'),
 ch('q2', 'detail', 'Var sover barnen?', ['På luftmadrass på vinden', 'I ett gästrum', 'I ett tält i trädgården', 'Hemma hos Karin'],
     'De långväga gästerna övernattar i huset, och barnen sover på luftmadrass på vinden.', '{子|こ}どもたちは{屋根裏|やねうら}でエアマットレスに{寝|ね}ます。'),
 ch('q3', 'usage', 'Vad betyder hela tjocka släkten?', ['Alla släktingar, också de man sällan träffar', 'Bara de släktingar som är stora', 'Bara föräldrarna och barnen', 'Bara de som bor nära'],
     'Det är den viktigaste familjehögtiden på hela året, och hela tjocka släkten kommer, ungefär fyrtio personer.', '「tjocka släkten」は、あまり{会|あ}わない{人|ひと}も{含|ふく}めた{親戚|しんせき}{全員|ぜんいん}です。'),
 ch('q4', 'inference', 'Varför blir det mycket folk?', ['Karin kommer från en storfamilj', 'Grannarna kommer också', 'Det är ett bröllop', 'Eva har bjudit sina kollegor'],
     'Karin kommer från en storfamilj med sju syskon, så det blir mycket folk.', 'カリンは7{人|にん}きょうだいの{大家族|だいかぞく}の{出身|しゅっしん}なので、{人|ひと}がたくさん{集|あつ}まります。'),
 tf('q5', 'inference', 'Släktträffarna har inte alltid varit lugna.', True,
     'Förr var det ofta familjebråk på träffarna, men i år har alla bestämt sig för att hålla sams.', '{昔|むかし}は{集|あつ}まりでよく{家族|かぞく}げんかがありました。')])
conv = ('Ni pratar om släktträffar och andra familjesammankomster.',
 ['När träffas hela din släkt? Till exempel på nyår eller obon?', 'Vad är det bästa och det svåraste med stora familjesammankomster?', 'Brukar ni säga något som liknar tack för maten i ditt land?', 'Hur kan man hålla sams när många släktingar är på samma ställe?'])
v3(118, 'familjesammankomster', 'Familjesammankomster', '{家族|かぞく}の{集|あつ}まり',
   'Lär dig prata om stora släktträffar: att ta emot långväga gäster, äta tillsammans vid långbordet och hålla sams med hela släkten.',
   '{親戚|しんせき}の{大|おお}きな{集|あつ}まりについて{話|はな}せるようになります。{遠方|えんぽう}からのお{客|きゃく}さんを{迎|むか}えること、{長|なが}いテーブルでいっしょに{食事|しょくじ}をすること、{親戚|しんせき}みんなと{仲|なか}よくすることを{学|まな}びます。',
   'B1', reading, conv, tags=['familj', 'högtider', 'släkt'])
