import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.klimatavtal.1', explanation={
    'sv': 'Ett klimatavtal är en internationell överenskommelse om klimatet. Länderna lovar att minska sina utsläpp, att rapportera vad de gör och ibland att hjälpa fattigare länder. Det mest kända klimatavtalet kom till i Paris 2015. Ett äldre exempel är ett avtal från Kyoto i Japan från 1997.',
    'ja': '「klimatavtal」は{気候|きこう}についての{国際的|こくさいてき}な{取|と}り{決|き}めです。{各国|かっこく}は{排出|はいしゅつ}を{減|へ}らすこと、{取|と}り{組|く}みを{報告|ほうこく}すること、ときには{貧|まず}しい{国|くに}を{支援|しえん}することを{約束|やくそく}します。もっとも{有名|ゆうめい}なのは2015{年|ねん}にパリで{結|むす}ばれた{協定|きょうてい}で、{古|ふる}い{例|れい}には1997{年|ねん}の{京都|きょうと}での{協定|きょうてい}（{京都議定書|きょうとぎていしょ}）があります。'})
fix('s.klimattoppmöte.1', explanation={
    'sv': 'Varje år hålls ett stort klimattoppmöte inom FN, där nästan alla världens länder deltar. Det var på ett sådant möte i Paris 2015 som länderna kom överens om ett nytt klimatavtal. På ett klimattoppmöte förhandlar delegationerna ofta långt in på natten innan de kan enas om en slutlig text.',
    'ja': '{毎年|まいとし}、{国連|こくれん}の{枠組|わくぐ}みで{大|おお}きな{気候|きこう}サミットが{開|ひら}かれ、{世界|せかい}のほとんどの{国|くに}が{参加|さんか}します。2015{年|ねん}にパリで{開|ひら}かれたこのような{会議|かいぎ}で、{各国|かっこく}は{新|あたら}しい{気候協定|きこうきょうてい}に{合意|ごうい}しました。{各国|かっこく}の{代表団|だいひょうだん}は、{最終的|さいしゅうてき}な{文書|ぶんしょ}に{合意|ごうい}するまで、{夜遅|よるおそ}くまで{交渉|こうしょう}を{続|つづ}けることがよくあります。'})
reading = ('Från världens länder till den egna kommunen', [
 'På ett naturum vid en nationalpark i fjällen kan besökarna lära sig hur klimatet förändrar naturen. Snön kommer senare på hösten och försvinner tidigare på våren, och björkskogen växer allt högre upp på fjällen. Sådana förändringar går inte att stoppa av ett enda land. Därför behövs ett klimatavtal mellan länderna.',
 'Varje år hålls ett klimattoppmöte inom FN. Det viktigaste avtalet hittills är Parisavtalet. Där lovade nästan alla länder att hålla uppvärmningen väl under två grader och helst under 1,5 grader. Varje land bestämmer själv hur mycket det ska minska sina utsläpp, men det måste rapportera vad det gör.',
 'En svår fråga är vem som ska göra mest. Industriländerna har släppt ut stora mängder växthusgaser under mer än hundra år. De fattigaste länderna har släppt ut mycket lite, men drabbas ofta hårdast av torka och översvämningar. Klimaträttvisa är tanken att kostnaderna ska fördelas rättvist. Därför finns det klimatfinansiering, pengar som rika länder ger till fattigare länder för att minska utsläppen och klara ett varmare klimat.',
 'Inom EU finns ett system för utsläppshandel. Stora företag, som stålverk och kraftverk, måste ha en utsläppsrätt för varje ton koldioxid de släpper ut. Rätterna kan köpas och säljas. Varje år finns det färre utsläppsrätter, så priset stiger och det lönar sig att släppa ut mindre.',
 'Till sist blir klimatpolitiken lokal. När en exploatör vill bygga vindkraft eller nya bostäder, måste kommunen väga klimatet mot naturen och mot dem som bor i närheten.'],
 [ch('q1', 'detail', 'Vad kan man se i fjällen när klimatet blir varmare, enligt texten?', ['Björkskogen växer allt högre upp', 'Snön kommer tidigare på hösten', 'Det blir färre besökare', 'Fjällen blir högre'],
     'Snön kommer senare på hösten och försvinner tidigare på våren, och björkskogen växer allt högre upp på fjällen.', '{雪|ゆき}は{秋|あき}に{遅|おそ}く{降|ふ}り、{春|はる}に{早|はや}くとけ、シラカバの{森|もり}はどんどん{高|たか}いところまで{広|ひろ}がっています。'),
  tf('q2', 'detail', 'I Parisavtalet bestämmer varje land själv hur mycket det ska minska sina utsläpp.', True,
     'Varje land bestämmer själv hur mycket det ska minska sina utsläpp, men det måste rapportera vad det gör.', 'パリ{協定|きょうてい}では、{各国|かっこく}が{排出|はいしゅつ}をどれだけ{減|へ}らすかを{自分|じぶん}で{決|き}めますが、{報告|ほうこく}しなければなりません。'),
  ch('q3', 'usage', 'Vad är klimatfinansiering?', ['Pengar från rika länder till fattigare länder', 'Ett pris på varje ton koldioxid', 'Ett möte inom FN', 'Pengar som företag får för att släppa ut mer'],
     'Därför finns det klimatfinansiering, pengar som rika länder ger till fattigare länder för att minska utsläppen och klara ett varmare klimat.', '{気候資金|きこうしきん}とは、{豊|ゆた}かな{国|くに}が{貧|まず}しい{国|くに}に{出|だ}すお{金|かね}のことです。'),
  ch('q4', 'inference', 'Varför lönar det sig för företag att släppa ut mindre?', ['Utsläppsrätterna blir färre och dyrare', 'De får pengar från FN', 'Kommunen bestämmer det', 'Koldioxid är förbjudet'],
     'Varje år finns det färre utsläppsrätter, så priset stiger och det lönar sig att släppa ut mindre.', '{排出枠|はいしゅつわく}が{毎年|まいとし}{減|へ}るので{値段|ねだん}が{上|あ}がり、{排出|はいしゅつ}を{減|へ}らすほうが{得|とく}になります。'),
  tf('q5', 'inference', 'De länder som har släppt ut minst drabbas ofta minst av klimatförändringarna.', False,
     'De fattigaste länderna har släppt ut mycket lite, men drabbas ofta hårdast av torka och översvämningar.', 'もっとも{貧|まず}しい{国|くに}は{排出|はいしゅつ}がとても{少|すく}ないのに、{干|かん}ばつや{洪水|こうずい}でいちばん{大|おお}きな{被害|ひがい}を{受|う}けることが{多|おお}いです。')])
conv = ('Ni pratar om internationella klimatavtal och om rättvisa mellan länder.',
 ['Vad tycker du är det svåraste med att få alla länder att enas om klimatet?', 'Vilka länder borde betala mest för klimatet? Varför?',
  'Har du varit på ett naturum eller ett liknande besökscenter i Japan?', 'Vad gör din kommun för klimatet?'])
fd(525, 'klimatavtal', 'Klimatavtal', '{気候協定|きこうきょうてい}',
   'Lär dig förklara hur världens länder samarbetar om klimatet, varför frågan om rättvisa är svår och hur utsläppshandel fungerar.',
   '{世界|せかい}の{国|くに}ぐにが{気候|きこう}についてどのように{協力|きょうりょく}しているか、{公平|こうへい}さの{問題|もんだい}がなぜ{難|むずか}しいか、{排出量取引|はいしゅつりょうとりひき}がどう{働|はたら}くかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['klimat', 'politik'])
