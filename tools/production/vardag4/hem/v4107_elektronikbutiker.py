import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Albins högtalare', [
 'Albin är tolv år och har sparat pengar i ett helt år. Varje slant han har fått har han lagt i sin spargris. Nu vill han köpa en liten högtalare till sitt rum. En lördag går han och hans pappa Per till en stor butik för hemelektronik.',
 'Högtalaren som Albin vill ha är lite för dyr. Men försäljaren visar ett utställningsexemplar av samma modell. Den har stått i butiken i två månader och är lite billigare. – Den fungerar precis som en ny, säger han, och garantitiden är densamma.',
 'Sedan frågar försäljaren om de vill köpa förlängd garanti. – Den gäller i tre år i stället för ett, men den kostar extra, säger han. Per tycker att det inte behövs för en så liten högtalare.',
 'Albin märker att det inte finns någon laddsladd i lådan. – Ska ni ta betalt för sladden också? frågar Per. – Nej, den ska vara med, säger försäljaren och hämtar en. Han säger också att butiken återbetalar mellanskillnaden om priset blir lägre inom en månad.',
 'Hemma läser Albin på lådan: ”Torka av högtalaren med en mjuk trasa och handvarmt vatten.” Han ställer den på bordet och spelar sin favoritlåt. – Det var värt alla pengarna, säger han glatt.'],
 [ch('q1', 'detail', 'Hur har Albin sparat pengar?', ['Han har lagt mynt i sin spargris.', 'Han har haft ett jobb.', 'Han har lånat av pappa.', 'Han har sålt sina saker.'],
     'Varje slant han har fått har han lagt i sin spargris.', 'もらった{小銭|こぜに}を{全部|ぜんぶ}{豚|ぶた}の{貯金箱|ちょきんばこ}に{入|い}れてきました。'),
  ch('q2', 'usage', 'Vad är ett utställningsexemplar?', ['En vara som har stått i butiken och säljs billigare', 'En helt ny vara i låda', 'En vara som är trasig', 'En vara som man bara får titta på'],
     'Den har stått i butiken i två månader och är lite billigare.', '{店|みせ}に{並|なら}べてあった{商品|しょうひん}で、{少|すこ}し{安|やす}く{売|う}られます。'),
  tf('q3', 'detail', 'Per köper förlängd garanti.', False,
     'Per tycker att det inte behövs för en så liten högtalare.', '{小|ちい}さなスピーカーには{必要|ひつよう}ないと{思|おも}ったので、{延長|えんちょう}{保証|ほしょう}は{買|か}いません。'),
  tf('q4', 'detail', 'Butiken tar inte betalt för laddsladden.', True,
     '– Nej, den ska vara med, säger försäljaren och hämtar en.', '{充電|じゅうでん}ケーブルは{付属品|ふぞくひん}なので、お{金|かね}はかかりません。'),
  ch('q5', 'inference', 'Vad händer om högtalaren blir billigare inom en månad?', ['Butiken ger tillbaka skillnaden.', 'Albin får en ny högtalare.', 'Garantin blir längre.', 'Ingenting händer.'],
     'Han säger också att butiken återbetalar mellanskillnaden om priset blir lägre inom en månad.', '1か{月|げつ}{以内|いない}に{値下|ねさ}がりしたら、{差額|さがく}を{払|はら}い{戻|もど}してくれます。')])
conv = ('Ni pratar om att köpa hemelektronik.',
 ['Vad köpte du senast i en butik för hemelektronik?', 'Köper du förlängd garanti? Varför eller varför inte?',
  'Skulle du köpa ett utställningsexemplar?', 'Sparade du pengar när du var barn? Till vad?'])
v4(107, 'elektronikbutiker', 'Elektronikbutiker', '{家電量販店|かでんりょうはんてん}',
   'Lär dig fråga om pris, garanti och vad som ingår när du köper hemelektronik.',
   '{家電|かでん}を{買|か}うときに、{値段|ねだん}や{保証|ほしょう}、{付属品|ふぞくひん}について{質問|しつもん}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'elektronik'])
