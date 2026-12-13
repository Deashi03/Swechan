import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.fritidspedagog.1', explanation={
    'sv': 'En fritidspedagog arbetar med barnen på fritidshemmet före och efter skolan, men hjälper ofta också till på lektionerna. I dag heter utbildningen och yrket officiellt lärare i fritidshem, men många använder fortfarande det gamla ordet fritidspedagog. Barnen säger ofta bara fröken.',
    'ja': '「fritidspedagog」は、{授業|じゅぎょう}の{前|まえ}と{後|あと}に{学童保育|がくどうほいく}で{子|こ}どもたちと{過|す}ごす{職員|しょくいん}で、{授業|じゅぎょう}を{手伝|てつだ}うこともよくあります。{現在|げんざい}、{正式|せいしき}な{職名|しょくめい}は「lärare i fritidshem（{学童保育|がくどうほいく}の{教員|きょういん}）」ですが、{今|いま}でも{多|おお}くの{人|ひと}が{古|ふる}い{言葉|ことば}「fritidspedagog」を{使|つか}います。{子|こ}どもたちはよく「fröken（{先生|せんせい}）」とだけ{呼|よ}びます。'})
fix('s.prov.1', usageNote={
    'sv': 'Prov kan också betyda en liten mängd av något som man vill kontrollera, till exempel ett blodprov.',
    'ja': '「prov」は、{血液|けつえき}{検査|けんさ}（blodprov）のように、{確|たし}かめるための{少量|しょうりょう}のサンプルという{意味|いみ}もあります。'})
reading = ('Lärarnas arbete och elevernas betyg', [
 'Lärarna på en svensk skola arbetar ofta i ett arbetslag, en grupp lärare som har samma elever eller samma årskurs. Arbetslaget träffas varje vecka för att planera och prata om eleverna. Det sker ofta i lärarrummet, där lärarna också äter och tar paus. Eleverna får oftast inte gå in i lärarrummet.',
 'Några gånger per läsår har skolan studiedag. Då är eleverna lediga, medan lärarna planerar eller går på kurser. I skolan arbetar också andra vuxna. En elevassistent hjälper elever som behöver extra stöd, och en fritidspedagog arbetar med de yngre barnen före och efter lektionerna. På förskolan är det en förskollärare som har ansvar för barnens lärande.',
 'En viktig del av lärarens arbete är bedömning. Läraren tittar på elevernas arbete under hela terminen, till exempel på texter, muntliga uppgifter och prov. Ett prov visar vad eleven kan vid ett visst tillfälle, men det är inte det enda som räknas.',
 'Den som var sjuk vid ett prov, eller inte klarade det, kan få göra ett omprov. Det liknar det första provet men har ofta andra frågor.',
 'I Sverige får eleverna betyg från årskurs 6. Betygen är bokstäver från A till F. A är det högsta betyget, E är det lägsta godkända, och F betyder att eleven inte har nått målen. I Japan är det i stället vanligt med siffror.'],
 [ch('q1', 'detail', 'Vad gör lärarna på en studiedag?', ['De planerar eller går på kurser', 'De har prov med eleverna', 'De har föräldramöte', 'De är lediga'],
     'Då är eleverna lediga, medan lärarna planerar eller går på kurser.', '{研修日|けんしゅうび}には{生徒|せいと}は{休|やす}みで、{先生|せんせい}たちは{計画|けいかく}を{立|た}てたり{研修|けんしゅう}を{受|う}けたりします。'),
  tf('q2', 'detail', 'E är det lägsta godkända betyget.', True,
     'A är det högsta betyget, E är det lägsta godkända, och F betyder att eleven inte har nått målen.', 'Eは{合格|ごうかく}の{中|なか}でいちばん{低|ひく}い{成績|せいせき}です。'),
  ch('q3', 'usage', 'Vilket ord passar? Ett nytt prov för den som var sjuk första gången kallas ett …', ['omprov', 'arbetslag', 'lärarrum', 'betyg'],
     'Den som var sjuk vid ett prov, eller inte klarade det, kan få göra ett omprov.', '{最初|さいしょ}のテストを{休|やす}んだ{人|ひと}のための、もう{一度|いちど}のテストは「omprov（{追試|ついし}）」です。'),
  tf('q4', 'inference', 'Enligt texten räknas bara proven när läraren sätter betyg.', False,
     'Ett prov visar vad eleven kan vid ett visst tillfälle, men det är inte det enda som räknas.', 'テストはある{時点|じてん}の{力|ちから}を{示|しめ}すだけで、{評価|ひょうか}されるのはテストだけではありません。'),
  ch('q5', 'inference', 'Vem kan hjälpa en elev som behöver extra stöd?', ['En elevassistent', 'En förskollärare', 'En elev i en annan klass', 'Ingen, eftersom det är studiedag'],
     'En elevassistent hjälper elever som behöver extra stöd, och en fritidspedagog arbetar med de yngre barnen före och efter lektionerna.', '{特別|とくべつ}な{支援|しえん}が{必要|ひつよう}な{生徒|せいと}は、{学習支援員|がくしゅうしえんいん}が{手伝|てつだ}います。')])
conv = ('Ni pratar om prov och betyg i Sverige och i Japan.',
 ['Vad tycker du om att betygen är bokstäver i stället för siffror?', 'Är det rättvist att man kan göra omprov? Varför eller varför inte?',
  'Hade lärarna på din skola ett eget rum? Fick eleverna gå in där?', 'Vad är viktigast för en bra bedömning, tycker du?'])
fo(71, 'lararnas-arbete-och-elevernas-betyg', 'Lärarnas arbete och elevernas betyg', '{教員|きょういん}の{仕事|しごと}と{生徒|せいと}の{成績|せいせき}',
   'Lär dig förstå hur lärare samarbetar på en svensk skola och hur de bedömer eleverna och sätter betyg.',
   'スウェーデンの{学校|がっこう}で{先生|せんせい}たちがどのように{協力|きょうりょく}し、{生徒|せいと}を{評価|ひょうか}して{成績|せいせき}をつけるかを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['skola', 'utbildning', 'betyg'])
