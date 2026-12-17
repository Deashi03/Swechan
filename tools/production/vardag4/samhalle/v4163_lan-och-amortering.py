import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Den första lägenheten', [
 'Emma och Simon vill köpa sin första lägenhet. De har sparat i flera år till kontantinsatsen, och nu ska de söka ett lånelöfte.',
 'De jämför tre långivare på nätet. Varje bank gör en kreditprövning, och Emma och Simon får brev hem om att någon har tagit en kreditupplysning på dem. – Det är helt normalt, säger rådgivaren på banken.',
 'Men det finns ett problem: Emma har ett års tjänstledighet, eftersom hon studerar. Banken vill veta när hon kommer tillbaka till jobbet. Emma visar ett papper från sin arbetsgivare. Hon har kvar sin anställning, så det går bra.',
 'Sedan pratar de om räntan. – Med rörlig ränta blir det billigare om räntorna går ner, säger rådgivaren. Men med fast ränta vet ni vad det kostar de närmaste åren. De bestämmer sig för att ha hälften av lånet med fast ränta och hälften med rörlig.',
 'De ska också amortera varje månad. – Ni verkar drivna, säger rådgivaren och ler. Ni har gjort en bra plan. En vecka senare får de lånelöftet.'],
 [ch('q1', 'detail', 'Vad har Emma och Simon sparat till?', ['Kontantinsatsen', 'En resa', 'Emmas studier', 'En ny bil'],
     'De har sparat i flera år till kontantinsatsen, och nu ska de söka ett lånelöfte.', '{二人|ふたり}は{何年|なんねん}も{頭金|あたまきん}のために{貯金|ちょきん}してきました。'),
  tf('q2', 'inference', 'Emma och Simon blir oroliga när de får brev om kreditupplysningar.', True,
     '– Det är helt normalt, säger rådgivaren på banken.', 'アドバイザーが「まったく{普通|ふつう}のことです」と{言|い}っているので、{二人|ふたり}は{手紙|てがみ}を{見|み}て{心配|しんぱい}したのだとわかります。'),
  ch('q3', 'usage', 'Vad betyder det att Emma har tjänstledighet?', ['Hon är ledig från jobbet men har kvar sin anställning.', 'Hon har slutat på jobbet.', 'Hon är sjuk.', 'Hon har semester i en vecka.'],
     'Hon har kvar sin anställning, så det går bra.', 'エマは{休職中|きゅうしょくちゅう}ですが、{雇用|こよう}は{続|つづ}いています。'),
  ch('q4', 'detail', 'Hur gör de med räntan?', ['Hälften fast och hälften rörlig', 'Bara fast ränta', 'Bara rörlig ränta', 'De väntar med att bestämma.'],
     'De bestämmer sig för att ha hälften av lånet med fast ränta och hälften med rörlig.', 'ローンの{半分|はんぶん}を{固定金利|こていきんり}に、{半分|はんぶん}を{変動金利|へんどうきんり}にすることにしました。'),
  tf('q5', 'detail', 'Emma och Simon får inget lånelöfte.', False,
     'En vecka senare får de lånelöftet.', '1{週間後|しゅうかんご}に、{二人|ふたり}は{融資|ゆうし}の{事前承認|じぜんしょうにん}をもらいます。')])
conv = ('Du pratar med en vän som funderar på att köpa en bostad.',
 ['Vad tycker du är bäst: fast eller rörlig ränta? Varför?', 'Hur sparar man till en kontantinsats?',
  'Vad skulle du fråga banken innan du tar ett stort lån?', 'Är det vanligare att hyra eller att köpa en bostad i Japan?'])
v4(163, 'lan-och-amortering', 'Lån och amortering', 'ローンと{返済|へんさい}',
   'Lär dig förstå vad banken frågar och föreslår när du vill låna pengar till en bostad.',
   '{住宅|じゅうたく}を{買|か}うためにお{金|かね}を{借|か}りるとき、{銀行|ぎんこう}が{何|なに}を{聞|き}き、{何|なに}を{提案|ていあん}するかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'ekonomi', 'bolån'])
