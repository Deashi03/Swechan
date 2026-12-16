import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kondensera.1', explanation={'sv': 'När ånga kondenserar blir den kall och blir till små droppar av vatten. Det är så moln bildas högt uppe i luften. Man kan också se det hemma: när man duschar blir spegeln våt, eftersom ångan kondenserar på den kalla spegeln.',
 'ja': '{水蒸気|すいじょうき}が「kondensera」するとは、{冷|ひ}えて{小|ちい}さな{水|みず}のつぶになること、つまり「{凝結|ぎょうけつ}する」ことです。{空|そら}の{高|たか}い{所|ところ}で{雲|くも}ができるのはこのためです。{家|いえ}でも{見|み}られます。シャワーを{浴|あ}びると{鏡|かがみ}がぬれるのは、{水蒸気|すいじょうき}が{冷|つめ}たい{鏡|かがみ}の{上|うえ}で{凝結|ぎょうけつ}するからです。'})
fix('s.aceton.1', defSv='En klar vätska som luktar starkt och avdunstar snabbt. Man använder den till exempel för att ta bort färg från naglarna.',
 defJa='{強|つよ}いにおいがあり、すぐに{蒸発|じょうはつ}する{透明|とうめい}な{液体|えきたい}。たとえば{爪|つめ}のマニキュアを{落|お}とすのに{使|つか}う。',
 examples=[{'sv': 'Hon tog bort färgen på naglarna med aceton.', 'ja': '{彼女|かのじょ}はアセトンで{爪|つめ}のマニキュアを{落|お}としました。'}])
fix('s.ytspänning.1', examples=[
 {'sv': 'Tack vare ytspänningen kan vissa insekter gå på vattnet.', 'ja': '{表面張力|ひょうめんちょうりょく}のおかげで、{水|みず}の{上|うえ}を{歩|ある}ける{虫|むし}がいます。'},
 {'sv': 'Ytspänningen gör att droppar av vatten blir runda.', 'ja': '{表面張力|ひょうめんちょうりょく}のため、{水滴|すいてき}は{丸|まる}くなります。'}],
 explanation={'sv': 'Molekylerna i en vätska drar i varandra. I ytan finns det bara molekyler på ena sidan och under, så de dras inåt och ytan blir som en tunn hud. Det kallas ytspänning. Vatten har hög ytspänning på grund av vätebindningarna. Därför blir droppar runda, och en liten bit metall kan ligga kvar ovanpå vattnet om man lägger den försiktigt.',
  'ja': '{液体|えきたい}の{分子|ぶんし}は{互|たが}いに{引|ひ}き{合|あ}っています。{表面|ひょうめん}の{分子|ぶんし}は{横|よこ}と{下|した}にしか{仲間|なかま}がいないので{内側|うちがわ}に{引|ひ}っ{張|ぱ}られ、{表面|ひょうめん}が{薄|うす}い{膜|まく}のようになります。これを「ytspänning（{表面張力|ひょうめんちょうりょく}）」と{言|い}います。{水|みず}は{水素結合|すいそけつごう}のため{表面張力|ひょうめんちょうりょく}が{大|おお}きく、{水滴|すいてき}は{丸|まる}くなり、{小|ちい}さな{金属|きんぞく}のかけらをそっと{置|お}くと{水|みず}の{上|うえ}に{浮|う}いたままになります。'})
fix('s.kapillärkraft.1', examples=[
 {'sv': 'Kapillärkraften gör att papper suger upp vatten.', 'ja': '{毛管力|もうかんりょく}のおかげで、{紙|かみ}は{水|みず}を{吸|す}い{上|あ}げます。'},
 {'sv': 'Med hjälp av kapillärkraften stiger vattnet upp i växterna.', 'ja': '{毛管力|もうかんりょく}によって、{水|みず}は{植物|しょくぶつ}の{中|なか}をのぼっていきます。'}],
 explanation={'sv': 'Kapillärkraft uppstår när vattnet dras till ytan i ett smalt rör eller mellan fibrer, och vattenmolekylerna samtidigt håller ihop med varandra. Då kan vattnet krypa uppåt, mot tyngdkraften. Det är kapillärkraften som gör att papper suger upp vatten och att vatten stiger upp i växterna.',
  'ja': '「kapillärkraft（{毛管力|もうかんりょく}）」は、{水|みず}が{細|ほそ}い{管|くだ}や{繊維|せんい}の{間|あいだ}の{表面|ひょうめん}に{引|ひ}きつけられ、{同時|どうじ}に{水分子|みずぶんし}どうしもつながり{合|あ}うことで{生|う}まれます。そのため{水|みず}は{重力|じゅうりょく}に{逆|さか}らって{上|うえ}にのぼることができます。{紙|かみ}が{水|みず}を{吸|す}い{上|あ}げるのも、{植物|しょくぶつ}の{中|なか}を{水|みず}がのぼるのも、この{力|ちから}によるものです。'})
fix('s.trögflytande.1', explanation={'sv': 'Något som är trögflytande är tjockt och rinner långsamt, till exempel kall olja eller tjock färg. Motsatsen är lättflytande, som vatten. Stenen djupt inne i jorden är så trögflytande att den bara rör sig några centimeter om året.',
 'ja': '「trögflytande」は、{冷|つめ}たい{油|あぶら}や{濃|こ}いペンキのように、どろっとしていてゆっくり{流|なが}れることを{表|あらわ}します。{反対|はんたい}は「lättflytande（さらさらした）」で、{水|みず}がその{例|れい}です。{地球|ちきゅう}の{奥深|おくぶか}くの{岩|いわ}は{粘|ねば}り{気|け}が{非常|ひじょう}に{強|つよ}く、1{年|ねん}に{数|すう}センチメートルしか{動|うご}きません。'})
reading = ('Krafter som syns i vardagen', [
 'Krafterna mellan molekylerna kan man inte se, men man ser vad de gör. Vatten har starka krafter mellan molekylerna, eftersom det finns vätebindningar. Därför kokar vatten först vid 100 grader, fast molekylerna är små.',
 'Vatten avdunstar ändå hela tiden, också när det inte kokar. När ångan sedan blir kall, kondenserar den till små droppar igen, till exempel på ett kallt fönster. Ett flyktigt ämne avdunstar mycket snabbare, eftersom krafterna mellan molekylerna är svaga. Om man häller lite aceton på ett bord, är det borta nästan direkt, och det luktar starkt.',
 'Krafterna syns också i ytan på vatten. Molekylerna i ytan dras inåt, och ytan blir som en tunn hud. Det kallas ytspänning. Därför blir droppar av vatten runda, och vissa insekter kan gå på vattnet. I ett smalt rör eller i papper kan vattnet krypa uppåt. Det beror på kapillärkraften, som också hjälper vatten att stiga upp i växter.',
 'Honung är trögflytande, eftersom sockermolekylerna i den håller hårt i varandra. Ett stearinljus är fast i rumstemperatur, men när det brinner smälter det närmast lågan. Molekylerna i ljuset är stora, och krafterna mellan dem är därför ganska starka.',
 'Vatten är ovanligt på ett annat sätt också. När det fryser, ordnar vätebindningarna molekylerna i ett öppet mönster. Is har därför lägre densitet än flytande vatten, och den flyter. Samma mönster ser man i en snöflinga, som nästan alltid har sex spetsar.'],
 [ch('q1', 'detail', 'Varför kokar vatten först vid 100 grader?', ['Det finns starka krafter mellan molekylerna', 'Vattenmolekylerna är mycket stora', 'Vatten är flyktigt', 'Vatten har låg densitet'],
     'Vatten har starka krafter mellan molekylerna, eftersom det finns vätebindningar.', '{水|みず}には{水素結合|すいそけつごう}があるので、{分子|ぶんし}の{間|あいだ}の{力|ちから}が{強|つよ}いからです。'),
  ch('q2', 'usage', 'Vad betyder det att ett ämne är flyktigt?', ['Det avdunstar snabbt', 'Det rinner långsamt', 'Det är tungt', 'Det löser sig i vatten'],
     'Ett flyktigt ämne avdunstar mycket snabbare, eftersom krafterna mellan molekylerna är svaga.', '{揮発性|きはつせい}の{物質|ぶっしつ}は、{分子間|ぶんしかん}の{力|ちから}が{弱|よわ}いので、ずっと{速|はや}く{蒸発|じょうはつ}します。'),
  tf('q3', 'detail', 'Vatten avdunstar bara när det kokar.', False,
     'Vatten avdunstar ändå hela tiden, också när det inte kokar.', '{水|みず}は{沸騰|ふっとう}していなくても、いつも{蒸発|じょうはつ}しています。'),
  tf('q4', 'inference', 'Om is hade högre densitet än flytande vatten, skulle den inte flyta.', True,
     'Is har därför lägre densitet än flytande vatten, och den flyter.', '{氷|こおり}が{浮|う}くのは、{水|みず}より{密度|みつど}が{低|ひく}いからです。'),
  ch('q5', 'detail', 'Vad gör att vatten kan krypa uppåt i papper?', ['Kapillärkraften', 'Densiteten', 'Värmen från solen', 'Aceton'],
     'Det beror på kapillärkraften, som också hjälper vatten att stiga upp i växter.', '{紙|かみ}の{中|なか}を{水|みず}がのぼるのは{毛管力|もうかんりょく}によるものです。')])
conv = ('Ni pratar om vatten, is och andra vätskor i vardagen.',
 ['Var ser du att vatten kondenserar hemma?', 'Vilka flyktiga ämnen känner du lukten av i vardagen?',
  'Har du sett insekter gå på vatten? Var?', 'Tänder ni stearinljus hemma? Är det vanligt i Japan?'])
fo(187, 'molekylkrafter-i-vardagen', 'Molekylkrafter i vardagen', '{身|み}の{回|まわ}りの{分子間力|ぶんしかんりょく}',
   'Lär dig förklara vardagliga saker, som att vatten avdunstar, att is flyter och att papper suger upp vatten, med krafterna mellan molekyler.',
   '{水|みず}が{蒸発|じょうはつ}すること、{氷|こおり}が{浮|う}くこと、{紙|かみ}が{水|みず}を{吸|す}うことなど、{身|み}の{回|まわ}りのことを{分子間|ぶんしかん}の{力|ちから}で{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'molekyler'])
