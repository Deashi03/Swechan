import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.landhöjning.1', explanation={
 'sv': 'Landhöjning betyder att landet långsamt blir högre. I Sverige beror det på att inlandsisen under istiden var så tung att den tryckte ner marken. När isen smälte började landet långsamt komma upp igen, och det fortsätter än i dag. Därför blir det nya öar i skärgården och gamla hamnar ligger nu en bit från havet.',
 'ja': '「landhöjning（{陸地|りくち}の{隆起|りゅうき}）」は、{陸地|りくち}がゆっくり{高|たか}くなることです。スウェーデンでは、{氷河期|ひょうがき}の{氷床|ひょうしょう}がとても{重|おも}く、{地面|じめん}を{押|お}し{下|さ}げたことが{原因|げんいん}です。{氷|こおり}が{解|と}けると{陸地|りくち}は{少|すこ}しずつ{元|もと}に{戻|もど}りはじめ、{今|いま}も{続|つづ}いています。そのため{群島|ぐんとう}に{新|あたら}しい{島|しま}ができ、{古|ふる}い{港|みなと}は{今|いま}では{海|うみ}から{少|すこ}し{離|はな}れています。'})
fix('s.polcirkel.1',
 defSv='En av två linjer som man tänker sig runt jorden, långt i norr och långt i söder. Norr om den norra och söder om den södra kan solen vara uppe även på natten på sommaren.',
 defJa='{地球|ちきゅう}の{北|きた}と{南|みなみ}の{端|はし}{近|ちか}くを{一周|いっしゅう}する、{二本|にほん}の{仮想|かそう}の{線|せん}。{北極線|ほっきょくせん}より{北|きた}、{南極線|なんきょくせん}より{南|みなみ}では、{夏|なつ}に{夜|よる}も{太陽|たいよう}が{出|で}ていることがある。',
 explanation={
 'sv': 'Polcirklarna ligger ungefär 66,6 grader norr och söder om ekvatorn. Norr om den norra polcirkeln går solen inte ner alls minst en dag på sommaren, och den kommer inte upp alls minst en dag på vintern. I Sverige går polcirkeln genom Norrbotten, strax söder om Jokkmokk.',
 'ja': '{極圏|きょくけん}の{境界線|きょうかいせん}は、{赤道|せきどう}の{北|きた}と{南|みなみ}、{約|やく}66.6{度|ど}のところにあります。{北極線|ほっきょくせん}より{北|きた}では、{夏|なつ}に{少|すく}なくとも{一日|いちにち}は{太陽|たいよう}がまったく{沈|しず}まず、{冬|ふゆ}に{少|すく}なくとも{一日|いちにち}は{太陽|たいよう}がまったく{昇|のぼ}りません。スウェーデンでは、{北極線|ほっきょくせん}はノールボッテン{県|けん}のヨックモックのすぐ{南|みなみ}を{通|とお}っています。'})
fix('s.polarnatt.1',
 defSv='En tid på vintern, långt i norr eller söder, när solen inte kommer upp alls, inte ens mitt på dagen.',
 defJa='{北|きた}や{南|みなみ}の{端|はし}{近|ちか}くで、{冬|ふゆ}に{太陽|たいよう}が{昼|ひる}になってもまったく{昇|のぼ}らない{期間|きかん}。',
 examples=[{'sv': 'Under polarnatten är det mörkt nästan hela dagen.', 'ja': '{極夜|きょくや}の{間|あいだ}は、{昼|ひる}もほとんど{一日中|いちにちじゅう}{暗|くら}いです。'},
  {'sv': 'Polarnatten varar längre ju längre norrut man kommer.', 'ja': '{極夜|きょくや}は、{北|きた}へ{行|い}くほど{長|なが}く{続|つづ}きます。'}],
 explanation={
 'sv': 'Polarnatten är motsatsen till midnattssolen. Solen kommer inte upp alls, men mitt på dagen kan det ändå vara lite ljust en stund, eftersom solen inte är så långt nere. I Kiruna varar polarnatten några veckor i december. I norra Sverige säger man också mörkertid.',
 'ja': '「polarnatt」は{白夜|びゃくや}の{反対|はんたい}です。{太陽|たいよう}はまったく{昇|のぼ}りませんが、それほど{深|ふか}く{沈|しず}んでいるわけではないので、{昼|ひる}ごろには{少|すこ}しの{間|あいだ}うす{明|あか}るくなることがあります。キルナでは、{極夜|きょくや}は12{月|がつ}に{数週間|すうしゅうかん}{続|つづ}きます。スウェーデン{北部|ほくぶ}では「mörkertid」とも{言|い}います。'})
fix('s.lavafält.1',
 examples=[{'sv': 'På Island kan man gå över stora lavafält.', 'ja': 'アイスランドでは、{広|ひろ}い{溶岩原|ようがんげん}の{上|うえ}を{歩|ある}くことができます。'},
  {'sv': 'Det var svårt att gå på lavafältet, eftersom marken var så ojämn.', 'ja': '{地面|じめん}がとてもでこぼこしていたので、{溶岩原|ようがんげん}の{上|うえ}を{歩|ある}くのは{大変|たいへん}でした。'}],
 explanation={
 'sv': 'Ett lavafält bildas när het, flytande sten kommer ut ur en vulkan och sedan blir kall och hård. Marken blir svart eller grå och mycket ojämn. Efter många år kan små växter börja växa på stenarna. På Island finns stora lavafält, och några av dem är bara några år gamla.',
 'ja': '「lavafält」は、{火山|かざん}から{出|で}た{熱|あつ}くて{流|なが}れる{岩|いわ}が{冷|ひ}えて{固|かた}まってできた{場所|ばしょ}です。{地面|じめん}は{黒|くろ}や{灰色|はいいろ}で、とてもでこぼこしています。{長|なが}い{年月|ねんげつ}がたつと、{岩|いわ}の{上|うえ}に{小|ちい}さな{植物|しょくぶつ}が{生|は}えはじめることもあります。アイスランドには{広|ひろ}い{溶岩原|ようがんげん}があり、できてまだ{数年|すうねん}しかたっていないものもあります。'})
reading = ('Landskap och klimat från norr till söder', [
 'Europa har många olika landskap och klimat. I den här texten ska vi följa en linje från norra Sverige ner till Medelhavet och se vad som gör varje område speciellt.',
 'Långt i norr går polcirkeln. Norr om den kommer solen inte upp alls under några veckor i december. Den tiden kallas polarnatt. På sommaren är det tvärtom: då går solen inte ner. Längs kusten i norra Sverige sker också landhöjning. Under istiden tryckte den tunga isen ner landet, och nu kommer det långsamt upp igen. Därför ligger många gamla fiskelägen i dag en bit från vattnet.',
 'Island ligger nära polcirkeln, men landet är varmt under marken. Där finns mer än trettio aktiva vulkaner. Het sten från vulkanerna har bildat stora lavafält, där marken är svart och ojämn. På flera ställen finns det också gejsrar, som sprutar hett vatten högt upp i luften.',
 'Längst i söder har länderna runt Medelhavet ett medelhavsklimat. Sommaren är varm och torr, och vintern är mild och regnig. Oliver och vindruvor växer bra där.',
 'Men klimatet har också problem. Om det inte regnar på flera månader blir det torka. Då blir marken och skogen så torr att en liten eld kan bli en stor skogsbrand. Därför får man ofta inte göra upp eld ute på sommaren i södra Europa.'],
 [ch('q1', 'detail', 'Varför ligger många gamla fiskelägen i norra Sverige en bit från vattnet?', ['Landet har blivit högre', 'Havet har blivit varmare', 'Folk har flyttat husen', 'Isen har tagit vattnet'],
     'Därför ligger många gamla fiskelägen i dag en bit från vattnet.', '{氷河期|ひょうがき}に{押|お}し{下|さ}げられた{陸地|りくち}が、{今|いま}ゆっくり{上|あ}がってきている（{陸地|りくち}の{隆起|りゅうき}）からです。'),
  tf('q2', 'detail', 'Under polarnatten går solen inte ner.', False,
     'Norr om den kommer solen inte upp alls under några veckor i december.', '{極夜|きょくや}は{太陽|たいよう}がまったく{昇|のぼ}らない{期間|きかん}です。{太陽|たいよう}が{沈|しず}まないのは{夏|なつ}です。'),
  ch('q3', 'usage', 'Vad kallas en varm källa som sprutar hett vatten upp i luften?', ['En gejser', 'En vulkan', 'Ett lavafält', 'En torka'],
     'På flera ställen finns det också gejsrar, som sprutar hett vatten högt upp i luften.', '{熱|あつ}い{湯|ゆ}を{空|そら}{高|たか}く{噴|ふ}き{上|あ}げる{温泉|おんせん}は「gejser（{間欠泉|かんけつせん}）」です。'),
  tf('q4', 'inference', 'En skogsbrand är lättare att få under en torka.', True,
     'Då blir marken och skogen så torr att en liten eld kan bli en stor skogsbrand.', '{干|かん}ばつで{森|もり}が{乾|かわ}くと、{小|ちい}さな{火|ひ}でも{大|おお}きな{山火事|やまかじ}になりやすくなります。'),
  ch('q5', 'detail', 'Hur är vintern i ett medelhavsklimat?', ['Mild och regnig', 'Kall och torr', 'Varm och torr', 'Mörk hela dagen'],
     'Sommaren är varm och torr, och vintern är mild och regnig.', '{地中海性気候|ちちゅうかいせいきこう}の{冬|ふゆ}は{穏|おだ}やかで{雨|あめ}が{多|おお}いです。')])
conv = ('Ni jämför landskap och klimat i Sverige, på Island, runt Medelhavet och i Japan.',
 ['Skulle du vilja uppleva polarnatten eller midnattssolen? Varför?', 'Japan har många vulkaner. Vilka känner du till?',
  'Vad gör man i ditt land för att undvika skogsbränder?', 'Vilket klimat trivs du bäst i, och varför?'])
fo(5, 'fran-polarnatt-till-medelhavsklimat', 'Från polarnatt till medelhavsklimat', '{極夜|きょくや}から{地中海性気候|ちちゅうかいせいきこう}まで',
   'Lär dig beskriva hur landskap och klimat skiljer sig mellan norra Sverige, Island och länderna runt Medelhavet, och förklara varför det blir torka och skogsbränder.',
   'スウェーデン{北部|ほくぶ}、アイスランド、{地中海|ちちゅうかい}の{国々|くにぐに}で{地形|ちけい}や{気候|きこう}がどう{違|ちが}うかを{説明|せつめい}し、{干|かん}ばつや{山火事|やまかじ}が{起|お}こる{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'geografi', 'klimat'])
