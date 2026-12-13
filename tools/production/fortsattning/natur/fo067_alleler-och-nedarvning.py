import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kön.1', explanation={
 'sv': 'Kön handlar om att vara hona eller hane, kvinna eller man. Hos däggdjur bestäms könet av generna, men hos vissa djur som lägger ägg bestäms det av temperaturen i boet. Blanda inte ihop ordet med kön, bestämd form av kö.',
 'ja': '「kön」は、メスかオスか、{女性|じょせい}か{男性|だんせい}かということです。{哺乳類|ほにゅうるい}では{性別|せいべつ}は{遺伝子|いでんし}で{決|き}まりますが、{卵|たまご}を{産|う}む{動物|どうぶつ}の{中|なか}には、{巣|す}の{温度|おんど}で{決|き}まるものもいます。「kö（{列|れつ}）」の{既知形|きちけい}の「kön」と{混同|こんどう}しないようにしましょう。'})
fix('s.ärva.2', examples=[{'sv': 'Barnet har ärvt sin mammas bruna ögon.', 'ja': 'その{子|こ}はお{母|かあ}さんの{茶色|ちゃいろ}い{目|め}を{受|う}け{継|つ}いでいます。'}])
fix('s.allel.1', defSv='En av flera olika former av samma gen, till exempel en form för blå och en för bruna ögon.',
 examples=[{'sv': 'Barnet fick en allel från varje förälder.', 'ja': '{子|こ}どもは、{両親|りょうしん}から{対立遺伝子|たいりついでんし}を1つずつ{受|う}け{取|と}りました。'},
  {'sv': 'Allelerna för blå och bruna ögon är olika former av samma gen.', 'ja': '{青|あお}い{目|め}と{茶色|ちゃいろ}の{目|め}の{対立遺伝子|たいりついでんし}は、{同|おな}じ{遺伝子|いでんし}の{違|ちが}う{型|かた}です。'}],
 explanation={
 'sv': 'Varje gen finns två gånger i cellen, en från mamma och en från pappa. Om de två är olika former av genen säger man att de är olika alleler. Genen för blodgrupp har till exempel tre vanliga alleler: A, B och 0.',
 'ja': '{遺伝子|いでんし}はどれも{細胞|さいぼう}の{中|なか}に2つずつあり、1つは{母親|ははおや}から、もう1つは{父親|ちちおや}から{来|き}ます。その2つが{違|ちが}う{型|かた}のとき、それぞれを{対立遺伝子|たいりついでんし}と{言|い}います。たとえば{血液型|けつえきがた}の{遺伝子|いでんし}には、A、B、0という3つのよくある{対立遺伝子|たいりついでんし}があります。'})
fix('s.dominant.2', defSv='Om en allel: som syns hos barnet även om barnet bara har fått den från en av föräldrarna.',
 examples=[{'sv': 'Hos ärtor är allelen för gula ärtor dominant över allelen för gröna.', 'ja': 'エンドウでは、{黄色|きいろ}い{豆|まめ}の{対立遺伝子|たいりついでんし}が{緑|みどり}の{豆|まめ}の{対立遺伝子|たいりついでんし}に{対|たい}して{顕性|けんせい}です。'},
  {'sv': 'Allelen för blodgrupp A är dominant över allelen för 0.', 'ja': '{血液型|けつえきがた}Aの{対立遺伝子|たいりついでんし}は、0の{対立遺伝子|たいりついでんし}に{対|たい}して{顕性|けんせい}です。'}],
 explanation={
 'sv': 'En dominant allel bestämmer hur egenskapen blir, även om den andra allelen i paret är en annan. Om en ärtväxt har en allel för gula och en för gröna ärtor, blir ärtorna gula. Dominant betyder inte att allelen är bättre eller vanligare, bara att den syns.',
 'ja': '{顕性|けんせい}（{優性|ゆうせい}）の{対立遺伝子|たいりついでんし}は、ペアのもう{片方|かたほう}が{違|ちが}っていても、{性質|せいしつ}の{現|あらわ}れ{方|かた}を{決|き}めます。エンドウが{黄色|きいろ}い{豆|まめ}の{対立遺伝子|たいりついでんし}と{緑|みどり}の{豆|まめ}の{対立遺伝子|たいりついでんし}を1つずつ{持|も}っていると、{豆|まめ}は{黄色|きいろ}になります。「dominant」は、{優|すぐ}れているとか{多|おお}いという{意味|いみ}ではなく、{表|おもて}に{現|あらわ}れるという{意味|いみ}です。'})
fix('s.homozygot.1', explanation={
 'sv': 'Homozygot betyder att båda allelerna i ett par är likadana, till exempel två alleler för vita blommor. En homozygot växt ger samma allel till alla nya växter som kommer från den. Ordet används mest i biologi och forskning.',
 'ja': '「homozygot」は、ペアの2つの{対立遺伝子|たいりついでんし}が{同|おな}じであることです。たとえば{白|しろ}い{花|はな}の{対立遺伝子|たいりついでんし}を2つ{持|も}っている{場合|ばあい}です。ホモ{接合|せつごう}の{植物|しょくぶつ}は、そこから{生|う}まれるすべての{植物|しょくぶつ}に{同|おな}じ{対立遺伝子|たいりついでんし}を{渡|わた}します。おもに{生物学|せいぶつがく}や{研究|けんきゅう}で{使|つか}う{言葉|ことば}です。'})
reading = ('Hur egenskaper går i arv', [
 'Människan har 46 kromosomer i nästan varje cell, och de finns i 23 par. I varje par kommer den ena kromosomen från mamma och den andra från pappa. På kromosomerna sitter generna.',
 'Ett av paren är könskromosomerna, som kallas X och Y. De bestämmer barnets biologiska kön. De flesta kvinnor har två X, och de flesta män har ett X och ett Y.',
 'Varje gen finns alltså två gånger, en gång på varje kromosom i paret. De två kan vara olika former av samma gen, och de kallas då alleler. En dominant allel syns även om barnet bara har ärvt den från en av föräldrarna. En recessiv allel syns bara om barnet har två likadana alleler. Då säger man att barnet är homozygot.',
 'Ett exempel är rött hår, som beror på en recessiv allel. Två föräldrar med brunt hår kan få ett barn med rött hår. Det händer om båda har en dold allel för rött hår och båda ger den till barnet.',
 'Men det är inte alltid så enkelt. Både ögonfärg och hårfärg styrs ofta av flera gener samtidigt. Därför kan man sällan säga säkert hur ett barn kommer att se ut.'],
 [ch('q1', 'detail', 'Hur många kromosomer har människan i nästan varje cell?', ['46', '23', '2', '92'],
     'Människan har 46 kromosomer i nästan varje cell, och de finns i 23 par.', 'ヒトのほとんどの{細胞|さいぼう}には、46{本|ほん}の{染色体|せんしょくたい}があります。'),
  tf('q2', 'detail', 'Könskromosomerna bestämmer barnets biologiska kön.', True,
     'De bestämmer barnets biologiska kön.', '{性染色体|せいせんしょくたい}が{子|こ}どもの{生物学的|せいぶつがくてき}な{性別|せいべつ}を{決|き}めます。'),
  ch('q3', 'usage', 'När syns en recessiv allel?', ['När barnet har två likadana alleler', 'När barnet har en allel', 'Alltid', 'Bara hos män'],
     'En recessiv allel syns bara om barnet har två likadana alleler.', '{潜性|せんせい}の{対立遺伝子|たいりついでんし}は、2つとも{同|おな}じときだけ{現|あらわ}れます。'),
  tf('q4', 'inference', 'Ett barn med rött hår måste ha minst en förälder med rött hår.', False,
     'Två föräldrar med brunt hår kan få ett barn med rött hår.', '{両親|りょうしん}が{赤毛|あかげ}の{隠|かく}れた{対立遺伝子|たいりついでんし}を{持|も}っていれば、{茶色|ちゃいろ}の{髪|かみ}の{両親|りょうしん}からも{赤毛|あかげ}の{子|こ}が{生|う}まれます。'),
  ch('q5', 'inference', 'Varför kan man sällan säga säkert hur ett barn kommer att se ut?', ['Många egenskaper styrs av flera gener', 'Barnet får inga gener från pappa', 'Alla alleler är dominanta', 'Kromosomerna ändras hela tiden'],
     'Både ögonfärg och hårfärg styrs ofta av flera gener samtidigt.', '{目|め}や{髪|かみ}の{色|いろ}は、{複数|ふくすう}の{遺伝子|いでんし}によって{決|き}まることが{多|おお}いからです。')])
conv = ('Ni pratar om vad man ärver från sina föräldrar.',
 ['Vilken ögonfärg och hårfärg finns i din familj?', 'Vad har du ärvt från dina föräldrar, tror du?',
  'Är rött hår vanligt i Japan? Vad tror du att det beror på?', 'Tycker du att det är bra att man kan testa sina gener? Varför?'])
fo(67, 'alleler-och-nedarvning', 'Alleler och nedärvning', '{対立遺伝子|たいりついでんし}と{遺伝|いでん}',
   'Lär dig förklara hur kromosomer och alleler förs vidare från föräldrar till barn och varför en egenskap kan hoppa över en generation.',
   '{染色体|せんしょくたい}や{対立遺伝子|たいりついでんし}が{親|おや}から{子|こ}へどのように{受|う}け{継|つ}がれるか、そしてなぜある{性質|せいしつ}が{一世代|いちせだい}とばして{現|あらわ}れることがあるのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'genetik'])
