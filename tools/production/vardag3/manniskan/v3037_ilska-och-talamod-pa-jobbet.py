import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.tankemönster.1', explanation={'sv': 'Ett tankemönster är ett sätt att tänka som man har vant sig vid och som kommer tillbaka gång på gång, till exempel att man alltid tror det värsta eller alltid tror att allt är ens eget fel. Genom samtal kan man få hjälp att upptäcka och ändra negativa tankemönster.', 'ja': '「tankemönster」は、いつも{最悪|さいあく}のことを{考|かんが}える、いつも{自分|じぶん}を{責|せ}めるなど、{慣|な}れてしまって{何度|なんど}もくり{返|かえ}す{考|かんが}え{方|かた}です。{話|はな}し{合|あ}いを{通|つう}じて、{否定的|ひていてき}な{思考|しこう}パターンに{気|き}づき、{変|か}える{手助|てだす}けを{受|う}けることができます。'})
reading = ('Rapporten', [
 'Jonas och Lisa har arbetat med en stor rapport i tre veckor. På måndag visar de den för sin chef, Per. Per läser den länge. Sedan säger han att han är, milt sagt, inte nöjd.',
 'Per är ganska pedantisk. Han vill ändra små detaljer på varje sida, till exempel var kommatecknen står och hur rubrikerna ser ut. Jonas blir så arg att han vill gå ut och smälla i dörren.',
 'Men han behärskar sig. Han räknar till tio i tankarna och säger bara: – Okej, vi tittar på det. Efteråt tjurar han ändå i en timme vid sitt skrivbord och vill inte prata med någon.',
 'Lisa är lugnare. Hon är strukturerad och gör en lista över allt som Per vill ändra. Sedan går hon igenom listan, punkt för punkt. Hon är ihärdig och ger inte upp fast det tar tid.',
 'På kvällen tänker Jonas på dagen. Han har ett tankemönster som han inte tycker om: när något går fel tror han direkt att allt är förstört. – Jag måste bli mer uthållig, som Lisa, tänker han. Dagen efter hjälper han henne med listan.'],
 [ch('q1', 'detail', 'Vad tycker chefen om rapporten?', ['Han är inte nöjd', 'Han tycker att den är perfekt', 'Han har inte läst den', 'Han vill ha den på engelska'],
     'Sedan säger han att han är, milt sagt, inte nöjd.', 'ペールは、{控|ひか}えめに{言|い}っても{満足|まんぞく}していないと{言|い}います。'),
  ch('q2', 'usage', 'Varför kan man säga att Per är pedantisk?', ['Han vill ändra små detaljer på varje sida', 'Han är snäll och glad', 'Han kommer alltid för sent', 'Han skriver mycket snabbt'],
     'Han vill ändra små detaljer på varje sida, till exempel var kommatecknen står och hur rubrikerna ser ut.', '「pedantisk」は、{細|こま}かい{規則|きそく}や{部分|ぶぶん}にこだわりすぎることです。ペールはコンマの{位置|いち}や{見出|みだ}しの{形|かたち}まで{直|なお}したがります。'),
  tf('q3', 'detail', 'Jonas smäller i dörren.', False,
     'Men han behärskar sig.', 'ヨナスはドアをバタンと{閉|し}めたくなりますが、{自分|じぶん}を{抑|おさ}えます。'),
  tf('q4', 'inference', 'Jonas är fortfarande arg en stund efter mötet.', True,
     'Efteråt tjurar han ändå i en timme vid sitt skrivbord och vill inte prata med någon.', 'そのあとも{一時間|いちじかん}、{机|つくえ}でふてくされて、だれとも{話|はな}したがりません。'),
  ch('q5', 'inference', 'Vad vill Jonas lära sig av Lisa?', ['Att orka länge och inte ge upp', 'Att skriva snabbare', 'Att vara pedantisk', 'Att prata mer med chefen'],
     '– Jag måste bli mer uthållig, som Lisa, tänker han.', 'ヨナスは、リサのように{粘|ねば}り{強|づよ}くなりたいと{思|おも}っています。')])
conv = ('Ni pratar om ilska och tålamod.',
 ['Vad gör du när du blir arg på jobbet eller i skolan?', 'Brukar du räkna till tio? Hjälper det?', 'Är du mer strukturerad eller mer spontan?',
  'Har du ett tankemönster som du vill ändra?'])
v3(37, 'ilska-och-talamod-pa-jobbet', 'Ilska och tålamod på jobbet', '{職場|しょくば}での{怒|いか}りと{忍耐|にんたい}',
   'Lär dig berätta om hur du blir arg och lugnar dig, och beskriva hur människor arbetar när något är svårt.',
   '{怒|おこ}ったときのことや{気持|きも}ちの{落|お}ち{着|つ}け{方|かた}を{話|はな}し、{難|むずか}しいときに{人|ひと}がどう{働|はたら}くかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['känslor', 'ilska', 'arbete'])
