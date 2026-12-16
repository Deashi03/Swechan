import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.magsyra.1', explanation={
 'sv': 'Magsyra är en mycket sur vätska som magsäcken gör. Den hjälper till att bryta ner maten och dödar många bakterier som man får i sig. Magsäcken skyddar sig själv mot syran, men om syran kommer upp i halsen känns det som att det bränner i bröstet. Det kallas halsbränna.',
 'ja': '「magsyra（{胃酸|いさん}）」は、{胃|い}が{作|つく}るとても{酸性|さんせい}の{強|つよ}い{液体|えきたい}です。{食|た}べ{物|もの}の{分解|ぶんかい}を{助|たす}け、{体|からだ}に{入|はい}った{多|おお}くの{細菌|さいきん}を{殺|ころ}します。{胃|い}は{自分|じぶん}を{酸|さん}から{守|まも}っていますが、{酸|さん}がのどのほうに{上|あ}がってくると、{胸|むね}が{焼|や}けるように{感|かん}じます。これを「halsbränna（{胸|むね}やけ）」と{言|い}います。'})
fix('s.surt-regn.1', defSv='Regn som har blivit surt av smutsig luft från till exempel fabriker, bilar och kraftverk som eldar kol.',
 explanation={'sv': 'Surt regn uppstår när gaser och andra ämnen från fabriker, bilar och kraftverk som eldar kol kommer ut i luften och blandas med regnet. På 1970- och 1980-talen skadade det sura regnet många sjöar och skogar i Sverige, och man började sprida kalk i sjöarna. Surt regn löser också upp kalksten och marmor, så att gamla statyer och byggnader långsamt förstörs.',
  'ja': '{酸性雨|さんせいう}は、{工場|こうじょう}や{車|くるま}、{石炭|せきたん}を{燃|も}やす{発電所|はつでんしょ}から{出|で}たガスなどが{空気|くうき}の{中|なか}で{雨|あめ}と{混|ま}ざってできます。1970{年代|ねんだい}と1980{年代|ねんだい}には、スウェーデンの{多|おお}くの{湖|みずうみ}や{森|もり}が{酸性雨|さんせいう}の{被害|ひがい}を{受|う}け、{湖|みずうみ}に{石灰|せっかい}をまくようになりました。{酸性雨|さんせいう}は{石灰岩|せっかいがん}や{大理石|だいりせき}も{溶|と}かすので、{古|ふる}い{像|ぞう}や{建物|たてもの}が{少|すこ}しずつ{傷|いた}んでいきます。'})
fix('s.försurning.1', examples=[
 {'sv': 'Försurning gör att fiskar dör i sjöarna.', 'ja': '{酸性化|さんせいか}のせいで、{湖|みずうみ}の{魚|さかな}が{死|し}んでしまいます。'},
 {'sv': 'Man sprider kalk i sjöarna för att motverka försurningen.', 'ja': '{酸性化|さんせいか}を{防|ふせ}ぐために、{湖|みずうみ}に{石灰|せっかい}をまきます。'}])
reading = ('Hur surt är det?', [
 'Det finns flera sätt att ta reda på hur sur en lösning är. Ett lätt sätt är lackmuspapper, ett litet papper med en indikator. Papperet blir rött i en sur lösning och blått i en basisk. Det visar alltså bara om lösningen är sur eller basisk, inte hur sur den är.',
 'Man kan också göra en indikator av rödkål. Man kokar bladen i vatten och häller av den lila saften. Saften får olika färger vid olika pH-värden, från rött i mycket sura lösningar till grönt och gult i mycket basiska. Med en pH-mätare får man i stället ett exakt tal. Man sätter ner mätaren i vätskan och läser av siffrorna.',
 'När man mäter är det bra att jämföra med destillerat vatten. Det är rent vatten utan salter och har pH-värdet 7. Många drycker är betydligt surare. En läskedryck har ofta ett pH-värde mellan 2 och 3. Syran kan lösa upp tandemaljen, särskilt om man dricker läsk ofta.',
 'I kroppen finns en ännu starkare syra. Magsyran har ett pH-värde på ungefär 1 till 2. Den hjälper till att bryta ner maten och dödar många bakterier.',
 'Inte ens regnvatten är helt neutralt. Det tar upp lite koldioxid från luften och får ett pH-värde på ungefär 5,6. Surt regn är ännu surare, eftersom det har blandats med gaser från fabriker, bilar och kraftverk. På 1900-talet ledde surt regn till försurning av många sjöar i Sverige, och fiskar dog. Därför började man sprida kalk i sjöarna.'],
 [ch('q1', 'detail', 'Vad visar lackmuspapper?', ['Om en lösning är sur eller basisk', 'Exakt hur sur en lösning är', 'Hur varm en lösning är', 'Hur mycket salt det finns i en lösning'],
     'Det visar alltså bara om lösningen är sur eller basisk, inte hur sur den är.', 'リトマス{紙|し}がわかるのは、{溶液|ようえき}が{酸性|さんせい}か{塩基性|えんきせい}かだけで、どのくらい{酸性|さんせい}かはわかりません。'),
  tf('q2', 'detail', 'Destillerat vatten har pH-värdet 7.', True,
     'Det är rent vatten utan salter och har pH-värdet 7.', '{蒸留水|じょうりゅうすい}は{塩類|えんるい}を{含|ふく}まない{純粋|じゅんすい}な{水|みず}で、pHは7です。'),
  ch('q3', 'inference', 'Varför kan det vara dåligt för tänderna att dricka läsk ofta?', ['Syran kan lösa upp tandemaljen', 'Läsk är basisk', 'Läsk har pH-värdet 7', 'Läsk innehåller magsyra'],
     'Syran kan lösa upp tandemaljen, särskilt om man dricker läsk ofta.', 'ソフトドリンクの{酸|さん}は{歯|は}のエナメル{質|しつ}を{溶|と}かすことがあります。よく{飲|の}む{場合|ばあい}は{特|とく}にそうです。'),
  ch('q4', 'usage', 'Vad kallas det när en sjö blir surare än förut?', ['Försurning', 'Surt regn', 'Regnvatten', 'Magsyra'],
     'På 1900-talet ledde surt regn till försurning av många sjöar i Sverige, och fiskar dog.', '{湖|みずうみ}などが{前|まえ}より{酸性|さんせい}になることを「försurning（{酸性化|さんせいか}）」と{言|い}います。'),
  tf('q5', 'inference', 'Vanligt regnvatten är lite surt även när luften är ren.', True,
     'Det tar upp lite koldioxid från luften och får ett pH-värde på ungefär 5,6.', '{雨水|あまみず}は{空気|くうき}の{中|なか}の{二酸化炭素|にさんかたんそ}を{少|すこ}し{取|と}り{込|こ}むので、pHは{約|やく}5.6になります。')])
conv = ('Ni pratar om att mäta pH och om sura saker i vardagen och naturen.',
 ['Har du gjort ett försök med rödkål eller lackmuspapper någon gång?', 'Hur ofta dricker du läsk, och tänker du på tänderna?',
  'Finns det problem med surt regn i Japan?', 'Vad kan man göra för att skydda sjöar och skogar mot försurning?'])
fd(32, 'mata-ph-i-vardagen-och-naturen', 'Mäta pH i vardagen och naturen', '{日常|にちじょう}と{自然|しぜん}の{中|なか}でpHを{測|はか}る',
   'Lär dig förklara olika sätt att mäta hur sur en lösning är och hur sura ämnen påverkar kroppen, tänderna och naturen.',
   '{溶液|ようえき}がどのくらい{酸性|さんせい}かを{測|はか}るいろいろな{方法|ほうほう}と、{酸性|さんせい}の{物質|ぶっしつ}が{体|からだ}や{歯|は}、{自然|しぜん}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kemi', 'syror och baser', 'miljö'])
