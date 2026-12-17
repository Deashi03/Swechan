import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.lägga-alla-ägg-i-samma-korg.1', examples=[
 {'sv': 'Spara inte alla pengar på samma ställe – lägg inte alla ägg i samma korg.', 'ja': 'お{金|かね}を{全部|ぜんぶ}{一|ひと}つの{所|ところ}に{預|あず}けてはいけません。すべてを{一|ひと}つにかけないように。'},
 {'sv': 'Lägg inte alla ägg i samma korg när du söker jobb.', 'ja': '{仕事|しごと}を{探|さが}すときは、{一|ひと}つのことにすべてをかけないようにしましょう。'}],
 defSv='Riskera allt på en enda sak, så att man förlorar allt om det går dåligt.',
 explanation={'sv': 'Uttrycket betyder att man riskerar allt på en enda sak. Om korgen tappas går alla ägg sönder på en gång. Man använder det om pengar, men också om jobb, utbildning eller planer. Det finns ett liknande uttryck på japanska.',
              'ja': 'この{表現|ひょうげん}は、すべてを{一|ひと}つのことにかけることを{表|あらわ}します。かごを{落|お}とせば、{卵|たまご}は{全部|ぜんぶ}{一度|いちど}に{割|わ}れてしまいます。お{金|かね}のほか、{仕事|しごと}、{教育|きょういく}、{計画|けいかく}などにも{使|つか}います。{日本語|にほんご}にも{同|おな}じような{言|い}い{方|かた}があります。'})
fix('s.ha-is-i-magen.1', explanation={
 'sv': 'Att ha is i magen betyder att man håller sig lugn och väntar på rätt tillfälle, i stället för att stressa eller göra något för snabbt. Man säger det ofta om sport, affärer eller svåra beslut. Bilden är att man är kall och lugn inuti, som om man hade is i magen.',
 'ja': '「ha is i magen（おなかに{氷|こおり}がある）」は、あせったり{急|いそ}ぎすぎたりせず、{落|お}ち{着|つ}いてよい{機会|きかい}を{待|ま}つことです。スポーツ・ビジネス・{難|むずか}しい{決定|けってい}についてよく{使|つか}います。おなかに{氷|こおり}があるかのように、{心|こころ}の{中|なか}が{冷|つめ}たく{落|お}ち{着|つ}いているというイメージです。'})
fix('s.ingen-ko-på-isen.1', explanation={
 'sv': 'Uttrycket kommer från bondesamhället: en ko som gick ut på isen kunde gå igenom isen och dö, och då var det verkligen bråttom. Man säger ofta ”det är ingen ko på isen” för att lugna någon.',
 'ja': 'この{表現|ひょうげん}は{農業|のうぎょう}{社会|しゃかい}から{来|き}ています。{牛|うし}が{氷|こおり}の{上|うえ}に{出|で}ると、{氷|こおり}が{割|わ}れて{死|し}んでしまうことがあり、そのときは{本当|ほんとう}に{急|いそ}ぐ{必要|ひつよう}がありました。{人|ひと}を{安心|あんしん}させるために、よく「det är ingen ko på isen」と{言|い}います。'})
fix('s.glida-in-på-en-räkmacka.1', defSv='Få ett bra jobb eller få det bra utan att ha behövt arbeta hårt för det.')
fix('s.sitta-med-skägget-i-brevlådan.1', examples=[
 {'sv': 'Jag sitter med skägget i brevlådan, eftersom jag har lovat att hjälpa två vänner samma dag.', 'ja': '{同|おな}じ{日|ひ}に{二人|ふたり}の{友|とも}だちを{手伝|てつだ}うと{約束|やくそく}してしまったので、{困|こま}っています。'},
 {'sv': 'Vi sitter med skägget i brevlådan om tåget inte går.', 'ja': '{電車|でんしゃ}が{動|うご}かなかったら、{私|わたし}たちはお{手上|てあ}げです。'}],
 explanation={
 'sv': 'Bilden är en man som har tittat ut genom brevlådan i dörren och fastnat: han sitter med skägget i brevlådan och kommer inte ut. Man använder uttrycket när man har hamnat i problem, ofta på grund av något man själv har gjort.',
 'ja': 'ドアの{郵便受|ゆうびんう}けから{外|そと}をのぞいた{男|おとこ}が、ひげをはさまれて{動|うご}けなくなる{様子|ようす}をたとえています。たいてい{自分|じぶん}のしたことが{原因|げんいん}で、{困|こま}った{状況|じょうきょう}になったときに{使|つか}います。'})
fix('s.ha-tummen-mitt-i-handen.1', examples=[
 {'sv': 'Jag har tummen mitt i handen, så min syster får sätta upp hyllan.', 'ja': '{私|わたし}は{不器用|ぶきよう}なので、{棚|たな}は{姉|あね}に{取|と}り{付|つ}けてもらいます。'},
 {'sv': 'Han hade tummen mitt i handen som ung, men nu bygger han hus.', 'ja': '{彼|かれ}は{若|わか}いころは{不器用|ぶきよう}でしたが、{今|いま}は{家|いえ}を{建|た}てています。'}],
 explanation={
 'sv': 'Om tummen satt mitt i handen skulle det vara svårt att hålla i en kniv eller en sax. Uttrycket är vanligt när man skämtar om sig själv.',
 'ja': 'もし{親指|おやゆび}が{手|て}のひらの{真|ま}ん{中|なか}にあったら、ナイフやはさみを{持|も}つのは{難|むずか}しいでしょう。{自分|じぶん}のことを{冗談|じょうだん}めかして{言|い}うときによく{使|つか}います。'})
reading = ('Yukis första vecka', [
 'Yuki har fått sitt första jobb i Sverige, på ett litet företag i Göteborg. Kvällen före första dagen är hon nervös: hon har fjärilar i magen. Hennes svenska kollegor använder många idiom, och Yuki skriver upp dem i en bok.',
 'Redan första dagen går en dator sönder. Yuki blir stressad, men chefen Lars säger: – Ingen ko på isen. Vi har en till. Lars brukar ha is i magen. Han blir nästan aldrig stressad.',
 'Företaget säljer till en enda stor kund. – Det är farligt att lägga alla ägg i samma korg, säger Lars. Om kunden försvinner kommer vi att sitta med skägget i brevlådan. Därför letar de efter fler kunder.',
 'En säljare från ett annat företag kommer på besök. Han lovar guld och gröna skogar, men han svarar aldrig rakt på frågorna om priset. – Han går som katten kring het gröt, säger Lars efteråt. Till slut ber Lars honom att lägga korten på bordet.',
 'På fredagen ska Yuki sätta upp en hylla på kontoret, men det går inte bra. – Jag har tummen mitt i handen, skrattar hon. Lars berättar om en man som fick ett fint jobb bara för att hans pappa kände chefen. – Han gled in på en räkmacka, säger Lars.'],
 [ch('q1', 'detail', 'Hur känner sig Yuki kvällen före första dagen?', ['Nervös och glad', 'Arg', 'Trött', 'Ledsen'],
     'Kvällen före första dagen är hon nervös: hon har fjärilar i magen.', '{初日|しょにち}の{前|まえ}の{晩|ばん}、ユキはどきどきしています。'),
  ch('q2', 'usage', 'Vad menar Lars med ”Ingen ko på isen”?', ['Att det inte är någon fara', 'Att det är bråttom', 'Att de behöver en ny chef', 'Att det är kallt ute'],
     'Ingen ko på isen. Vi har en till.', 'もう{一台|いちだい}あるので{心配|しんぱい}ない、という{意味|いみ}です。'),
  tf('q3', 'inference', 'Företaget har många stora kunder.', False,
     'Företaget säljer till en enda stor kund.', 'その{会社|かいしゃ}の{大|おお}きな{客|きゃく}は{一社|いっしゃ}だけです。'),
  ch('q4', 'usage', 'Vad gör säljaren när han går som katten kring het gröt?', ['Han svarar inte rakt på frågorna', 'Han säger allt öppet', 'Han går hem', 'Han äter gröt'],
     'Han lovar guld och gröna skogar, men han svarar aldrig rakt på frågorna om priset.', '{販売員|はんばいいん}は{夢|ゆめ}のようなことを{約束|やくそく}しますが、{値段|ねだん}についての{質問|しつもん}にははっきり{答|こた}えません。'),
  tf('q5', 'detail', 'Yuki är bra på att sätta upp hyllor.', False,
     '– Jag har tummen mitt i handen, skrattar hon.', 'ユキは{自分|じぶん}が{不器用|ぶきよう}だと{言|い}って{笑|わら}います。')])
conv = ('Ni pratar om svenska och japanska idiom.',
 ['Vilket av idiomen i texten tycker du är roligast? Varför?', 'Finns det ett japanskt idiom som liknar ”lägga alla ägg i samma korg”?',
  'När hade du senast fjärilar i magen?', 'Har du någon gång suttit med skägget i brevlådan? Berätta.'])
gk(219, 'idiom-i-vardagen', 'Idiom i vardagen', '{日常|にちじょう}の{慣用句|かんようく}',
   'Lär dig vanliga svenska idiom med tydliga bilder och hur man använder dem om känslor, risker och ärlighet i vardagen och på jobbet.',
   'わかりやすいイメージを{持|も}つスウェーデン{語|ご}の{慣用句|かんようく}を{学|まな}び、{日常|にちじょう}や{職場|しょくば}で{気持|きも}ち、リスク、{正直|しょうじき}さについて{話|はな}すときの{使|つか}い{方|かた}がわかるようになります。',
   'B2', reading, conv, tags=['språk', 'idiom'])
