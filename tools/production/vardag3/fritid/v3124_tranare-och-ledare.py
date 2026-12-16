import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.taktik.1', examples=[
 {'sv': 'Med en klok taktik kunde en liten armé besegra en stor.', 'ja': '{賢|かしこ}い{戦術|せんじゅつ}があれば、{小|ちい}さな{軍隊|ぐんたい}でも{大|おお}きな{軍隊|ぐんたい}を{打|う}ち{負|ま}かすことができました。'},
 {'sv': 'Arméns taktik var att anfalla från två håll.', 'ja': 'その{軍隊|ぐんたい}の{戦術|せんじゅつ}は、{二方向|にほうこう}から{攻撃|こうげき}することでした。'}],
 explanation={'sv': 'Taktik handlar om hur man gör i själva striden: var soldaterna ska stå, när soldaterna på hästar ska anfalla och när man ska vänta. Den stora planen för hela kriget är en annan sak.',
 'ja': '「taktik」は{戦闘|せんとう}そのもののやり{方|かた}、つまり{兵士|へいし}をどこに{置|お}くか、{馬|うま}に{乗|の}った{兵士|へいし}をいつ{突撃|とつげき}させるか、いつ{待|ま}つかということです。{戦争|せんそう}{全体|ぜんたい}の{大|おお}きな{計画|けいかく}は、また{別|べつ}のものです。'})

reading = ('Erik blir ledare', [
 'Leos lag behöver fler vuxna. Tränaren Sara frågar på föräldramötet om någon kan ställa upp. Erik räcker upp handen. Han ska bli ledare tillsammans med Sara. Jonas, som har varit ungdomsledare i många år, blir lagledare.',
 'Alla ledare i föreningen arbetar ideellt. Innan Erik får börja visar han ett utdrag ur belastningsregistret. Det gäller ledare som träffar barn regelbundet. Sedan går han en tränarutbildning hos SISU Idrottsutbildarna, idrottens studieförbund.',
 'Varje vecka skickar Jonas en kallelse i en app. Han tar närvaro på träningarna och ordnar resor till matcherna. Han ser också till att de äldre spelarna har licens, så att de får spela matcher i serien. Inför matchen ska Sara och Erik ta ut laget. – Alla får spela lika mycket, säger Sara. Det viktigaste är att barnen har roligt.',
 'Före matchen har de en kort genomgång av taktiken. Leo är kapten den här gången, för i barnlagen får alla vara kapten någon gång. Under matchen coachar Erik från bänken och peppar barnen när det går dåligt.',
 'Efter matchen säger Leo: – Pappa, du var bra! En dag ska jag spela i landslaget. Erik tänker på att en ledare också är en förebild. Barnen ser hur han pratar med domaren och med det andra laget. – Barnen ser upp till honom som till en sensei, säger Aiko och ler.',
 ], [
 ch('q1', 'detail', 'Vad frågar Sara om på föräldramötet?', ['Om någon kan ställa upp som ledare', 'Om någon kan köpa nya bollar', 'Om föräldrarna vill spela en match', 'Om laget ska byta klubb'],
    'Tränaren Sara frågar på föräldramötet om någon kan ställa upp.', '{誰|だれ}か{手伝|てつだ}ってくれる{人|ひと}がいるか、と{聞|き}いています。'),
 ch('q2', 'cause', 'Varför visar Erik ett utdrag ur belastningsregistret?', ['Han ska vara ledare för barn', 'Han ska resa utomlands', 'Han vill bli medlem i SISU', 'Han har fått en ny lön'],
    'Det gäller ledare som träffar barn regelbundet.', '{定期的|ていきてき}に{子|こ}どもと{接|せっ}する{指導者|しどうしゃ}は{見|み}せることになっているからです。'),
 ch('q3', 'usage', 'Vad betyder det att Sara och Erik ska ta ut laget?', ['De väljer vilka som ska spela', 'De går ut på planen med laget', 'De köper nya tröjor till laget', 'De skickar hem laget'],
    'Inför matchen ska Sara och Erik ta ut laget.', '「ta ut laget」は、{試合|しあい}に{出|で}る{選手|せんしゅ}を{選|えら}ぶという{意味|いみ}です。'),
 tf('q4', 'detail', 'I barnlagen är samma spelare alltid kapten.', False,
    'Leo är kapten den här gången, för i barnlagen får alla vara kapten någon gång.', '{子|こ}どものチームでは、{全員|ぜんいん}がいつかキャプテンになれます。'),
 tf('q5', 'inference', 'Erik tycker att barnen lär sig av hur ledarna gör.', True,
    'Erik tänker på att en ledare också är en förebild. Barnen ser hur han pratar med domaren och med det andra laget.', '{指導者|しどうしゃ}は{子|こ}どもの{手本|てほん}だと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om tränare och ledare som ni har haft eller som ni själva har varit.',
 ['Har du haft en tränare eller ledare som var en förebild för dig? Berätta.', 'Skulle du kunna ställa upp som ledare för ett barnlag? Varför eller varför inte?', 'Tycker du att alla barn ska få spela lika mycket, eller ska de bästa spela mest?', 'Finns det något som liknar senpai och kohai i svenska klubbar?'])
v3(124, 'tranare-och-ledare', 'Tränare och ledare', 'コーチと{指導者|しどうしゃ}',
   'Vad tränare och ledare gör i en svensk idrottsförening: hur föräldrar ställer upp ideellt, vad en lagledare sköter, vilka krav som gäller för den som leder barn och hur man förbereder och coachar ett lag inför en match.',
   'スウェーデンのスポーツクラブでコーチや{指導者|しどうしゃ}が{何|なに}をするかを{学|まな}びます。{保護者|ほごしゃ}がボランティアで{手伝|てつだ}うこと、チームマネージャーの{仕事|しごと}、{子|こ}どもを{指導|しどう}する{人|ひと}に{求|もと}められること、そして{試合|しあい}に{向|む}けてチームを{準備|じゅんび}し、{指導|しどう}するしかたについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'förening', 'fritid'])
