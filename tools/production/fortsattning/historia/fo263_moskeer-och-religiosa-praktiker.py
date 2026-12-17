import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.tvagning.1', examples=[
 {'sv': 'I moskén finns ett särskilt rum för tvagning.', 'ja': 'モスクには{清|きよ}めのための{特別|とくべつ}な{部屋|へや}があります。'},
 {'sv': 'Efter tvagningen gick han in i det stora rummet för att be.', 'ja': '{清|きよ}めを{済|す}ませてから、{彼|かれ}は{礼拝|れいはい}するために{大|おお}きな{部屋|へや}に{入|はい}りました。'}])
fix('s.slöja.1', explanation={
 'sv': 'Många muslimska kvinnor bär slöja, till exempel ett tyg som täcker håret. Det finns olika sorters slöjor, och olika kvinnor gör olika val. Även nunnor bär ofta slöja.',
 'ja': '{多|おお}くのムスリムの{女性|じょせい}は、{髪|かみ}を{覆|おお}う{布|ぬの}などのヴェールをかぶります。ヴェールにはいろいろな{種類|しゅるい}があり、{女性|じょせい}によって{選|えら}び{方|かた}もさまざまです。{修道女|しゅうどうじょ}もヴェールをかぶることがよくあります。'})

reading = ('Ett besök i moskén', [
 'Klass 9B i Göteborg gör ett besök i en moské. Redan på långt håll ser de den höga minareten och den stora kupolen. Imamen Yusuf möter dem vid dörren.',
 '– Innan vi går in tar vi av oss skorna, säger han. Innanför dörren finns ett rum med vatten för tvagning. – Innan man ber tvättar man händerna, ansiktet och fötterna, förklarar Yusuf.',
 'I det stora rummet ligger en mjuk matta på golvet, och på väggarna finns vackra mönster. Det finns inga bilder av människor. Alla ber i samma riktning, mot Mecka. På fredagar kommer flera hundra personer till fredagsbönen, och då predikar imamen.',
 'Yusuf berättar om de fem pelarna: trosbekännelsen, att be fem gånger om dagen, att ge allmosa, att fasta en månad om året och att resa till Mecka. Fastan sker under ramadan, och månaden börjar när man ser den första smala biten av månen efter nymåne. I många länder ropar en böneutropare från minareten när det är dags att be. I Sverige har många i stället en app i mobilen.',
 'Amina i klassen är muslim. Hon har med sig sin egen bönematta och bär slöja. – I skolan finns ett rum där jag kan be, säger hon. – För mig handlar moskén mest om gemenskap. Efter besöket bjuder Yusuf på te och kakor.',
 ], [
 ch('q1', 'detail', 'Vad gör man innan man går in i moskén?', ['Tar av sig skorna', 'Tar på sig en hatt', 'Köper en biljett', 'Sjunger en sång'],
    '– Innan vi går in tar vi av oss skorna, säger han.',
    'モスクに{入|はい}る{前|まえ}に{靴|くつ}を{脱|ぬ}ぎます。'),
 ch('q2', 'detail', 'Vad finns det inte på väggarna i moskén?', ['Bilder av människor', 'Vackra mönster', 'Färger', 'Något alls'],
    'Det finns inga bilder av människor.',
    'モスクには{人|ひと}の{絵|え}がありません。'),
 ch('q3', 'usage', 'När börjar ramadan enligt texten?', ['När man ser den första smala biten av månen efter nymåne', 'Den första januari', 'När solen går upp', 'På fredagar'],
    'Fastan sker under ramadan, och månaden börjar när man ser den första smala biten av månen efter nymåne.',
    'ラマダンは、{新月|しんげつ}の{後|あと}に{最初|さいしょ}の{細|ほそ}い{月|つき}が{見|み}えたときに{始|はじ}まります。'),
 tf('q4', 'inference', 'I Sverige ropar alltid en böneutropare från minareten.', False,
    'I Sverige har många i stället en app i mobilen.',
    'スウェーデンでは、{代|か}わりに{携帯電話|けいたいでんわ}のアプリを{使|つか}う{人|ひと}が{多|おお}いです。'),
 tf('q5', 'detail', 'Amina kan be även när hon är i skolan.', True,
    '– I skolan finns ett rum där jag kan be, säger hon.',
    '{学校|がっこう}には、アミーナが{礼拝|れいはい}できる{部屋|へや}があります。'),
 ])
conv = ('Ni pratar om moskéer och andra religiösa byggnader som ni har besökt.',
 ['Har du varit i en moské eller i en annan religiös byggnad? Hur såg den ut?', 'Finns det ett rum för bön på din skola eller din arbetsplats?',
  'Vad tycker du är viktigt att tänka på när man besöker en religiös byggnad?', 'Har du fastat någon gång? Varför?'])
fo(263, 'moskeer-och-religiosa-praktiker', 'Moskéer och religiösa praktiker', 'モスクと{宗教的|しゅうきょうてき}な{慣習|かんしゅう}',
   'Lär dig berätta om ett besök i en moské och om islams fem pelare.',
   'モスクの{訪問|ほうもん}と、イスラム{教|きょう}の{五行|ごぎょう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['historia', 'religion', 'islam'],
   factSources=[
    ('De fem pelarna är trosbekännelsen (shahada), den rituella bönen fem gånger om dagen, allmosan (zakat), fastan under ramadan och vallfärden till Mecka (hajj).', 'Nationalencyklopedin, uppslagsordet islam', 'aldrig'),
    ('Före bönen gör man rituell tvagning av händer, mun, näsa, ansikte, armar och fötter. Man ber i riktning mot Mecka. Imamen leder bönen och predikar vid fredagsbönen.', 'Nationalencyklopedin, uppslagsorden salat och imam', 'aldrig'),
    ('Ramadan är den nionde månaden i den islamiska månkalendern. En ny månad börjar traditionellt när nymånens första skära syns.', 'Nationalencyklopedin, uppslagsorden ramadan och islamisk tideräkning', 'aldrig'),
    ('Klassens besök är en påhittad vardagsscen.', 'påhittad scen', 'aldrig')])
