import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.förbundsstat.1', explanation={
 'sv': 'I en förbundsstat delas makten mellan staten för hela landet och de olika delarna. Delarna har ofta egna lagar om till exempel skola och polis, men landet har ett gemensamt försvar och samma pengar. USA, Tyskland och Schweiz är förbundsstater. Sverige är inte en förbundsstat.',
 'ja': '{連邦国家|れんぽうこっか}では、{権力|けんりょく}が{国全体|くにぜんたい}の{政府|せいふ}とそれぞれの{地域|ちいき}に{分|わ}けられています。{地域|ちいき}は{学校|がっこう}や{警察|けいさつ}などについて{独自|どくじ}の{法律|ほうりつ}を{持|も}つことが{多|おお}いですが、{防衛|ぼうえい}や{通貨|つうか}は{国|くに}で{共通|きょうつう}です。アメリカ、ドイツ、スイスは{連邦国家|れんぽうこっか}です。スウェーデンは{連邦国家|れんぽうこっか}ではありません。'})
fix('s.barnbidrag.1', usageNote={
 'sv': 'Barnbidrag är lika mycket för alla barn. Det beror inte på hur stor lön föräldrarna har.',
 'ja': '「barnbidrag」はどの{子|こ}どもにも{同|おな}じ{金額|きんがく}です。{親|おや}の{給料|きゅうりょう}によって{変|か}わることはありません。'},
 synonyms=[
 {'senseId': 's.veckopeng.1', 'relation': 'related', 'noteSv': 'Barnbidrag får familjen från staten. Veckopeng är pengar som barnet själv får av sina föräldrar varje vecka.', 'noteJa': '「barnbidrag」は{家族|かぞく}が{国|くに}から{受|う}け{取|と}るお{金|かね}です。「veckopeng」は、{子|こ}ども{自身|じしん}が{毎週|まいしゅう}{親|おや}からもらうお{金|かね}です。'},
 {'senseId': 's.föräldrapenning.1', 'relation': 'related', 'noteSv': 'Barnbidrag är lika mycket för alla barn. Föräldrapenning beror på lönen och betalas bara när man är hemma med barnet.', 'noteJa': '「barnbidrag」はどの{子|こ}どもにも{同|おな}じ{金額|きんがく}ですが、「föräldrapenning」は{給料|きゅうりょう}によって{決|き}まり、{子|こ}どもと{家|いえ}にいるときだけ{支払|しはら}われます。'}])
reading = ('Revolutioner som förändrade samhället', [
 'På 1700-talet styrde Storbritannien tretton områden längs Nordamerikas östkust. Människorna där fick betala skatt, men de fick inte vara med och bestämma. År 1775 började ett krig, och den 4 juli 1776 förklarade områdena att de var fria. De vann kriget och bildade ett nytt land, USA. Landet blev en förbundsstat med tretton delstater, och år 1789 blev George Washington landets första president.',
 'Samma år började en revolution i Frankrike. Där var samhället delat i tre stånd: prästerna, adeln och alla andra. Prästerna och adeln betalade nästan ingen skatt, medan bönderna och arbetarna fick betala mest. Nu krävde folket att alla människor skulle ha samma rättigheter.',
 'Under 1800-talet kom en annan sorts revolution. I England och sedan i resten av Europa byggde man fabriker, och många människor flyttade från landet till städerna för att få arbete. Städerna växte så snabbt att det blev stor bostadsbrist. Hela familjer kunde bo i ett enda litet rum.',
 'Det var smutsigt och trångt, och sjukdomar spreds snabbt. Läkarna förstod så småningom att dålig hygien och smutsigt vatten gjorde människor sjuka. Därför byggde städerna vattenledningar och avlopp. Det var en av de viktigaste orsakerna till att människor började leva längre.',
 'På 1900-talet byggde Sverige upp ett välfärdssamhälle, där staten hjälper alla medborgare. Från 1948 fick alla familjer barnbidrag för sina barn, oavsett om de var rika eller fattiga. Samtidigt byggde man många nya bostäder för att få bort bostadsbristen.',
 ], [
  ch('q1', 'detail', 'Hur många delstater hade USA i början?', ['Tretton', 'Tre', 'Femtio', 'Fyra'],
     'Landet blev en förbundsstat med tretton delstater, och år 1789 blev George Washington landets första president.', 'アメリカは13の{州|しゅう}からなる{連邦国家|れんぽうこっか}になり、1789{年|ねん}にジョージ・ワシントンが{最初|さいしょ}の{大統領|だいとうりょう}になりました。'),
  tf('q2', 'detail', 'I Frankrike betalade adeln mest skatt.', False,
     'Prästerna och adeln betalade nästan ingen skatt, medan bönderna och arbetarna fick betala mest.', '{聖職者|せいしょくしゃ}と{貴族|きぞく}はほとんど{税|ぜい}を{払|はら}わず、{農民|のうみん}や{労働者|ろうどうしゃ}がいちばん{多|おお}く{払|はら}いました。'),
  ch('q3', 'inference', 'Varför blev det bostadsbrist i städerna under 1800-talet?', ['Många flyttade dit för att arbeta i fabrikerna', 'Husen var för stora', 'Folk flyttade ut på landet', 'Staten byggde för många fabriker på landet'],
     'I England och sedan i resten av Europa byggde man fabriker, och många människor flyttade från landet till städerna för att få arbete.', '{工場|こうじょう}が{建|た}てられ、{多|おお}くの{人|ひと}が{仕事|しごと}を{求|もと}めて{田舎|いなか}から{都市|とし}へ{移|うつ}りました。'),
  ch('q4', 'usage', 'Vilket ord passar? Rör som för rent vatten till husen kallas …', ['vattenledningar', 'fabriker', 'delstater', 'stånd'],
     'Därför byggde städerna vattenledningar och avlopp.', 'そのため、{都市|とし}は{水道管|すいどうかん}と{下水道|げすいどう}を{造|つく}りました。'),
  tf('q5', 'inference', 'Bara fattiga familjer fick barnbidrag i Sverige.', False,
     'Från 1948 fick alla familjer barnbidrag för sina barn, oavsett om de var rika eller fattiga.', '1948{年|ねん}から、{豊|ゆた}かな{家庭|かてい}も{貧|まず}しい{家庭|かてい}も、すべての{家庭|かてい}が{児童手当|じどうてあて}を{受|う}け{取|と}るようになりました。'),
 ])
conv = ('Ni pratar om stora förändringar i historien och i dag.',
 ['Vilken av förändringarna i texten tror du var viktigast? Varför?', 'Finns det bostadsbrist där du bor? Vad gör man åt den?',
  'Har ditt land en president, en kung eller en kejsare? Vad gör den personen?', 'Vilken hjälp får familjer med barn i ditt land?'])
fd(31, 'fran-revolution-till-valfard', 'Från revolution till välfärd', '{革命|かくめい}から{福祉|ふくし}へ',
   'Lär dig berätta om några stora förändringar från 1700-talet till 1900-talet: hur nya stater bildades, hur städerna växte och hur samhället började ta hand om alla medborgare.',
   '1700{年代|ねんだい}から1900{年代|ねんだい}までの{大|おお}きな{変化|へんか}について{話|はな}せるようになります。{新|あたら}しい{国家|こっか}がどのように{生|う}まれ、{都市|とし}がどう{大|おお}きくなり、{社会|しゃかい}がどのようにすべての{市民|しみん}を{支|ささ}えるようになったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'revolution', 'samhälle'])
