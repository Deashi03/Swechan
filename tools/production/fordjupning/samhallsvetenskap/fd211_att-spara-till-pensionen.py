import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.privat-pensionssparande.1', defSv='Pengar som man själv sparar till sin pension, förutom den allmänna pensionen och pensionen från arbetsgivaren.', explanation={
 'sv': 'Privat pensionssparande är det som man sparar själv till pensionen. Förr kunde man göra avdrag i deklarationen för ett särskilt pensionssparande, men det går inte längre för de flesta. I dag sparar många i stället i fonder på ett investeringssparkonto. Det är frivilligt, men kan vara viktigt för den som har låg lön eller inte får någon pension från arbetsgivaren.',
 'ja': '「privat pensionssparande」は、{年金|ねんきん}のために{自分|じぶん}で{貯|た}めるお{金|かね}です。{以前|いぜん}は{特別|とくべつ}な{年金貯蓄|ねんきんちょちく}を{確定申告|かくていしんこく}で{控除|こうじょ}できましたが、{今|いま}はほとんどの{人|ひと}にはできません。{今|いま}は{多|おお}くの{人|ひと}が、{代|か}わりに{投資貯蓄口座|とうしちょちくこうざ}でファンドに{貯|た}めています。{任意|にんい}ですが、{給料|きゅうりょう}が{低|ひく}い{人|ひと}や{企業年金|きぎょうねんきん}がない{人|ひと}には{大切|たいせつ}なことがあります。'})
fix('s.pensionskapital.1', explanation={
 'sv': 'Pensionskapital är summan av allt som har sparats till ens pension, i den allmänna pensionen, i pensionen från arbetsgivaren och privat. När man går i pension delas pensionskapitalet upp på de år som man väntas leva. Därför får den som går i pension senare lite mer pengar varje månad.',
 'ja': '「pensionskapital」は、{公的年金|こうてきねんきん}、{企業年金|きぎょうねんきん}、{個人|こじん}の{貯蓄|ちょちく}で{年金|ねんきん}のために{貯|た}めたお{金|かね}の{合計|ごうけい}です。{退職|たいしょく}すると、{年金資産|ねんきんしさん}はこれから{生|い}きると{予想|よそう}される{年数|ねんすう}に{分|わ}けて{支払|しはら}われます。そのため、{遅|おそ}く{年金|ねんきん}を{受|う}け{取|と}り{始|はじ}める{人|ひと}ほど、{毎月|まいつき}の{額|がく}が{少|すこ}し{多|おお}くなります。'})
fix('s.livsvarig.1', explanation={
 'sv': 'Livsvarig betyder att något pågår hela livet. En livsvarig pension betalas ut varje månad så länge man lever, hur gammal man än blir. Den allmänna pensionen är alltid livsvarig. En pension från arbetsgivaren kan ibland vara tidsbegränsad, till exempel betalas ut i bara tio år.',
 'ja': '「livsvarig」は、{一生|いっしょう}{続|つづ}くという{意味|いみ}です。{終身年金|しゅうしんねんきん}は、{何歳|なんさい}まで{生|い}きても、{生|い}きている{限|かぎ}り{毎月|まいつき}{支払|しはら}われます。{公的年金|こうてきねんきん}はいつも{終身|しゅうしん}です。{企業年金|きぎょうねんきん}は、たとえば10{年間|ねんかん}だけというように、{期間|きかん}が{限|かぎ}られていることもあります。'})
fix('s.efterlevandeskydd.1', explanation={
 'sv': 'Efterlevande är de som lever kvar när någon dör, till exempel make, maka, sambo och barn. Ett efterlevandeskydd gör att pensionspengarna går till dem i stället för att stanna i systemet. Man kan ofta välja efterlevandeskydd i pensionen från arbetsgivaren och i premiepensionen, men då blir ens egen pension lite lägre.',
 'ja': '「efterlevande」とは、{誰|だれ}かが{亡|な}くなったときに{残|のこ}された{人|ひと}、たとえば{配偶者|はいぐうしゃ}、{同棲|どうせい}パートナー、{子|こ}どものことです。{遺族保障|いぞくほしょう}があると、{年金|ねんきん}のお{金|かね}が{制度|せいど}に{残|のこ}らず、その{人|ひと}たちに{渡|わた}ります。{企業年金|きぎょうねんきん}や{積立年金|つみたてねんきん}では、よく{遺族保障|いぞくほしょう}を{選|えら}べますが、その{場合|ばあい}{自分|じぶん}の{年金|ねんきん}は{少|すこ}し{減|へ}ります。'})
fix('s.pensionsspara.1', examples=[
 {'sv': 'Hon började pensionsspara när hon var 25.', 'ja': '{彼女|かのじょ}は25{歳|さい}のときに{年金|ねんきん}のための{貯蓄|ちょちく}を{始|はじ}めました。'},
 {'sv': 'Många pensionssparar genom att lägga in lite pengar i en fond varje månad.', 'ja': '{多|おお}くの{人|ひと}は、{毎月|まいつき}{少|すこ}しずつファンドにお{金|かね}を{入|い}れて、{年金|ねんきん}のために{貯蓄|ちょちく}しています。'}])
reading = ('Pensionen – ett sparande för hela livet', [
 'Den allmänna pensionen är livsvarig. Den betalas ut varje månad så länge man lever, hur gammal man än blir. Pengarna kommer från pensionsavgiften, som betalas in på lönen. En liten del av avgiften går till premiepensionen. De pengarna placeras i fonder, och man kan själv välja vilka fonder. Den som inte väljer får pengarna i ett statligt alternativ.',
 'Många får också pension från sin arbetsgivare. Ändå väljer allt fler att pensionsspara själv, till exempel genom att lägga in lite pengar i en fond varje månad. Ett privat pensionssparande kan vara särskilt viktigt för den som har låg lön eller eget företag. Ju tidigare man börjar, desto mer hinner pengarna växa.',
 'Alla pengar som man har sparat till sin pension kallas tillsammans pensionskapital. När man går i pension delas pensionskapitalet upp på de år som man väntas leva. Därför får den som går i pension senare lite mer pengar varje månad. Riktåldern visar vid vilken ålder man behöver gå i pension för att få en rimlig pension. År 2026 är den 67 år, och den kan höjas i framtiden eftersom vi lever längre.',
 'Den som vill veta hur stor pensionen kan bli kan göra en pensionsprognos på nätet. Prognosen är bara ungefärlig, eftersom ingen vet hur lönen och fonderna kommer att utvecklas. Den som har barn kan också välja efterlevandeskydd. Då går pengarna till familjen om man dör, men den egna pensionen blir lite lägre.',
 'Sparandet påverkas också av räntan. Riksbanken bestämmer styrräntan för att inflationen ska ligga nära två procent. Efter en räntehöjning blir lån dyrare, men den som sparar på ett konto får mer. För pensionssparande i fonder spelar räntan också roll, eftersom aktiekurserna ofta går ner när räntan går upp.'],
 [ch('q1', 'detail', 'Vad är riktåldern år 2026?', ['67 år', '65 år', '60 år', '70 år'],
     'År 2026 är den 67 år, och den kan höjas i framtiden eftersom vi lever längre.', '2026{年|ねん}の{目安年齢|めやすねんれい}は67{歳|さい}で、{将来|しょうらい}{上|あ}がる{可能性|かのうせい}があります。'),
  tf('q2', 'detail', 'Den allmänna pensionen slutar betalas ut när man fyller 85.', False,
     'Den betalas ut varje månad så länge man lever, hur gammal man än blir.', '{公的年金|こうてきねんきん}は、{何歳|なんさい}になっても、{生|い}きている{限|かぎ}り{毎月|まいつき}{支払|しはら}われます。'),
  ch('q3', 'usage', 'Hur kan man ta reda på ungefär hur stor pensionen blir?', ['Göra en pensionsprognos', 'Välja efterlevandeskydd', 'Höja styrräntan', 'Göra en räntehöjning'],
     'Den som vill veta hur stor pensionen kan bli kan göra en pensionsprognos på nätet.', '{年金|ねんきん}がどのくらいになるか{知|し}りたい{人|ひと}は、ネットで{年金見込額|ねんきんみこみがく}を{試算|しさん}できます。'),
  tf('q4', 'inference', 'Den som väljer efterlevandeskydd får själv något mindre i pension.', True,
     'Då går pengarna till familjen om man dör, men den egna pensionen blir lite lägre.', '{遺族保障|いぞくほしょう}を{選|えら}ぶと、{自分|じぶん}の{年金|ねんきん}は{少|すこ}し{減|へ}ります。'),
  ch('q5', 'inference', 'Varför får den som går i pension senare mer pengar varje månad?', ['Pensionskapitalet delas på färre år', 'Riksbanken höjer räntan', 'Premiepensionen försvinner', 'Man får efterlevandeskydd'],
     'När man går i pension delas pensionskapitalet upp på de år som man väntas leva.', '{年金資産|ねんきんしさん}は、これから{生|い}きると{予想|よそう}される{年数|ねんすう}に{分|わ}けられます。{遅|おそ}く{始|はじ}めれば{年数|ねんすう}が{少|すく}ないので、{毎月|まいつき}の{額|がく}が{多|おお}くなります。')])
conv = ('Ni pratar om pension och sparande.',
 ['När tycker du att man ska börja pensionsspara?', 'Skulle du hellre välja fonder själv eller låta staten välja? Varför?',
  'Hur fungerar pensionen i Japan, jämfört med i Sverige?', 'Vid vilken ålder skulle du vilja gå i pension?'])
fd(211, 'att-spara-till-pensionen', 'Att spara till pensionen', '{年金|ねんきん}のための{貯蓄|ちょちく}',
   'Lär dig förstå hur den svenska pensionen byggs upp, vilka val du själv kan göra och hur räntan påverkar ditt sparande.',
   'スウェーデンの{年金|ねんきん}がどのように{積|つ}み{上|あ}がるか、{自分|じぶん}でどんな{選択|せんたく}ができるか、そして{金利|きんり}が{貯蓄|ちょちく}にどう{影響|えいきょう}するかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'pension'],
   factSources=[('Riktåldern för pension är 67 år 2026', 'Pensionsmyndigheten', 'årligen'), ('Riksbankens inflationsmål är två procent', 'Riksbanken', 'årligen')])
