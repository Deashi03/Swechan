import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kursfall.1', examples=[
    {'sv': 'Många blev oroliga efter kursfallet.', 'ja': '{株価|かぶか}の{下落|げらく}の{後|あと}、{多|おお}くの{人|ひと}が{不安|ふあん}になりました。'},
    {'sv': 'Våren 2020 kom ett stort kursfall på börserna i hela världen.', 'ja': '2020{年|ねん}の{春|はる}、{世界中|せかいじゅう}の{株式市場|かぶしきしじょう}で{株価|かぶか}が{大|おお}きく{下落|げらく}しました。'}])
reading = ('Hög avkastning, hög risk', [
 'Sara är 25 år och vill börja spara. Hennes morfar Nils har sparat i aktier i fyrtio år. – Det finns ingen avkastning utan risk, säger han. Den som vill ha högre avkastning måste ta risker.',
 '– Ett sparkonto är nästan riskfritt, men räntan är låg. Aktier är mer riskfyllda. På kort sikt kan kurserna svänga mycket. Efter en lång kursuppgång kan det komma ett stort kursfall, som våren 2020.',
 '– Men på lång sikt har aktier gett bättre avkastning än sparkonton, fortsätter Nils. Mina aktier har haft en stor värdeökning sedan jag köpte dem. I dag är värdet tio gånger så högt. Fast några år har jag haft en värdeminskning på trettio procent.',
 'Sara tittar på olika fonder. Varje fond har en risknivå mellan 1 och 7. En fond med många små företag har risknivå 6. – Den är väldigt volatil, säger Nils. Den passar bara om du har en lång sparhorisont.',
 'Nils tycker att Sara ska ha sina fonder på ett investeringssparkonto. Där betalar man inte skatt när man säljer med vinst. I stället betalar man varje år en liten skatt som räknas på hur mycket pengar som finns på kontot.',
 'Till sist varnar Nils för en sak. – Om någon lovar dig en säker avkastning på tjugo procent om året, så ska du säga nej. Det är nästan alltid ett bedrägeri.'],
 [ch('q1', 'detail', 'Vad säger Nils om avkastning och risk?', ['Det finns ingen avkastning utan risk', 'Aktier är helt riskfria', 'Sparkonton ger högst avkastning', 'Risk och avkastning har inget med varandra att göra'],
     'Det finns ingen avkastning utan risk, säger han.', 'リスクのない{利回|りまわ}りはないと{言|い}っています。'),
  ch('q2', 'inference', 'Varför passar den volatila fonden bara den som har en lång sparhorisont?', ['Kurserna kan svänga mycket på kort sikt', 'Den har ingen avgift', 'Den är riskfri', 'Den ger ränta varje månad'],
     'På kort sikt kan kurserna svänga mycket.', '{短期的|たんきてき}には{値段|ねだん}が{大|おお}きく{変動|へんどう}するからです。'),
  ch('q3', 'usage', 'Vad betyder det att en fond har risknivå 6?', ['Att den har hög risk', 'Att den kostar sex procent', 'Att den har funnits i sex år', 'Att den har sex ägare'],
     'Varje fond har en risknivå mellan 1 och 7.', '1から7の{間|あいだ}で6なので、リスクが{高|たか}いという{意味|いみ}です。'),
  tf('q4', 'detail', 'På ett investeringssparkonto betalar man skatt när man säljer med vinst.', False,
     'Där betalar man inte skatt när man säljer med vinst.', '{利益|りえき}が{出|で}て{売|う}っても、そのときは{税金|ぜいきん}を{払|はら}いません。'),
  tf('q5', 'inference', 'Nils tycker att man ska vara försiktig när någon lovar hög avkastning.', True,
     'Om någon lovar dig en säker avkastning på tjugo procent om året, så ska du säga nej.', '{高|たか}い{利回|りまわ}りを{約束|やくそく}されたら{断|ことわ}るように{言|い}っています。')])
conv = ('Ni pratar om risk och avkastning när man sparar.',
 ['Tycker du om att ta risker med pengar, eller vill du hellre ha det tryggt?', 'Vad är din sparhorisont? Sparar du till något särskilt?',
  'Vad skulle du göra om dina fonder gick ner trettio procent?', 'Har du hört talas om bedrägerier där någon lovar hög avkastning?'])
fd(131, 'risk-och-avkastning', 'Risk och avkastning', 'リスクとリターン',
   'Lär dig hur risk och avkastning hänger ihop, varför kurser går upp och ner och hur länge man tänker spara påverkar hur stor risk man kan ta.',
   'リスクと{利回|りまわ}りがどう{関係|かんけい}しているか、なぜ{株価|かぶか}が{上|あ}がったり{下|さ}がったりするのか、そして{貯蓄|ちょちく}する{期間|きかん}の{長|なが}さが、{取|と}れるリスクの{大|おお}きさにどう{影響|えいきょう}するかを{学|まな}びます。',
   'B2', reading, conv, tags=['ekonomi', 'sparande', 'aktier'],
   factSources=[('Fonder får en risknivå på en skala från 1 till 7 i sitt faktablad.', 'Finansinspektionen, fi.se', 'aldrig'),
                ('På ett investeringssparkonto betalar man en årlig schablonskatt i stället för skatt vid försäljning.', 'Skatteverket, skatteverket.se', 'årligen')])
