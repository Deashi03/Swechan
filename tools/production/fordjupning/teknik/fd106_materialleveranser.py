import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Rätt material i rätt tid', [
 'På ett bygge behövs stora mängder material, och det måste komma i rätt tid. Om det kommer för tidigt finns det ingen plats att ställa det, och om det kommer för sent måste arbetet vänta. Därför planerar man varje leverans noga.',
 'När man beställer material frågar man efter leveranstiden, alltså hur lång tid det tar innan varan kommer. Ibland är en vara restnoterad. Den är slut i lagret just nu, men företaget som säljer den har beställt nya. Då kan leveranstiden bli flera veckor längre, och hela byggtiden kan påverkas.',
 'Det mesta materialet kommer på pallar, låga ställ av trä som är lätta att lyfta och flytta. En kranbil har en egen liten kran och kan lossa pallarna själv. Tunga saker, som stora paket med brädor, lyfter man med lyftband, starka band som man lägger runt lasten. Innan kranen lyfter måste man kontrollera att banden är hela.',
 'När man tar emot en leverans ska man räkna allt och se om något är trasigt. Det som är fel skriver man ner direkt, annars kan det bli svårt att få nya varor eller pengar tillbaka. Materialet ska sedan skyddas mot regn och stöld.',
 'Material till ytskikten, som golv, kakel och färg, kommer sent. Det används först när huset är tätt och torrt. Om det kommer för sent kan man inte färdigställa lägenheterna i tid, och de som ska flytta in får vänta.'],
 [ch('q1', 'detail', 'Vad betyder det att en vara är restnoterad?', ['Den är slut, men nya är på väg', 'Den har redan kommit fram', 'Den är trasig', 'Den står på bygget'],
     'Den är slut i lagret just nu, men företaget som säljer den har beställt nya.', '「restnoterad」は、いまは{在庫|ざいこ}がないが、{新|あたら}しいものをすでに{注文|ちゅうもん}してある{状態|じょうたい}です。'),
  tf('q2', 'detail', 'En kranbil kan lossa pallarna själv.', True,
     'En kranbil har en egen liten kran och kan lossa pallarna själv.', 'クレーン{付|つ}きトラックは、{自分|じぶん}のクレーンでパレットを{降|お}ろせます。'),
  ch('q3', 'usage', 'Vad lägger man runt tunga saker så att en kran kan lyfta dem?', ['Lyftband', 'Pallar', 'Kakel', 'Brädor'],
     'Tunga saker, som stora paket med brädor, lyfter man med lyftband, starka band som man lägger runt lasten.', '{重|おも}いものは、まわりにスリングベルトをかけてクレーンでつり{上|あ}げます。'),
  tf('q4', 'inference', 'Om materialet kommer för tidigt kan det bli svårt att hitta plats för det.', True,
     'Om det kommer för tidigt finns det ingen plats att ställa det, och om det kommer för sent måste arbetet vänta.', '{早|はや}く{届|とど}きすぎると、{置|お}く{場所|ばしょ}がありません。'),
  ch('q5', 'inference', 'Vad kan hända om golv och kakel kommer för sent?', ['Lägenheterna blir inte klara i tid', 'Huset blir inte tätt', 'Kranen kan inte lyfta', 'Grunden måste göras om'],
     'Om det kommer för sent kan man inte färdigställa lägenheterna i tid, och de som ska flytta in får vänta.', '{仕上|しあ}げ{材|ざい}が{遅|おく}れると、アパートを{予定|よてい}どおりに{完成|かんせい}させられず、{入居者|にゅうきょしゃ}は{待|ま}たなければなりません。')])
conv = ('Ni pratar om att beställa och ta emot varor.',
 ['Har du väntat länge på en vara som var restnoterad? Vad hände?', 'Vad gör du om en vara som kommer hem till dig är trasig?',
  'Vilka varor beställer du oftast på nätet?', 'Hur tror du att man planerar leveranser till ett stort bygge?'])
fd(106, 'materialleveranser', 'Materialleveranser', '{資材|しざい}の{搬入|はんにゅう}',
   'Lär dig förklara hur material planeras, levereras och tas emot på ett bygge och vad som händer när något kommer för sent.',
   '{建設|けんせつ}{現場|げんば}で{資材|しざい}がどのように{計画|けいかく}され、{届|とど}けられ、{受|う}け{取|と}られるか、そして{何|なに}かが{遅|おく}れたときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['byggteknik', 'logistik'])
