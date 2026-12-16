import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.åka-förbi.1', examples=[{'sv': 'Han somnade och åkte förbi sin hållplats.', 'ja': '{彼|かれ}は{寝|ね}てしまって、{降|お}りる{所|ところ}を{乗|の}り{過|す}ごしました。'}])
fix('s.tunnelbanekarta.1', defSv='En karta som visar var tunnelbanans tåg går och var de stannar.')
fix('s.åka-fel.1', examples=[{'sv': 'Jag åkte fel och kom till fel ställe.', 'ja': '{乗|の}り{間違|まちが}えて、{違|ちが}う{所|ところ}に{着|つ}きました。'}])

reading = ('En dag i Stockholm', [
 'Kenji hälsar på sin vän Oskar i Stockholm. En lördag vill de åka båt till Djurgården. Båten går från Slussen, så först ska de ta tunnelbanan dit från centrum.',
 'Det är mycket folk på perrongen, och alla resenärer har bråttom. Oskar tittar på tunnelbanekartan och säger att det bara är två stopp till Slussen. De kliver på ett tåg. – Dörrarna stängs, säger en röst.',
 'Men efter en stund ser Oskar att något är fel. – Vi har åkt fel! Tåget går åt andra hållet. De kliver av och tar ett tåg tillbaka.',
 'På vägen pratar de så mycket att de åker förbi Slussen. Kenji skrattar. – I Tokyo hände det här mig hela tiden.',
 'Till slut kommer de fram. Båten avgår om fem minuter, och de hinner gå ombord precis i tid. Från båten ser de hela stan i solen.',
 'På kvällen tar de bussen hem till Oskar. Han bor nära ändhållplatsen, så de kan sitta kvar tills alla andra har klivit av.',
 ], [
  ch('q1', 'detail', 'Varifrån går båten till Djurgården?', ['Från Slussen', 'Från centrum', 'Från Tokyo', 'Från ändhållplatsen'],
     'Båten går från Slussen, så först ska de ta tunnelbanan dit från centrum.', 'ジュールゴーデン{行|ゆ}きの{船|ふね}はスルッセンから{出|で}ます。'),
  ch('q2', 'usage', 'Vad betyder det att de har åkt fel?', ['De har tagit ett tåg åt fel håll.', 'De har kommit för sent.', 'Tåget är trasigt.', 'De har inga biljetter.'],
     'Tåget går åt andra hållet.', '「åka fel」は{乗|の}り{間違|まちが}えることです。{電車|でんしゃ}が{反対|はんたい}{方向|ほうこう}に{走|はし}っていました。'),
  tf('q3', 'detail', 'Kenji och Oskar åker förbi Slussen för att de pratar.', True,
     'På vägen pratar de så mycket att de åker förbi Slussen.', '{話|はな}しすぎて、スルッセンを{乗|の}り{過|す}ごしてしまいます。'),
  tf('q4', 'detail', 'De missar båten.', False,
     'Båten avgår om fem minuter, och de hinner gå ombord precis i tid.', '{出発|しゅっぱつ}の5{分前|ふんまえ}で、ぎりぎり{乗|の}りこめました。'),
  ch('q5', 'inference', 'Varför kan de sitta kvar i bussen till slut?', ['Oskar bor nära ändhållplatsen.', 'Bussen är tom hela vägen.', 'Kenji är trött.', 'De har åkt fel.'],
     'Han bor nära ändhållplatsen, så de kan sitta kvar tills alla andra har klivit av.', 'オスカルは{終点|しゅうてん}の{近|ちか}くに{住|す}んでいるので、{最後|さいご}まで{座|すわ}っていられます。'),
 ])
conv = ('Ni pratar om att åka buss, tunnelbana och båt i en stad.',
 ['Har du åkt tunnelbana i Stockholm? Hur var det?', 'Har du åkt fel eller åkt förbi där du skulle kliva av?', 'Vad är skillnaden mellan att åka tåg i Tokyo och i Stockholm?', 'Vilket är ditt favoritsätt att resa i en stad?'])
v2(97, 'tunnelbana-buss-och-farja', 'Tunnelbana, buss och färja', '{地下鉄|ちかてつ}、バス、フェリー',
   'Lär dig åka kollektivt i en svensk stad: hitta rätt på kartan, förstå vad som sägs på tåget och vad du gör när du har åkt fel.',
   'スウェーデンの{町|まち}で{公共交通|こうきょうこうつう}を{使|つか}えるようになります。{路線図|ろせんず}で{行|い}き{方|かた}を{調|しら}べ、{車内|しゃない}のアナウンスを{理解|りかい}し、{乗|の}り{間違|まちが}えたときにどうするかがわかります。',
   'B1', reading, conv, tags=['resor', 'kollektivtrafik', 'stad'])
