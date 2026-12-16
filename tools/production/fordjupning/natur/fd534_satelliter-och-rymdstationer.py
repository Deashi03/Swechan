import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Människor och maskiner runt jorden', [
 'Runt jorden går tusentals satelliter. En vädersatellit tar bilder av molnen och mäter temperatur och fukt i atmosfären. Utan den skulle väderprognoserna vara mycket sämre. En satellitbild kan också visa hur skogen förändras, hur isen smälter eller var det brinner.',
 'Satelliterna skickar sina data ner till en markstation, en plats med stora antenner. En av världens viktigaste markstationer ligger utanför Kiruna. Eftersom den ligger så långt norrut, kan den ta emot signaler från satelliter som går över Nordpolen och Sydpolen flera gånger varje dygn.',
 'Det finns också en stor rymdstation, där astronauter från flera länder bor och arbetar i flera månader i taget. Den går runt jorden ungefär 400 kilometer upp, ett varv på ungefär en och en halv timme. Astronauterna kommer dit i en rymdkapsel. Kapseln åker långsamt fram till stationen och dockar, det vill säga sätter sig fast i den.',
 'Ibland måste astronauterna arbeta utanför stationen, till exempel för att laga något. En sådan rymdpromenad kan ta flera timmar. Astronauten har en rymddräkt som ger luft att andas och skyddar mot kyla, hetta och strålning. För att komma ut går hon först in i en luftsluss, ett litet rum med två dörrar. Där pumpar man ut luften innan den yttre dörren öppnas, så att luften i stationen inte försvinner ut i rymden.',
 'Ett växande problem är rymdskrot: gamla satelliter, delar av raketer och små bitar efter krockar. Även en liten bit kan göra stor skada, eftersom den åker mycket fort. Rymdstationen måste ibland flytta sig för att inte träffas.'],
 [ch('q1', 'detail', 'Vad gör en vädersatellit?', ['Den tar bilder av molnen och mäter atmosfären', 'Den skickar filmer till tv', 'Den tar astronauter till rymdstationen', 'Den samlar in rymdskrot'],
     'En vädersatellit tar bilder av molnen och mäter temperatur och fukt i atmosfären.', '{気象衛星|きしょうえいせい}は{雲|くも}の{写真|しゃしん}を{撮|と}り、{大気|たいき}の{温度|おんど}や{湿度|しつど}を{測|はか}ります。'),
  ch('q2', 'inference', 'Varför är markstationen utanför Kiruna så viktig?', ['Den ligger så långt norrut att den når satelliter över Nordpolen och Sydpolen', 'Den är världens största', 'Där skjuter man upp rymdstationen', 'Där bor astronauterna'],
     'Eftersom den ligger så långt norrut, kan den ta emot signaler från satelliter som går över Nordpolen och Sydpolen flera gånger varje dygn.', 'とても{北|きた}にあるので、{極|きょく}の{上|うえ}を{通|とお}る{衛星|えいせい}からの{信号|しんごう}を{一日|いちにち}に{何度|なんど}も{受|う}け{取|と}れます。'),
  tf('q3', 'detail', 'Rymdstationen går ett varv runt jorden på ungefär en och en halv timme.', True,
     'Den går runt jorden ungefär 400 kilometer upp, ett varv på ungefär en och en halv timme.', '{宇宙|うちゅう}ステーションは{約|やく}400キロメートルの{高|たか}さで、{約|やく}1{時間|じかん}30{分|ぷん}で{地球|ちきゅう}を{一周|いっしゅう}します。'),
  ch('q4', 'usage', 'Vad händer i luftslussen innan den yttre dörren öppnas?', ['Man pumpar ut luften', 'Man tar av sig rymddräkten', 'Man fyller rummet med vatten', 'Man dockar med kapseln'],
     'Där pumpar man ut luften innan den yttre dörren öppnas, så att luften i stationen inte försvinner ut i rymden.', '{外側|そとがわ}のドアを{開|あ}ける{前|まえ}に、エアロックの{空気|くうき}を{抜|ぬ}きます。'),
  tf('q5', 'inference', 'Små bitar av rymdskrot är ofarliga.', False,
     'Även en liten bit kan göra stor skada, eftersom den åker mycket fort.', 'とても{速|はや}く{動|うご}いているので、{小|ちい}さなかけらでも{大|おお}きな{被害|ひがい}を{与|あた}えることがあります。')])
conv = ('Ni pratar om satelliter, rymdstationer och livet i rymden.',
 ['Skulle du vilja bo några månader på en rymdstation? Vad skulle vara svårast?', 'Hur använder du satelliter i din vardag?',
  'Vem borde ta ansvar för rymdskrotet?', 'Har du sett rymdstationen på himlen? Vet du hur man kan hitta den?'])
fd(534, 'satelliter-och-rymdstationer', 'Satelliter och rymdstationer', '{人工衛星|じんこうえいせい}と{宇宙|うちゅう}ステーション',
   'Lär dig beskriva vad satelliter gör, hur astronauter lever och arbetar på en rymdstation och varför rymdskrot är ett problem.',
   '{人工衛星|じんこうえいせい}の{役割|やくわり}、{宇宙飛行士|うちゅうひこうし}が{宇宙|うちゅう}ステーションでどのように{暮|く}らし{働|はたら}くか、そして{宇宙|うちゅう}ごみがなぜ{問題|もんだい}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['rymdfart', 'satelliter'])
