import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.axel.3', examples=[{'sv': 'Jorden snurrar runt sin axel en gång om dagen.', 'ja': '{地球|ちきゅう}は{一日|いちにち}に{一回|いっかい}、{自分|じぶん}の{軸|じく}のまわりを{回|まわ}ります。'}])
fix('s.nav.2', examples=[{'sv': 'Torget är navet i stadens liv.', 'ja': 'その{広場|ひろば}は{町|まち}の{生活|せいかつ}の{中心|ちゅうしん}です。'}])
fix('s.lager-förråd.4', explanation={
    'sv': 'Ett lager sitter runt en axel, till exempel i navet på ett cykelhjul. I ett kullager rullar små kulor mellan två ringar, så att axeln snurrar nästan utan friktion. Ordet lager kan också betyda ett förråd av varor eller ett tunt lager av något, som snö, men i en verkstad betyder det oftast den här maskindelen.',
    'ja': 'ベアリングは、たとえば{自転車|じてんしゃ}の{車輪|しゃりん}のハブの{中|なか}で、{軸|じく}のまわりについています。ボールベアリングでは、{二|ふた}つの{輪|わ}のあいだを{小|ちい}さな{玉|たま}が{転|ころ}がるので、{軸|じく}はほとんど{摩擦|まさつ}なしに{回|まわ}ります。「lager」には{在庫|ざいこ}や、{雪|ゆき}のような{薄|うす}い{層|そう}という{意味|いみ}もありますが、{整備工場|せいびこうじょう}ではたいていこの{部品|ぶひん}のことです。'})
fix('s.kula.2', defSv='Det som kommer ut när man skjuter med ett vapen.', defJa='{銃|じゅう}を{撃|う}ったときに{発射|はっしゃ}されるもの。')
fix('s.kula.3', defSv='Glass som man har tagit upp i en rund form.', defJa='{丸|まる}くすくったアイスクリームの{一|ひと}つ{分|ぶん}。')
fix('s.rulla.3', examples=[{'sv': 'Bussen rullade in på hållplatsen.', 'ja': 'バスがゆっくり{停留所|ていりゅうじょ}に{入|はい}ってきました。'}])
fix('s.smörja.1', examples=[{'sv': 'Jag smörjer cykeln en gång i månaden.', 'ja': '{私|わたし}は{月|つき}に{一回|いっかい}、{自転車|じてんしゃ}に{油|あぶら}をさします。'}],
    frame={'subject': 'Hon', 'complement': 'cykeln'})
fix('s.smörja.2', defSv='Stryka kräm på huden.', defJa='{肌|はだ}にクリームを{塗|ぬ}る。')

reading = ('Från hjul till växellåda', [
 'Hjulet är en av människans viktigaste uppfinningar. Ett hjul gör att en vagn kan rulla i stället för att dras längs marken, och då behövs mycket mindre kraft. Men ett hjul fungerar inte ensamt. Det behöver något att snurra runt.',
 'I mitten av hjulet finns navet. Genom navet går en axel, en rak stång av metall. På en cykel sitter axeln fast, och det är hjulet som snurrar runt den. På många bilar är det i stället axeln som snurrar och tar hjulen med sig.',
 'Mellan navet och axeln sitter ett lager. Lagret håller axeln på plats och gör att den snurrar lätt. I ett kullager ligger små kulor av metall mellan två ringar. Kulorna rullar när hjulet snurrar, så att delarna inte blir slitna så fort. Det är samma idé som när man flyttar en tung låda på runda pinnar.',
 'Ett lager håller länge bara om man smörjer det. Olja eller fett gör att kulorna går lätt och att metallen inte blir för varm. Ett torrt eller slitet lager hörs ofta: hjulet låter konstigt eller sitter löst.',
 'I en bil går kraften från motorn till hjulen genom en växellåda. När man kör en bil med manuell växellåda trycker man ner kopplingen med vänster fot och växlar med handen. I en automatväxlad bil sker det av sig självt, och föraren har bara två pedaler: en för att gasa och en för att bromsa. Allt fler nya bilar är automatväxlade, bland annat alla elbilar.'],
 [ch('q1', 'detail', 'Vad finns i mitten av hjulet?', ['Navet', 'Kopplingen', 'En pedal', 'Motorn'],
     'I mitten av hjulet finns navet.', '{車輪|しゃりん}のまん{中|なか}にはハブがあります。'),
  tf('q2', 'detail', 'På en cykel snurrar hjulet runt en axel som sitter fast.', True,
     'På en cykel sitter axeln fast, och det är hjulet som snurrar runt den.', '{自転車|じてんしゃ}では{軸|じく}は{固定|こてい}されていて、{車輪|しゃりん}がそのまわりを{回|まわ}ります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Hjulet går tungt. Du borde ___ lagret.”', ['smörja', 'växla', 'rulla', 'trycka ner'],
     'Ett lager håller länge bara om man smörjer det.', 'ベアリングは{油|あぶら}をさしてこそ{長持|ながも}ちします。'),
  tf('q4', 'inference', 'I en automatväxlad bil behöver föraren inte trycka ner någon koppling.', True,
     'I en automatväxlad bil sker det av sig självt, och föraren har bara två pedaler: en för att gasa och en för att bromsa.', 'オートマ{車|しゃ}ではギアが{自動|じどう}で{変|か}わり、ペダルはアクセルとブレーキだけなので、クラッチはありません。'),
  ch('q5', 'inference', 'Varför går det lättare att flytta en vagn med hjul?', ['Den rullar i stället för att dras längs marken', 'Den har en motor', 'Den är gjord av metall', 'Den har en koppling'],
     'Ett hjul gör att en vagn kan rulla i stället för att dras längs marken, och då behövs mycket mindre kraft.', '{車輪|しゃりん}があると、{地面|じめん}を{引|ひ}きずらずに{転|ころ}がせるので、{力|ちから}がずっと{少|すく}なくてすみます。')])
conv = ('Ni pratar om cyklar, bilar och andra saker med hjul.',
 ['Har du lagat eller smort en cykel någon gång? Hur gick det?', 'Kör du helst en automatväxlad bil eller en bil med koppling? Varför?',
  'Är det vanligast med automatväxlade bilar i Japan eller i Sverige, tror du?', 'Vilka saker hemma har hjul eller lager som snurrar?'])
fo(19, 'hjul-lager-och-vaxlar', 'Hjul, lager och växlar', '{車輪|しゃりん}、ベアリング、ギア',
   'Lär dig förklara hur ett hjul sitter på sin axel, varför lager behöver smörjas och hur man växlar i en bil.',
   '{車輪|しゃりん}が{軸|じく}にどうついているか、ベアリングになぜ{油|あぶら}が{必要|ひつよう}か、{車|くるま}でどうギアを{変|か}えるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'maskiner', 'fordon'])
