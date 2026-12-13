import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.hushållsekonomi.1',
    examples=[{'sv': 'Efter flytten blev hushållsekonomin bättre.', 'ja': '{引|ひ}っ{越|こ}しの{後|あと}、{家計|かけい}が{良|よ}くなりました。'},
              {'sv': 'Kommunen kan ge råd om hushållsekonomi.', 'ja': '{市町村|しちょうそん}は{家計|かけい}について{助言|じょげん}をしてくれます。'}],
    explanation={'sv': 'Hushållsekonomi handlar om pengarna i ett hem: hur mycket pengar familjen får in, vilka utgifter den har och om pengarna räcker. Den som har problem med sin hushållsekonomi kan få råd från kommunen.',
                 'ja': '「hushållsekonomi」は{家庭|かてい}のお{金|かね}のことで、{家族|かぞく}にどれだけお{金|かね}が{入|はい}り、どんな{支出|ししゅつ}があり、お{金|かね}が{足|た}りているかを{表|あらわ}します。{家計|かけい}に{困|こま}っている{人|ひと}は、{市町村|しちょうそん}から{助言|じょげん}を{受|う}けられます。'})
fix('s.disponibel-inkomst.1',
    explanation={'sv': 'Disponibel inkomst är det som finns kvar när man har betalat skatten och fått sina bidrag. Det är de pengarna som familjen kan använda till boende, mat och annat.',
                 'ja': '「disponibel inkomst」は、{税金|ぜいきん}を{払|はら}い、{手当|てあて}を{足|た}した{後|あと}に{残|のこ}るお{金|かね}です。{家族|かぞく}が{住居|じゅうきょ}や{食費|しょくひ}などに{使|つか}えるのはこのお{金|かね}です。「disponibel」は「{自由|じゆう}に{使|つか}える」という{意味|いみ}です。'})
fix('s.fast-utgift.1', defSv='En utgift som är ungefär lika stor varje månad, till exempel hyra eller telefon.',
    defJa='{家賃|やちん}や{電話代|でんわだい}のように、{毎月|まいつき}ほぼ{同|おな}じ{額|がく}の{支出|ししゅつ}。')
reading = ('Var tar pengarna vägen?', [
 'Lena och Per har två barn och bor i en lägenhet i Örebro. De vill få bättre koll på sin hushållsekonomi. En kväll sätter de sig vid köksbordet och skriver upp alla pengar som kommer in och alla utgifter.',
 'Familjens viktigaste inkomstkälla är lönerna. De får också barnbidrag, som är ett bidrag till alla barnfamiljer. Ibland har Per en extrainkomst när han jobbar extra i en butik på helgen. När de har betalat skatten har familjen en disponibel inkomst på ungefär 45 000 kronor i månaden.',
 'Sedan går de igenom utgifterna. Hyran och elen är den största fasta utgiften. Andra fasta utgifter är telefon och busskort. Mat, kläder och fritid är rörliga utgifter.',
 'Där ser de att de spenderar mer än de trodde. De lägger pengar på mat som de köper på vägen hem nästan varje dag. Maten har också blivit dyrare, och de senaste månaderna har familjen gått minus. Räkningarna har de betalat, men de har tagit av pengarna som de hade sparat.',
 '– Om vi handlar mat en gång i veckan och skriver en lista kan vi gå plus igen, säger Lena. Per håller med. – Jag vill gärna ha lite pengar sparade, säger han, så att vi klarar oss om något händer.'],
 [ch('q1', 'detail', 'Vad är familjens viktigaste inkomstkälla?', ['Lönerna', 'Barnbidraget', 'Butiken', 'Pengarna som de har sparat'],
     'Familjens viktigaste inkomstkälla är lönerna.', '{一番|いちばん}{大切|たいせつ}な{収入源|しゅうにゅうげん}は{二人|ふたり}の{給料|きゅうりょう}です。'),
  ch('q2', 'usage', 'Vilken av de här är en rörlig utgift för familjen?', ['Kläder', 'Hyran', 'Busskortet', 'Telefonen'],
     'Mat, kläder och fritid är rörliga utgifter.', '{食費|しょくひ}、{衣服|いふく}、{娯楽|ごらく}が{変動費|へんどうひ}です。'),
  ch('q3', 'inference', 'Varför har familjen gått minus de senaste månaderna?', ['De spenderar mer än de trodde, och maten har blivit dyrare.', 'De har slutat betala räkningarna.', 'Per har förlorat jobbet.', 'Hyran har blivit dubbelt så hög.'],
     'Maten har också blivit dyrare, och de senaste månaderna har familjen gått minus.', '{思|おも}ったよりお{金|かね}を{使|つか}っていて、{食料品|しょくりょうひん}も{高|たか}くなったからです。'),
  tf('q4', 'detail', 'Familjen har slutat betala sina räkningar.', False,
     'Räkningarna har de betalat, men de har tagit av pengarna som de hade sparat.', '{請求書|せいきゅうしょ}は{払|はら}っていますが、{貯金|ちょきん}を{使|つか}いました。'),
  tf('q5', 'inference', 'Lena tror att det hjälper att planera hur de handlar mat.', True,
     '– Om vi handlar mat en gång i veckan och skriver en lista kan vi gå plus igen, säger Lena.', 'レーナは、{週|しゅう}に{一回|いっかい}リストを{作|つく}って{買|か}い{物|もの}をすれば、{黒字|くろじ}に{戻|もど}れると{考|かんが}えています。')])
conv = ('Ni pratar om inkomster och utgifter i ett hushåll.',
 ['Vilka fasta utgifter har man i ett vanligt hushåll i Sverige?', 'Vad lägger du mest pengar på varje månad?',
  'Vad kan man göra om man går minus flera månader i rad?', 'Är det vanligt att ha en extrainkomst i ditt land?'])
vd(79, 'familjens-pengar', 'Familjens pengar varje månad', '{家族|かぞく}の{毎月|まいつき}のお{金|かね}',
   'Lär dig prata om vad ett hushåll får in och betalar ut varje månad, och om hur man kan spara när pengarna inte räcker.',
   '{家庭|かてい}に{毎月|まいつき}{入|はい}るお{金|かね}と{出|で}ていくお{金|かね}について{話|はな}し、お{金|かね}が{足|た}りないときにどう{節約|せつやく}できるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'ekonomi', 'privatekonomi'],
   factSources=[('Barnbidrag betalas ut för alla barn som bor i Sverige, utan ansökan, till och med det kvartal då barnet fyller 16 år.', 'Försäkringskassan: Barnbidrag', 'årligen'),
                ('Kommunen ger råd om hushållsekonomi (budget- och skuldrådgivning).', 'Socialtjänstlagen; Konsumentverket: Budget- och skuldrådgivning', 'årligen')])
