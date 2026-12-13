import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.hur-långt.1', examples=[{'sv': 'Hur långt är det till stranden?', 'ja': '{浜|はま}までどのくらいですか。'}])
fix('s.i-närheten.1', examples=[{'sv': 'Finns det en affär i närheten?', 'ja': '{近|ちか}くにお{店|みせ}はありますか。'}])
reading = ('Ett besök på landet', [
 'Karin flyttade i somras till en liten by på landet. En söndag i oktober kommer hennes vän Omar från stan för att hälsa på.',
 '– Har du nära till affären? frågar Omar när de dricker kaffe. – Ja, den ligger precis runt hörnet, säger Karin. Och bussen stannar också i närheten.',
 'Efter lunch vill de promenera. – Hur långt är det till sjön? frågar Omar. – Inte så långt. Vi går en bit genom skogen, och sedan ser vi den, säger Karin.',
 'Det blåser kallt från nordost. – Vi går mot nordväst, säger Karin. Då har vi skogen mellan oss och vinden. Efter en timme kommer de till en gård som ligger långt bort från alla andra hus. – Bor det verkligen någon här? frågar Omar. – Ja, en gammal man som säljer ägg, säger Karin.',
 'På vägen hem säger Omar: – När jag är i stan tänker jag att din by ligger mitt ute i skogen. – Den är inte så avlägsen som folk tror, säger Karin. Bussen till stan tar bara fyrtio minuter.'],
 [ch('q1', 'detail', 'Hur långt har Karin till affären?', ['Den ligger mycket nära.', 'Den ligger långt bort.', 'Hon måste ta bussen dit.', 'Det finns ingen affär.'],
     '– Ja, den ligger precis runt hörnet, säger Karin.', '「runt hörnet」は「すぐ{近|ちか}く」という{意味|いみ}です。お{店|みせ}はすぐそこにあります。'),
  ch('q2', 'usage', 'Omar vill veta avståndet till sjön. Vad frågar han?', ['Hur långt är det till sjön?', 'Var ligger sjön?', 'När ska vi gå till sjön?', 'Vem bor vid sjön?'],
     '– Hur långt är det till sjön? frågar Omar.', '{距離|きょり}を{聞|き}くときは「Hur långt är det till …?」と{言|い}います。'),
  tf('q3', 'detail', 'Det blåser från nordväst.', False,
     'Det blåser kallt från nordost.', '{風|かぜ}は{北東|ほくとう}から{吹|ふ}いています。{二人|ふたり}は{北西|ほくせい}に{向|む}かって{歩|ある}きます。'),
  ch('q4', 'detail', 'Vem bor på gården?', ['En gammal man som säljer ägg', 'Karins familj', 'Ingen', 'Omars vän'],
     '– Ja, en gammal man som säljer ägg, säger Karin.', '{遠|とお}くの{農場|のうじょう}には、{卵|たまご}を{売|う}っているおじいさんが{住|す}んでいます。'),
  tf('q5', 'inference', 'Karin tycker att hennes by ligger ganska nära stan.', True,
     '– Den är inte så avlägsen som folk tror, säger Karin.', 'カーリンは、{村|むら}はみんなが{思|おも}うほど{遠|とお}くないと{言|い}っています。バスで40{分|ぷん}です。')])
conv = ('Ni pratar om var ni bor: vad som ligger nära, vad som ligger långt bort och hur man frågar om vägen.',
 ['Vad har du nära till där du bor?', 'Vad ligger runt hörnet från ditt hem?',
  'Brukar du promenera? Vart går du?', 'Skulle du vilja bo på en avlägsen plats? Varför eller varför inte?'])
vd(165, 'nara-eller-langt-bort', 'Nära eller långt bort', '{近|ちか}い？{遠|とお}い？',
   'Lär dig fråga hur långt det är, säga att något ligger nära eller långt bort och tala om i vilken riktning du går.',
   'どのくらい{遠|とお}いかを{聞|き}き、{近|ちか}い・{遠|とお}いを{言|い}い、どちらの{方向|ほうこう}へ{行|い}くかを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'avstånd', 'riktningar'])
