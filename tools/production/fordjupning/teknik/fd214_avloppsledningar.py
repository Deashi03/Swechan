import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.gjutjärn.1', explanation={'sv': 'Gjutjärn är hårt och håller värmen länge, men det är sprött och kan spricka om man tappar det. Därför är det vanligt i stekpannor, grytor och gamla element. Skillnaden mot stål är att stål har mindre kol och går att böja, medan gjutjärn måste gjutas.',
 'ja': '{鋳鉄|ちゅうてつ}は{硬|かた}く、{熱|ねつ}を{長|なが}く{保|たも}ちますが、もろいので{落|お}とすとひびが{入|はい}ることがあります。そのため、フライパン、{鍋|なべ}、{古|ふる}いラジエーターによく{使|つか}われます。{鋼|はがね}（stål）との{違|ちが}いは、{鋼|はがね}は{炭素|たんそ}が{少|すく}なく{曲|ま}げることができますが、{鋳鉄|ちゅうてつ}は{鋳造|ちゅうぞう}するしかないことです。'})
reading = ('Vattnet som försvinner ner i golvet', [
 'Allt vatten som vi använder i hemmet måste också bort. Det smutsiga vattnet från toaletter, kök, duschar och tvättmaskiner kallas spillvatten. Det går genom husets avloppsledning ut till en större ledning under gatan och vidare till reningsverket.',
 'Avloppsledningar lutar alltid lite nedåt. Då kan vattnet rinna med självfall, alltså av sig självt, utan pump och utan el. Där marken är för platt måste man i stället pumpa. Med jämna mellanrum finns brunnar ner till ledningarna, och de täcks av ett tungt brunnslock av järn som man ser på gatan.',
 'I äldre hus är rören ofta av gjutjärn. Gjutjärn håller länge, men efter femtio år eller mer kan det rosta och spricka. Om det luktar avloppslukt i badrummet kan det betyda att ett rör läcker, men det kan också bara bero på att vattnet i golvbrunnen har torkat bort.',
 'Ett vanligt problem i villaområden är rotinträngning. Trädens rötter söker sig till vatten och växer in i rören genom små sprickor. Till slut kan de fylla hela röret. För att se hur det ser ut inne i en ledning gör man en rörinspektion. En liten kamera på en lång kabel skickas in i röret, och man kan se sprickor och rötter på en skärm utan att gräva.',
 'Gamla rör kan lagas med relining. Då sätter man in ett nytt lager plast på insidan av det gamla röret, och man behöver inte riva väggar och golv. Även vattenledningar kan gå sönder. I ett sommarhus som inte värms på vintern stänger man av vattnet och tömmer rören, annars kan de frysa sönder.'],
 [ch('q1', 'detail', 'Vad betyder det att vattnet rinner med självfall?', ['Det rinner av sig självt utan pump', 'Det pumpas med el', 'Det fryser i röret', 'Det rinner uppåt'],
     'Då kan vattnet rinna med självfall, alltså av sig självt, utan pump och utan el.', 'そうすれば、{水|みず}はポンプも{電気|でんき}も{使|つか}わずに、{自然流下|しぜんりゅうか}でひとりでに{流|なが}れます。'),
  tf('q2', 'detail', 'Avloppslukt i badrummet betyder alltid att ett rör läcker.', False,
     'Om det luktar avloppslukt i badrummet kan det betyda att ett rör läcker, men det kan också bara bero på att vattnet i golvbrunnen har torkat bort.', '{浴室|よくしつ}で{下水|げすい}の{臭|にお}いがするのは、{管|かん}がもれているからかもしれませんが、{床|ゆか}の{排水口|はいすいこう}の{水|みず}が{乾|かわ}いてなくなっただけのこともあります。'),
  ch('q3', 'usage', 'Hur kan man se rotinträngning utan att gräva?', ['Med en rörinspektion', 'Med relining', 'Genom ett brunnslock', 'Med självfall'],
     'För att se hur det ser ut inne i en ledning gör man en rörinspektion.', '{管|かん}の{中|なか}がどうなっているかを{見|み}るために、{管内|かんない}カメラ{調査|ちょうさ}をします。'),
  ch('q4', 'inference', 'Varför väljer många relining?', ['Man slipper riva väggar och golv', 'Det kräver en pump', 'Rören blir av gjutjärn', 'Det tar bort alla träd'],
     'Då sätter man in ett nytt lager plast på insidan av det gamla röret, och man behöver inte riva väggar och golv.', 'その{方法|ほうほう}では、{古|ふる}い{管|かん}の{内側|うちがわ}に{新|あたら}しいプラスチックの{層|そう}を{作|つく}るので、{壁|かべ}や{床|ゆか}を{壊|こわ}す{必要|ひつよう}がありません。'),
  tf('q5', 'inference', 'Det är klokt att tömma vattenrören i ett sommarhus som inte värms på vintern.', True,
     'I ett sommarhus som inte värms på vintern stänger man av vattnet och tömmer rören, annars kan de frysa sönder.', '{冬|ふゆ}に{暖房|だんぼう}しない{別荘|べっそう}では、{水|みず}を{止|と}めて{管|かん}を{空|から}にします。そうしないと{凍|こお}って{壊|こわ}れることがあります。')])
conv = ('Ni pratar om avloppet och vad som kan gå fel med rören i ett hus.',
 ['Har du varit med om stopp i avloppet? Vad gjorde ni?', 'Vad borde man inte spola ner i toaletten, tycker du?',
  'Skulle du låta göra en rörinspektion innan du köpte ett hus? Varför?', 'Hur skyddar man rören mot kyla där du kommer ifrån?'])
fd(214, 'avloppsledningar', 'Avloppsledningar', '{下水管|げすいかん}',
   'Lär dig förklara hur avloppsvatten leds bort från huset och vad man kan göra när gamla rör börjar krångla.',
   '{下水|げすい}が{家|いえ}からどう{運|はこ}ばれるか、そして{古|ふる}い{管|かん}に{問題|もんだい}が{出|で}てきたときにどうすればよいかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten'])
