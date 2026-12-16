import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.centralatom.1', explanation={'sv': 'I många små molekyler sitter en atom i mitten och de andra runt omkring. Atomen i mitten kallas centralatom. Molekylens form beror på hur många atomer och elektronpar som finns runt centralatomen. I koldioxid är kolatomen centralatom.',
 'ja': '{多|おお}くの{小|ちい}さな{分子|ぶんし}では、1つの{原子|げんし}が{真|ま}ん{中|なか}にあり、ほかの{原子|げんし}がそのまわりにあります。{真|ま}ん{中|なか}の{原子|げんし}を「centralatom（{中心原子|ちゅうしんげんし}）」と{言|い}います。{分子|ぶんし}の{形|かたち}は、{中心原子|ちゅうしんげんし}のまわりに{原子|げんし}や{電子対|でんしつい}がいくつあるかで{決|き}まります。{二酸化炭素|にさんかたんそ}では{炭素原子|たんそげんし}が{中心原子|ちゅうしんげんし}です。'})
fix('s.bindningsvinkel.1', explanation={'sv': 'Bindningsvinkeln är vinkeln mellan två bindningar från samma centralatom, mätt i grader. I koldioxid är den 180 grader, så molekylen är rak. I vatten är den ungefär 105 grader, och när fyra väteatomer sitter runt en kolatom är den ungefär 109 grader.',
 'ja': '「bindningsvinkel（{結合角|けつごうかく}）」は、{同|おな}じ{中心原子|ちゅうしんげんし}から{出|で}る2つの{結合|けつごう}の{間|あいだ}の{角度|かくど}で、{度|ど}で{表|あらわ}します。{二酸化炭素|にさんかたんそ}では180{度|ど}なので、{分子|ぶんし}はまっすぐです。{水|みず}では{約|やく}105{度|ど}、{炭素原子|たんそげんし}のまわりに{水素原子|すいそげんし}が4つあるときは{約|やく}109{度|ど}です。'})
fix('s.tetraeder.1', defSv='En kropp med fyra sidor som alla är trianglar. I kemi: den form som en molekyl får när fyra atomer sitter runt en centralatom.',
 defJa='4つの{面|めん}がすべて{三角形|さんかくけい}の{立体|りったい}。{化学|かがく}では、{中心原子|ちゅうしんげんし}のまわりに4つの{原子|げんし}がある{分子|ぶんし}の{形|かたち}。',
 examples=[
 {'sv': 'En kolatom med fyra väteatomer runt sig har formen av en tetraeder.', 'ja': '{水素原子|すいそげんし}を4つもつ{炭素原子|たんそげんし}は、{四面体|しめんたい}の{形|かたち}をしています。'},
 {'sv': 'En tetraeder har fyra hörn och fyra sidor.', 'ja': '{四面体|しめんたい}には{頂点|ちょうてん}が4つ、{面|めん}が4つあります。'}],
 explanation={'sv': 'En tetraeder har fyra hörn, och alla fyra sidor är trianglar. När en centralatom har fyra bindningar och inga fria elektronpar, pekar bindningarna mot hörnen i en tetraeder. Då är de så långt ifrån varandra som möjligt. En kolatom med fyra väteatomer är ett vanligt exempel.',
  'ja': '「tetraeder（{四面体|しめんたい}）」には{頂点|ちょうてん}が4つあり、4つの{面|めん}はすべて{三角形|さんかくけい}です。{中心原子|ちゅうしんげんし}に{結合|けつごう}が4つあり、{非共有電子対|ひきょうゆうでんしつい}がないとき、{結合|けつごう}は{四面体|しめんたい}の{頂点|ちょうてん}の{方向|ほうこう}を{向|む}きます。そうすると{結合|けつごう}どうしがいちばん{離|はな}れるからです。{水素原子|すいそげんし}を4つもつ{炭素原子|たんそげんし}がよく{知|し}られた{例|れい}です。'})
fix('s.pyramid.1', defSv='En mycket stor byggnad av sten med fyra sidor som möts i en spets högst upp. I Egypten byggdes pyramiderna som gravar för kungar.',
 defJa='{四|よっ}つの{面|めん}が{頂上|ちょうじょう}の{一点|いってん}で{合|あ}わさる、{石|いし}でできた{巨大|きょだい}な{建物|たてもの}。エジプトでは{王|おう}の{墓|はか}として{建|た}てられた。')
fix('s.metan.1', defSv='En gas utan färg och lukt som bildas när döda växter bryts ner utan luft. Den är en stark växthusgas.',
 defJa='{枯|か}れた{植物|しょくぶつ}が{空気|くうき}のないところで{分解|ぶんかい}されるときにできる、{色|いろ}もにおいもないガス。{強|つよ}い{温室効果|おんしつこうか}ガスである。',
 explanation={'sv': 'Metan är en gas som bildas när växter och annat bryts ner på platser där det inte finns syre, till exempel i myrar och i magen på kor. Metan är en växthusgas som värmer jorden mycket mer än koldioxid, men den finns kvar en kortare tid i luften. Metan används också som bränsle.',
  'ja': '「metan（メタン）」は、{湿地|しっち}や{牛|うし}の{胃|い}の{中|なか}のように{酸素|さんそ}のないところで、{植物|しょくぶつ}などが{分解|ぶんかい}されるとできるガスです。{二酸化炭素|にさんかたんそ}よりずっと{強|つよ}く{地球|ちきゅう}を{暖|あたた}める{温室効果|おんしつこうか}ガスですが、{空気|くうき}の{中|なか}に{残|のこ}る{期間|きかん}は{短|みじか}めです。{燃料|ねんりょう}としても{使|つか}われます。'})
reading = ('Hur molekyler får sin form', [
 'På tavlan ritar man ofta molekyler platta, men i verkligheten är de inte platta. De har en form, och formen beror på vad som finns runt centralatomen, alltså den atom i mitten som de andra atomerna är bundna till.',
 'Elektronerna i en atom finns i ett elektronmoln runt kärnan. Elektronparen i molnet trycker bort varandra och hamnar så långt ifrån varandra som möjligt. Det gäller både elektronpar i bindningar och fria elektronpar, som bara hör till en atom.',
 'Vinkeln mellan två bindningar från samma atom kallas bindningsvinkel och mäts i grader. I koldioxid sitter en syreatom på var sida om kolatomen. Bindningsvinkeln är 180 grader, och molekylen är helt rak.',
 'I metan, CH₄, sitter fyra väteatomer runt en kolatom. Bindningarna pekar mot hörnen i en tetraeder, en kropp med fyra sidor som alla är trianglar. Bindningsvinkeln är ungefär 109 grader. Om en kväveatom har tre väteatomer och ett fritt elektronpar, blir molekylen i stället som en låg pyramid.',
 'I vatten har syreatomen två bindningar och två fria elektronpar. De fria elektronparen trycker ihop bindningarna, och därför är vattenmolekylen vinklad, med en vinkel på ungefär 105 grader. Formen är viktig, eftersom den påverkar vattnets egenskaper.'],
 [ch('q1', 'detail', 'Hur stor är bindningsvinkeln i koldioxid?', ['180 grader', '105 grader', '109 grader', '90 grader'],
     'Bindningsvinkeln är 180 grader, och molekylen är helt rak.', '{二酸化炭素|にさんかたんそ}の{結合角|けつごうかく}は180{度|ど}で、{分子|ぶんし}はまっすぐです。'),
  ch('q2', 'usage', 'Vad är ett fritt elektronpar?', ['Ett elektronpar som bara hör till en atom', 'Ett elektronpar i en bindning', 'En elektron utan atom', 'Två atomer som sitter ihop'],
     'Det gäller både elektronpar i bindningar och fria elektronpar, som bara hör till en atom.', '{非共有電子対|ひきょうゆうでんしつい}は、1つの{原子|げんし}だけに{属|ぞく}する{電子対|でんしつい}です。'),
  ch('q3', 'detail', 'Vilken form har metan?', ['En tetraeder', 'En rak linje', 'Ett V', 'En låg pyramid'],
     'Bindningarna pekar mot hörnen i en tetraeder, en kropp med fyra sidor som alla är trianglar.', 'メタンの{結合|けつごう}は{四面体|しめんたい}の{頂点|ちょうてん}の{方向|ほうこう}を{向|む}いています。'),
  tf('q4', 'inference', 'Utan sina fria elektronpar skulle vattenmolekylen inte vara vinklad på samma sätt.', True,
     'De fria elektronparen trycker ihop bindningarna, och därför är vattenmolekylen vinklad, med en vinkel på ungefär 105 grader.', '{水分子|みずぶんし}が{折|お}れ{曲|ま}がっているのは、{非共有電子対|ひきょうゆうでんしつい}が{結合|けつごう}を{押|お}し{縮|ちぢ}めるからです。'),
  tf('q5', 'detail', 'Elektronparen runt en atom hamnar så nära varandra som möjligt.', False,
     'Elektronparen i molnet trycker bort varandra och hamnar så långt ifrån varandra som möjligt.', '{電子対|でんしつい}はたがいに{押|お}しのけ{合|あ}い、できるだけ{離|はな}れた{位置|いち}に{来|き}ます。')])
conv = ('Ni pratar om former i kemi och i vardagen.',
 ['Har du byggt modeller av molekyler någon gång?', 'Vilka saker i vardagen har formen av en pyramid eller en tetraeder?',
  'Varför tror du att det är viktigt att veta hur en molekyl ser ut?', 'Vad vet du om metan och klimatet?'])
fo(171, 'molekylers-former', 'Molekylers former', '{分子|ぶんし}の{形|かたち}',
   'Lär dig förklara varför molekyler får olika former och beskriva vinklarna i några vanliga molekyler.',
   'なぜ{分子|ぶんし}がさまざまな{形|かたち}になるのかを{説明|せつめい}し、よく{知|し}られた{分子|ぶんし}の{角度|かくど}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'molekyler'])
