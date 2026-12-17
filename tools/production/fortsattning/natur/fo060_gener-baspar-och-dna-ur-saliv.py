import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.vätebindning.1', explanation={
 'sv': 'En vätebindning är den starkaste av krafterna mellan molekyler. Den uppstår när väte sitter bundet till syre, kväve eller fluor, som drar starkt i elektronerna. Väteatomen blir då lite positiv och dras till en annan molekyls negativa del. Trots namnet är det ingen riktig kemisk bindning. Vätebindningar förklarar varför vatten har så hög kokpunkt och varför is flyter.',
 'ja': '「vätebindning（{水素結合|すいそけつごう}）」は、{分子間|ぶんしかん}にはたらく{力|ちから}の{中|なか}でいちばん{強|つよ}いものです。{電子|でんし}を{強|つよ}く{引|ひ}きつける{酸素|さんそ}、{窒素|ちっそ}、フッ{素|そ}に{水素|すいそ}が{結合|けつごう}しているときにできます。{水素原子|すいそげんし}が{少|すこ}しプラスになり、{別|べつ}の{分子|ぶんし}のマイナスの{部分|ぶぶん}に{引|ひ}きつけられるのです。{名前|なまえ}に「bindning（{結合|けつごう}）」とありますが、{本当|ほんとう}の{化学結合|かがくけつごう}ではありません。{水|みず}の{沸点|ふってん}が{高|たか}いことや、{氷|こおり}が{水|みず}に{浮|う}くことは、{水素結合|すいそけつごう}で{説明|せつめい}できます。'})
fix('s.passa-ihop.1', explanation={
 'sv': 'Två saker passar ihop när deras former gör att man kan sätta ihop dem, som två bitar av en tallrik som har gått sönder. Kustlinjerna i Sydamerika och Afrika ser ut att passa ihop på kartan.',
 'ja': '{二|ふた}つのものの{形|かたち}がぴったりで、{組|く}み{合|あ}わせることができるとき、「passar ihop」と{言|い}います。{割|わ}れたお{皿|さら}の{二|ふた}つのかけらのようにです。{地図|ちず}で{見|み}ると、{南|みなみ}アメリカとアフリカの{海岸線|かいがんせん}はぴったり{合|あ}うように{見|み}えます。'})
fix('s.kopiera.2', examples=[{'sv': 'Lillebror kopierar allt som hans stora syster gör.', 'ja': '{弟|おとうと}は、お{姉|ねえ}さんのすることを{何|なん}でもまねします。'}])
fix('s.utvinna.1', explanation={
 'sv': 'Att utvinna betyder att få fram något värdefullt ur ett annat material, ofta med maskiner eller kemi. Man utvinner metall ur sten, olja ur marken och salt ur havsvatten. Ordet är formellt och vanligt i texter om teknik och kemi.',
 'ja': '「utvinna」は、{機械|きかい}や{化学|かがく}を{使|つか}って、ほかの{材料|ざいりょう}の{中|なか}から{価値|かち}のあるものを{取|と}り{出|だ}すことです。{岩石|がんせき}から{金属|きんぞく}を、{地中|ちちゅう}から{石油|せきゆ}を、{海水|かいすい}から{塩|しお}を{取|と}り{出|だ}します。かたい{言葉|ことば}で、{技術|ぎじゅつ}や{化学|かがく}についての{文章|ぶんしょう}でよく{使|つか}われます。'})
reading = ('Hur DNA är byggt – och hur man kan se det', [
 'En gen är en del av DNA:t som bestämmer en egenskap, till exempel färgen på ögonen. Informationen i en gen finns i fyra kvävebaser, som man skriver med bokstäverna A, T, C och G. Ordningen mellan baserna fungerar som bokstäverna i en text.',
 'DNA har två kedjor. Baserna i de två kedjorna sitter mitt emot varandra och bildar baspar. A passar bara ihop med T, och C passar bara ihop med G. Basparen hålls ihop av vätebindningar. En vätebindning är ganska svag, men tillsammans håller miljontals bindningar ihop molekylen.',
 'Innan en cell delar sig måste den kopiera sitt DNA. Då öppnas de två kedjorna som en dragkedja. Eftersom baserna bara passar ihop på ett sätt, kan cellen bygga en ny kedja till var och en av de gamla. Så blir det två likadana molekyler.',
 'DNA är mycket litet, men man kan ändå se det med egna ögon. Man kan nämligen utvinna DNA ur sin egen saliv. Man blandar saliv med lite salt vatten och några droppar diskmedel i ett provrör. Diskmedlet löser upp cellerna, så att DNA:t kommer ut.',
 'Till sist häller man försiktigt lite kall alkohol ovanpå. Efter några minuter syns vita trådar mellan vätskorna. Det är DNA från många tusen celler.'],
 [ch('q1', 'detail', 'Vilken bas passar ihop med C?', ['G', 'A', 'T', 'U'],
     'A passar bara ihop med T, och C passar bara ihop med G.', 'CはGとだけ{組|く}みます。'),
  tf('q2', 'detail', 'Basparen hålls ihop av vätebindningar.', True,
     'Basparen hålls ihop av vätebindningar.', '{塩基対|えんきつい}は{水素結合|すいそけつごう}でつながっています。'),
  ch('q3', 'inference', 'Varför blir de två nya molekylerna likadana?', ['Baserna passar bara ihop på ett sätt', 'Cellen har två kopior av varje gen', 'Kedjorna är vridna', 'Vätebindningarna är svaga'],
     'Eftersom baserna bara passar ihop på ett sätt, kan cellen bygga en ny kedja till var och en av de gamla.', '{塩基|えんき}の{組|く}み{合|あ}わせ{方|かた}が{一通|ひととお}りしかないので、{古|ふる}い{鎖|くさり}から{同|おな}じ{新|あたら}しい{鎖|くさり}がつくれます。'),
  ch('q4', 'usage', 'Varför har man diskmedel i provröret?', ['Det löser upp cellerna', 'Det gör DNA:t vitt', 'Det gör saliven kall', 'Det kopierar DNA:t'],
     'Diskmedlet löser upp cellerna, så att DNA:t kommer ut.', '{食器用洗剤|しょっきようせんざい}が{細胞|さいぼう}を{溶|と}かすので、DNAが{外|そと}に{出|で}てきます。'),
  tf('q5', 'inference', 'De vita trådarna i provröret kommer från en enda cell.', False,
     'Det är DNA från många tusen celler.', '{白|しろ}い{糸|いと}のようなものは、{何千|なんぜん}もの{細胞|さいぼう}のDNAです。')])
conv = ('Ni pratar om DNA, gener och experiment.',
 ['Vilka egenskaper tror du att du har fått från din mamma eller pappa?', 'Skulle du vilja göra experimentet med saliv? Varför?',
  'Varför tror du att cellen måste kopiera sitt DNA nästan utan fel?', 'Vilka experiment gjorde du i skolan i Japan?'])
fo(60, 'gener-baspar-och-dna-ur-saliv', 'Gener, baspar och DNA ur saliv', '{遺伝子|いでんし}、{塩基対|えんきつい}、{唾液|だえき}から{取|と}り{出|だ}すDNA',
   'Lär dig förklara hur informationen i DNA är byggd, hur cellen kopierar sitt DNA och hur man kan få fram DNA i ett enkelt experiment.',
   'DNAの{情報|じょうほう}がどのようにできているか、{細胞|さいぼう}がDNAをどう{複製|ふくせい}するか、そして{簡単|かんたん}な{実験|じっけん}でDNAを{取|と}り{出|だ}す{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'dna'])
