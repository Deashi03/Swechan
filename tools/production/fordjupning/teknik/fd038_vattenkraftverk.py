import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fallhöjd.1', defSv='Hur många meter vattnet faller från ett högre ställe till ett lägre.',
 defJa='{水|みず}が{高|たか}いところから{低|ひく}いところへ{何|なん}メートル{落|お}ちるか。',
 examples=[{'sv': 'Vid kraftverket har vattnet en fallhöjd på 30 meter.', 'ja': 'その{発電所|はつでんしょ}では、{水|みず}の{落差|らくさ}は30メートルです。'},
           {'sv': 'Ju större fallhöjd, desto mer el kan man göra.', 'ja': '{落差|らくさ}が{大|おお}きいほど、たくさんの{電気|でんき}を{作|つく}れます。'}])
fix('s.turbin.1', explanation={
 'sv': 'Turbinen sitter ihop med en maskin som gör el, så att de snurrar tillsammans. I ett vattenkraftverk är det vatten som driver turbinen, i ett kraftverk som använder vinden är det vinden, och i många andra kraftverk är det ånga.',
 'ja': 'タービンは{電気|でんき}を{作|つく}る{機械|きかい}とつながっていて、{一緒|いっしょ}に{回|まわ}ります。{水力発電所|すいりょくはつでんしょ}では{水|みず}が、{風|かぜ}を{使|つか}う{発電所|はつでんしょ}では{風|かぜ}が、ほかの{多|おお}くの{発電所|はつでんしょ}では{蒸気|じょうき}がタービンを{回|まわ}します。'})
fix('s.generator.1', usageNote={'sv': 'En generator gör el av rörelse. En motor som går på el gör tvärtom: den gör rörelse av el.',
 'ja': '{発電機|はつでんき}は{動|うご}きから{電気|でんき}を{作|つく}ります。{電気|でんき}で{動|うご}くモーターはその{逆|ぎゃく}で、{電気|でんき}から{動|うご}きを{作|つく}ります。'})
fix('s.vårflod.1', examples=[
 {'sv': 'Vårfloden var stor i år, eftersom det kom mycket snö under vintern.', 'ja': '{冬|ふゆ}にたくさん{雪|ゆき}が{降|ふ}ったので、{今年|ことし}の{春|はる}の{雪解|ゆきど}け{増水|ぞうすい}は{大|おお}きかったです。'},
 {'sv': 'Under vårfloden rinner vattnet i älven mycket fort.', 'ja': '{春|はる}の{雪解|ゆきど}け{増水|ぞうすい}のときは、{川|かわ}の{水|みず}がとても{速|はや}く{流|なが}れます。'}])
fix('s.fisktrappa.1', explanation={
 'sv': 'En fisktrappa byggs vid en damm eller ett kraftverk, där fiskar annars inte kan komma förbi. Vattnet rinner ner genom små bassänger, och fiskarna kan hoppa eller simma från den ena till den andra. Det är viktigt för fiskar som laxen, som vandrar uppför älvarna för att lägga ägg.',
 'ja': '「fisktrappa」は、{魚|さかな}がそのままでは{通|とお}れないダムや{発電所|はつでんしょ}のそばに{作|つく}られます。{水|みず}は{小|ちい}さな{水槽|すいそう}を{順|じゅん}に{流|なが}れ{下|くだ}り、{魚|さかな}は{一|ひと}つから{次|つぎ}へと{跳|と}んだり{泳|およ}いだりして{進|すす}みます。{卵|たまご}を{産|う}むために{川|かわ}をさかのぼるサケなどの{魚|さかな}にとって{大切|たいせつ}です。'})
reading = ('El från älvarna', [
 'Vattenkraft är en av de viktigaste energikällorna i Sverige och står för en stor del av landets elproduktion. Vattenkraften är förnybar, eftersom regn och snö hela tiden ger nytt vatten till älvarna. Den släpper inte heller ut några gaser som påverkar klimatet när den är byggd.',
 'I ett vattenkraftverk bygger man en damm i en älv. Bakom dammen samlas vatten, som sedan släpps ner genom ett rör till en turbin. Vattnet trycker på turbinens blad, och turbinen börjar snurra. Turbinen sitter ihop med en generator, som gör el när den snurrar.',
 'Hur mycket el man kan få beror på två saker: hur mycket vatten som rinner genom turbinen och hur högt det faller. Skillnaden i höjd kallas fallhöjd. Ju större fallhöjd, desto mer kraft har vattnet. På våren kommer vårfloden, när snön smälter i fjällen. Då sparar man mycket vatten bakom dammarna, så att det räcker till vintern, när man behöver mest el.',
 'Den stora utbyggnaden av vattenkraften skedde under 1900-talet, särskilt på 1950- och 1960-talen. Den gav billig el, men den ändrade också naturen. Fiskar som lax kan inte simma förbi en damm. Därför bygger man en fisktrappa, en rad små bassänger som trappsteg, så att fiskarna kan ta sig upp. Fyra stora älvar i norr är i dag skyddade mot utbyggnad.',
 'De flesta stora vattenkraftverken ligger i norra Sverige, medan de flesta människorna bor i söder. Därför är Sverige delat i fyra elområden, och elen är ofta dyrare i söder. I dag byggs det mycket vindkraft. Eftersom det inte blåser hela tiden är vattenkraften viktig: man kan spara vatten när det blåser mycket och göra mer el när det är stilla.'],
 [ch('q1', 'detail', 'Vad gör generatorn i ett vattenkraftverk?', ['Den gör el när den snurrar', 'Den samlar vatten', 'Den hjälper fiskar förbi dammen', 'Den mäter fallhöjden'],
     'Turbinen sitter ihop med en generator, som gör el när den snurrar.', 'タービンは{発電機|はつでんき}とつながっていて、{発電機|はつでんき}が{回|まわ}ると{電気|でんき}が{作|つく}られます。'),
  tf('q2', 'detail', 'Laxen kan simma förbi en damm utan hjälp.', False,
     'Fiskar som lax kan inte simma förbi en damm.', 'サケなどの{魚|さかな}はダムを{泳|およ}いで{越|こ}えることができないので、{魚道|ぎょどう}が{必要|ひつよう}です。'),
  ch('q3', 'usage', 'Vilket ord passar? Sol, vind och vatten är … energikällor.', ['förnybara', 'dyra', 'farliga', 'gamla'],
     'Vattenkraften är förnybar, eftersom regn och snö hela tiden ger nytt vatten till älvarna.', '「förnybar（{再生可能|さいせいかのう}な）」は、いつも{新|あたら}しく{生|う}まれるのでなくならないという{意味|いみ}です。'),
  tf('q4', 'inference', 'Med samma mängd vatten ger en stor fallhöjd mer el än en liten.', True,
     'Ju större fallhöjd, desto mer kraft har vattnet.', '{落差|らくさ}が{大|おお}きいほど{水|みず}の{力|ちから}が{強|つよ}くなるので、{同|おな}じ{量|りょう}の{水|みず}でもたくさん{発電|はつでん}できます。'),
  ch('q5', 'inference', 'Varför är vattenkraften viktig när det byggs mer vindkraft?', ['Man kan spara vatten när det blåser och göra el när det är stilla', 'Vindkraft behöver vatten för att snurra', 'Vattenkraft är billigare att bygga', 'Vindkraft finns bara i söder'],
     'Eftersom det inte blåser hela tiden är vattenkraften viktig: man kan spara vatten när det blåser mycket och göra mer el när det är stilla.', '{風|かぜ}はいつも{吹|ふ}くわけではないので、{風|かぜ}が{強|つよ}いときは{水|みず}をためておき、{風|かぜ}がないときに{水力|すいりょく}でたくさん{発電|はつでん}できます。')])
conv = ('Ni pratar om var el kommer ifrån i Sverige och i Japan.',
 ['Var kommer elen ifrån där du har bott?', 'Har du sett ett vattenkraftverk eller en damm? Var?',
  'Vad tycker du är viktigast: billig el eller att naturen inte ändras?', 'Vet du vilket elområde du bor i? Hur märks det?'])
fd(38, 'vattenkraftverk', 'Vattenkraftverk', '{水力発電所|すいりょくはつでんしょ}',
   'Lär dig förklara hur ett vattenkraftverk gör el, vad som avgör hur mycket el det ger och hur vattenkraften påverkar naturen och elpriset.',
   '{水力発電所|すいりょくはつでんしょ}がどのように{電気|でんき}を{作|つく}るか、{発電量|はつでんりょう}を{決|き}めるもの、そして{水力発電|すいりょくはつでん}が{自然|しぜん}や{電気料金|でんきりょうきん}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'vattenkraft'])
