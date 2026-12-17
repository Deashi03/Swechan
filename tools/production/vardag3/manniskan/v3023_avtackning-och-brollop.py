import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.hylla-verb.1', explanation={'sv': 'Att hylla någon är att visa stor respekt och glädje för personen, ofta inför många andra. Man hyllar någon som fyller år med tal och sång, men också en idrottare som har vunnit eller någon som har sjungit bra. Ordet är lite högtidligt.', 'ja': '「hylla」は、たいてい{大勢|おおぜい}の{前|まえ}で、その{人|ひと}に{大|おお}きな{敬意|けいい}と{喜|よろこ}びを{示|しめ}すことです。{誕生日|たんじょうび}の{人|ひと}をスピーチや{歌|うた}で{讃|たた}えるほか、{勝|か}ったスポーツ{選手|せんしゅ}や、{上手|じょうず}に{歌|うた}った{人|ひと}を{讃|たた}えるときにも{使|つか}います。{少|すこ}しあらたまった{言葉|ことば}です。'})
fix('s.lyckönskan.1', explanation={'sv': 'En lyckönskan är när man säger eller skriver att man hoppas att någon ska bli lycklig och må bra, till exempel på ett kort till ett brudpar eller till någon som fyller år. Ordet är lite formellt och används oftast i plural: varma lyckönskningar.', 'ja': '「lyckönskan」は、{新郎新婦|しんろうしんぷ}や{誕生日|たんじょうび}の{人|ひと}へのカードなどで、{相手|あいて}が{幸|しあわ}せで{元気|げんき}でいることを{願|ねが}って{言|い}ったり{書|か}いたりすることです。{少|すこ}しかたい{言葉|ことば}で、たいてい「varma lyckönskningar（{心|こころ}からのお{祝|いわ}い）」のように{複数形|ふくすうけい}で{使|つか}います。'})
reading = ('Marias sista dag', [
 'Maria har jobbat på biblioteket i trettio år. Nu ska hon gå i pension, och på fredag har kollegorna en avtackning för henne i personalrummet.',
 'Anna har startat en insamling. Alla som vill ger lite pengar, och för pengarna köper de en fin cykel som Maria har pratat om länge. På kortet skriver alla en lyckönskan: ”Lycka till med livet efter jobbet!”',
 'Chefen håller ett kort tal och hyllar Maria för allt hon har gjort. Efter hyllningen sjunger alla en sång, och Maria blir så glad att hon gråter lite.',
 'Sedan berättar Maria en hemlighet: hon och Per ska gifta sig i juli! De har varit ihop i tjugo år, men nu ska de äntligen få var sin vigselring.',
 'Bröllopsmiddagen blir på deras stamställe, en liten restaurang nära torget. Där har de ätit varje fredag i många år. – Den har varit vår träffpunkt ända sedan vi möttes, säger Maria. Och bröllopstårtan ska Anna baka!'],
 [ch('q1', 'detail', 'Varför har kollegorna en avtackning?', ['Maria ska gå i pension', 'Maria fyller år', 'Maria ska flytta', 'Maria har fått ett nytt jobb'],
     'Nu ska hon gå i pension, och på fredag har kollegorna en avtackning för henne i personalrummet.', 'マリアが{退職|たいしょく}するので、{同僚|どうりょう}たちは{金曜日|きんようび}に{感謝|かんしゃ}の{会|かい}を{開|ひら}きます。'),
  ch('q2', 'usage', 'Vad är insamlingen i texten?', ['Alla ger lite pengar till en present', 'Alla samlar gamla böcker', 'Alla bakar en tårta', 'Alla skriver ett tal'],
     'Alla som vill ger lite pengar, och för pengarna köper de en fin cykel som Maria har pratat om länge.', '「insamling」は、みんなが{少|すこ}しずつお{金|かね}を{出|だ}し{合|あ}うことです。そのお{金|かね}でマリアへの{自転車|じてんしゃ}を{買|か}います。'),
  tf('q3', 'detail', 'Chefen hyllar Maria i ett tal.', True,
     'Chefen håller ett kort tal och hyllar Maria för allt hon har gjort.', '{上司|じょうし}は{短|みじか}いスピーチで、マリアのこれまでの{仕事|しごと}を{讃|たた}えます。'),
  tf('q4', 'inference', 'Maria och Per har nyss träffats.', False,
     'De har varit ihop i tjugo år, men nu ska de äntligen få var sin vigselring.', '{二人|ふたり}は20{年|ねん}も{付|つ}き{合|あ}っているので、{最近|さいきん}{出会|であ}ったわけではありません。'),
  ch('q5', 'inference', 'Varför blir bröllopsmiddagen på den lilla restaurangen?', ['De har ätit där varje fredag i många år', 'Den är billigast i stan', 'Den ligger bredvid biblioteket', 'Anna jobbar där'],
     'Där har de ätit varje fredag i många år.', 'そのレストランは{二人|ふたり}の{行|い}きつけの{店|みせ}で、{何年|なんねん}も{毎週金曜日|まいしゅうきんようび}に{食事|しょくじ}をしてきたからです。')])
conv = ('Ni pratar om att fira och tacka människor.',
 ['Hur brukar man tacka någon som slutar på ett jobb i Japan?', 'Har du varit med på en insamling till en present?', 'Har du ett stamställe? Hur ser det ut?',
  'Vad äter man på en bröllopsmiddag i ditt land?'])
v3(23, 'avtackning-och-brollop', 'Avtackning och bröllop', '{送別|そうべつ}の{会|かい}と{結婚式|けっこんしき}',
   'Lär dig prata om att tacka och hylla någon som slutar på jobbet, och om att planera ett bröllop på ett ställe som betyder mycket.',
   '{仕事|しごと}を{辞|や}める{人|ひと}に{感謝|かんしゃ}して{讃|たた}えることや、{思|おも}い{出|で}の{場所|ばしょ}で{結婚式|けっこんしき}を{計画|けいかく}することについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['högtider', 'arbete', 'bröllop'])
