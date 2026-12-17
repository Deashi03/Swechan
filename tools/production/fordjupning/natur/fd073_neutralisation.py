import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.halsbränna.1', defSv='En brännande känsla i bröstet när magsyra kommer upp mot halsen.',
 defJa='{胃酸|いさん}がのどのほうに{上|あ}がってきたときの、{胸|むね}が{焼|や}けるような{感|かん}じ。',
 explanation={'sv': 'Halsbränna är när det bränner bakom bröstbenet, ibland upp i halsen. Det beror på att magsyra kommer upp mot halsen, ofta efter en stor måltid, när man ligger ner eller efter fet mat, kaffe och alkohol. Trots namnet sitter känslan mest i bröstet, inte i halsen. Det finns medicin som hjälper.',
  'ja': '「halsbränna」は{胸骨|きょうこつ}の{後|うし}ろが{焼|や}けるように{感|かん}じることで、ときにはのどまで{上|あ}がってきます。たくさん{食|た}べたあと、{横|よこ}になったとき、{脂|あぶら}っこい{食|た}べ{物|もの}・コーヒー・お{酒|さけ}のあとなどに、{胃酸|いさん}がのどのほうに{上|あ}がってくることが{原因|げんいん}です。{名前|なまえ}に「hals（のど）」とありますが、{感|かん}じるのはおもに{胸|むね}です。{効|き}く{薬|くすり}もあります。'})
fix('s.kalka.2', examples=[
 {'sv': 'Förr kalkade man väggarna i stallet varje vår.', 'ja': '{昔|むかし}は{毎年|まいとし}{春|はる}に、{馬小屋|うまごや}の{壁|かべ}をしっくいで{白|しろ}く{塗|ぬ}っていました。'},
 {'sv': 'Kyrkans vita väggar är kalkade.', 'ja': '{教会|きょうかい}の{白|しろ}い{壁|かべ}は、しっくいで{塗|ぬ}られています。'}])
reading = ('När syra möter bas', [
 'När man blandar en syra och en bas kan de ta ut varandra. Vätejonerna från syran och hydroxidjonerna från basen blir vatten, och kvar i lösningen blir ett salt. Man säger att basen neutraliserar syran. Saltsyra och kaustiksoda ger till exempel vanligt salt, alltså samma salt som vi har i maten.',
 'I skolan gör man ofta försök med detta. Man har en syra i ett glas och tillsätter en bas droppvis. En indikator visar när lösningen har blivit neutral. Då ska man sluta, annars blir lösningen basisk i stället. Under försöket bär man alltid skyddsglasögon, eftersom både syror och baser kan skada ögonen.',
 'Samma sak händer i vardagen. Om man har halsbränna, har magsyra kommit upp mot halsen. Då kan man ta en tuggtablett med en svag bas. Den neutraliserar en del av syran, och det slutar bränna.',
 'Bikarbonat är också en svag bas. Man bakar med det, men man kan även städa med det, eftersom det neutraliserar sura fläckar och dålig lukt.',
 'I naturen gör man sura sjöar och sur jord mindre sura genom att kalka dem. Kalken fungerar som en bas. Även avloppsvatten från fabriker kan vara surt eller basiskt. Därför neutraliserar man det innan det släpps ut, så att fiskar och andra djur inte skadas.'],
 [ch('q1', 'detail', 'Vad blir kvar när en syra och en bas har tagit ut varandra?', ['Vatten och ett salt', 'Bara syra', 'En starkare bas', 'Kalk och luft'],
     'Vätejonerna från syran och hydroxidjonerna från basen blir vatten, och kvar i lösningen blir ett salt.', '{水素|すいそ}イオンと{水酸化物|すいさんかぶつ}イオンが{水|みず}になり、{溶液|ようえき}には{塩|えん}が{残|のこ}ります。'),
  ch('q2', 'inference', 'Varför tillsätter man basen droppvis?', ['För att kunna sluta när lösningen är neutral', 'För att basen är dyr', 'För att lösningen ska bli varm', 'För att indikatorn ska försvinna'],
     'Då ska man sluta, annars blir lösningen basisk i stället.', '{一滴|いってき}ずつ{加|くわ}えれば、{中性|ちゅうせい}になったところで{止|と}められます。{止|と}めないと、{今度|こんど}は{塩基性|えんきせい}になってしまいます。'),
  tf('q3', 'detail', 'Under försöket bär man skyddsglasögon.', True,
     'Under försöket bär man alltid skyddsglasögon, eftersom både syror och baser kan skada ögonen.', '{酸|さん}も{塩基|えんき}も{目|め}を{傷|いた}めるので、{実験|じっけん}では{必|かなら}ず{保護|ほご}メガネをかけます。'),
  ch('q4', 'usage', 'Vilket verb betyder att man gör en sur lösning neutral med en bas?', ['Neutralisera', 'Kalka', 'Salta', 'Tugga'],
     'Man säger att basen neutraliserar syran.', '{塩基|えんき}で{酸|さん}の{性質|せいしつ}を{打|う}ち{消|け}すことを「neutralisera（{中和|ちゅうわ}する）」と{言|い}います。'),
  tf('q5', 'inference', 'En tuggtablett mot halsbränna innehåller en stark syra.', False,
     'Då kan man ta en tuggtablett med en svag bas.', '{胸焼|むねや}けのときは、{弱|よわ}い{塩基|えんき}の{入|はい}ったチュアブル{錠|じょう}を{飲|の}みます。')])
conv = ('Ni pratar om hur man använder neutralisation hemma, i skolan och i naturen.',
 ['Har du gjort försök med syror och baser i skolan? Vad minns du?', 'Vad brukar du göra när du har halsbränna?',
  'Vad använder du bikarbonat till?', 'Varför tror du att man måste rena avloppsvatten innan det släpps ut?'])
fd(73, 'neutralisation', 'Neutralisation', '{中和|ちゅうわ}',
   'Lär dig förklara vad som händer när en syra och en bas tar ut varandra och hur man använder det i skolan, i vardagen och i naturen.',
   '{酸|さん}と{塩基|えんき}が{打|う}ち{消|け}し{合|あ}うときに{何|なに}が{起|お}こるか、そしてそれが{学校|がっこう}や{日常生活|にちじょうせいかつ}、{自然|しぜん}の{中|なか}でどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'syror och baser'])
