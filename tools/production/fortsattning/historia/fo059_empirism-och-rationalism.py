import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.medfödd.1', examples=[{'sv': 'Barnet har en medfödd sjukdom i hjärtat.', 'ja': 'その{子|こ}は{生|う}まれつき{心臓|しんぞう}に{病気|びょうき}があります。'},
    {'sv': 'Många tänkare på 1700-talet menade att alla människor har medfödda rättigheter.', 'ja': '18{世紀|せいき}の{多|おお}くの{思想家|しそうか}は、すべての{人間|にんげん}には{生|う}まれながらの{権利|けんり}があると{考|かんが}えました。'},
    {'sv': 'Hon har en medfödd känsla för musik.', 'ja': '{彼女|かのじょ}には{生|う}まれつきの{音楽|おんがく}のセンスがあります。'}],
    explanation={'sv': 'Medfödd betyder att man har något från början av livet, inte att man har lärt sig det eller fått det senare. Man talar om en medfödd sjukdom eller en medfödd förmåga. På 1700-talet talade man om medfödda rättigheter: rättigheter som ingen kung kan ge eller ta bort.',
    'ja': '「medfödd」は、{後|あと}から{学|まな}んだり{得|え}たりしたのではなく、{生|う}まれたときから{持|も}っているという{意味|いみ}です。「en medfödd sjukdom（{先天性|せんてんせい}の{病気|びょうき}）」「en medfödd förmåga（{生|う}まれつきの{能力|のうりょく}）」のように{使|つか}います。18{世紀|せいき}には「medfödda rättigheter（{生|う}まれながらの{権利|けんり}）」、つまり{王|おう}でも{与|あた}えたり{奪|うば}ったりできない{権利|けんり}について{語|かた}られました。'})
fix('s.tabula-rasa.1', examples=[{'sv': 'Locke menade att barnet föds som en tabula rasa.', 'ja': 'ロックは、{子|こ}どもはタブラ・ラサ（{白紙|はくし}）の{状態|じょうたい}で{生|う}まれると{考|かんが}えました。'},
    {'sv': 'Den nya chefen ville göra tabula rasa och börja om från början.', 'ja': '{新|あたら}しい{上司|じょうし}は、すべてを{白紙|はくし}に{戻|もど}して{最初|さいしょ}からやり{直|なお}したいと{思|おも}っていました。'}])
fix('s.skeptiker.1', explanation={'sv': 'En skeptiker tvivlar och vill ha bevis innan hon eller han tror på något. I vardagen är det ofta positivt att vara lite skeptiker, till exempel mot reklam. Inom filosofin är en skeptiker den som menar att vi inte kan veta något säkert.',
    'ja': '「skeptiker」は{疑|うたが}い{深|ぶか}く、{信|しん}じる{前|まえ}に{証拠|しょうこ}を{求|もと}める{人|ひと}です。{日常|にちじょう}では、{広告|こうこく}に{対|たい}してなど、{少|すこ}し{疑|うたが}い{深|ぶか}いのはよいこととされることが{多|おお}いです。{哲学|てつがく}では、{確|たし}かに{知|し}ることはできないと{考|かんが}える{人|ひと}（{懐疑論者|かいぎろんしゃ}）を{指|さ}します。'})

reading = ('Varifrån kommer kunskapen?', [
 'Under 1600- och 1700-talet diskuterade filosofer i Europa en stor fråga: Varifrån kommer vårt vetande? Två riktningar i tänkandet stod mot varandra, empirismen och rationalismen.',
 'Empirismen säger att all kunskap kommer från erfarenhet, alltså från det vi ser, hör och känner. En empirist litar mest på sina iakttagelser. Den engelske filosofen John Locke menade att barnet föds som en tabula rasa, ett tomt blad. Han trodde inte på medfödda idéer: allt skrivs på bladet senare, genom erfarenhet.',
 'Rationalismen säger i stället att förnuftet ger mer säker kunskap än sinnena. En rationalist pekar gärna på matematiken. Att en triangel har tre hörn vet vi genom att tänka, inte genom att mäta. Descartes, en av de viktigaste rationalisterna, menade att vissa idéer är medfödda, till exempel idéer i matematiken.',
 'Båda riktningarna fick svåra frågor från skeptikerna. En skeptiker tror inte på något förrän det finns goda skäl. Skeptikerna frågade: Hur vet vi att sinnena inte lurar oss? Och hur vet vi att förnuftet inte gör fel? Redan i det gamla Grekland fanns det filosofer som tvivlade på att människan kan veta något säkert alls.',
 'Skeptikernas frågor kan låta negativa, men de är nyttiga. En viss misstro mot det man läser på nätet är klok. Den som aldrig tvivlar på något tror lätt på sådant som inte är sant.',
 ], [
 ch('q1', 'detail', 'Vad säger empirismen?', ['All kunskap kommer från erfarenhet', 'Förnuftet ger mer säker kunskap', 'Vi kan aldrig veta något', 'Alla idéer är medfödda'],
    'Empirismen säger att all kunskap kommer från erfarenhet, alltså från det vi ser, hör och känner.',
    '{経験論|けいけんろん}は、すべての{知識|ちしき}は{経験|けいけん}から{来|く}ると{考|かんが}えます。'),
 ch('q2', 'usage', 'Vad menade Locke med att barnet föds som en tabula rasa?', ['Att barnet föds utan kunskap', 'Att barnet föds med många idéer', 'Att barnet inte kan lära sig', 'Att barnet tänker som en vuxen'],
    'Den engelske filosofen John Locke menade att barnet föds som en tabula rasa, ett tomt blad.',
    '「タブラ・ラサ」とは{白紙|はくし}のことで、{子|こ}どもは{知識|ちしき}のない{状態|じょうたい}で{生|う}まれるという{意味|いみ}です。'),
 tf('q3', 'detail', 'Descartes trodde inte på medfödda idéer.', False,
    'Descartes, en av de viktigaste rationalisterna, menade att vissa idéer är medfödda, till exempel idéer i matematiken.',
    'デカルトは、{数学|すうがく}の{考|かんが}えのように、{生|う}まれつきの{観念|かんねん}もあると{考|かんが}えました。'),
 ch('q4', 'inference', 'Varför pekar en rationalist gärna på matematiken?', ['Där får man kunskap genom att tänka', 'Den bygger på sinnesintryck', 'Den är lätt', 'Den kommer från England'],
    'Att en triangel har tre hörn vet vi genom att tänka, inte genom att mäta.',
    '{数学|すうがく}では、{測|はか}ることではなく{考|かんが}えることで{知|し}ることができるからです。'),
 tf('q5', 'inference', 'Enligt texten kan lite misstro mot det man läser på nätet vara bra.', True,
    'En viss misstro mot det man läser på nätet är klok.',
    'ネットで{読|よ}むものを{少|すこ}し{疑|うたが}うことは{賢|かしこ}いことです。'),
 ])
conv = ('Ni diskuterar varifrån vi får vår kunskap.',
 ['Tror du att människan föds med några idéer?', 'Är du mest empirist eller rationalist i vardagen?',
  'När är det klokt att vara skeptiker?', 'Vad tvivlar du på när du läser nyheter på nätet?'])
fo(59, 'empirism-och-rationalism', 'Empirism och rationalism', '{経験論|けいけんろん}と{合理論|ごうりろん}',
   'Lär dig förklara de två stora svaren på frågan varifrån kunskap kommer, och varför skeptikernas frågor fortfarande är viktiga.',
   '{知識|ちしき}はどこから{来|く}るのかという{問|と}いへの{二|ふた}つの{大|おお}きな{答|こた}えと、{懐疑論者|かいぎろんしゃ}の{問|と}いがなぜ{今|いま}も{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['filosofi', 'kunskapsteori'])
