import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.solsköld.1', examples=[
    {'sv': 'Solskölden gör att teleskopet förblir mycket kallt.', 'ja': 'サンシールドのおかげで、{望遠鏡|ぼうえんきょう}はとても{冷|つめ}たいままです。'},
    {'sv': 'Det tog flera dagar att öppna solskölden i rymden.', 'ja': '{宇宙|うちゅう}でサンシールドを{開|ひら}くのに{何日|なんにち}もかかりました。'}])
reading = ('Hur långt bort är stjärnorna?', [
 'Avstånden i rymden är så stora att kilometer inte räcker. Inom solsystemet använder astronomerna ofta astronomisk enhet. En astronomisk enhet är avståndet mellan jorden och solen, ungefär 150 miljoner kilometer. Jupiter ligger ungefär fem astronomiska enheter från solen.',
 'Men hur kan man mäta avståndet till en stjärna? Pröva själv. Håll upp ett finger framför ansiktet, och blunda först med det ena ögat och sedan med det andra. Fingret verkar hoppa åt sidan mot bakgrunden. Det kallas parallax. Ju närmare fingret är, desto större blir hoppet.',
 'Astronomerna gör likadant, men i stället för två ögon använder de jordens bana runt solen. De mäter en stjärnas plats på himlen två gånger med ett halvt års mellanrum, när jorden är på var sin sida om solen. Av hur mycket stjärnan har flyttat sig kan de räkna ut avståndet. Ett rymdteleskop ovanför atmosfären har kartlagt avståndet till mer än en miljard stjärnor på det sättet. Mätningarna visar att stjärnorna i vår del av Vintergatan ligger mycket glest. Till den närmaste stjärnan är det mer än 250 000 astronomiska enheter.',
 'Ljuset berättar också vad stjärnorna består av. Om man delar upp ljuset i ett spektrum, syns mörka linjer som ser ut ungefär som en streckkod. Varje ämne har sin egen kod. Med samma metod har man också hittat många exoplaneter, planeter som kretsar runt andra stjärnor än solen.',
 'Ett av de största rymdteleskopen har en solsköld som är ungefär lika stor som en tennisplan. I raketen var solskölden vikt så att den tog liten plats. Ute i rymden fick teleskopet veckla ut den, steg för steg, under flera dagar. Den gör att teleskopet förblir mycket kallt och kan se svagt värmeljus från planeter och galaxer långt borta.'],
 [ch('q1', 'detail', 'Hur långt är en astronomisk enhet?', ['Ungefär 150 miljoner kilometer', 'Ungefär 150 000 kilometer', 'Avståndet till den närmaste stjärnan', 'Avståndet mellan jorden och månen'],
     'En astronomisk enhet är avståndet mellan jorden och solen, ungefär 150 miljoner kilometer.', '{天文単位|てんもんたんい}は{地球|ちきゅう}と{太陽|たいよう}の{距離|きょり}で、およそ1{億|おく}5000{万|まん}キロメートルです。'),
  ch('q2', 'usage', 'Vad visar experimentet med fingret?', ['Vad parallax är', 'Hur långt det är till solen', 'Hur en streckkod fungerar', 'Varför man ska blunda'],
     'Fingret verkar hoppa åt sidan mot bakgrunden.', '{指|ゆび}が{背景|はいけい}に{対|たい}して{横|よこ}に{跳|と}んだように{見|み}えます。これが{視差|しさ}です。'),
  tf('q3', 'detail', 'Astronomerna mäter en stjärnas plats två gånger med ett halvt års mellanrum.', True,
     'De mäter en stjärnas plats på himlen två gånger med ett halvt års mellanrum, när jorden är på var sin sida om solen.', '{地球|ちきゅう}が{太陽|たいよう}の{反対側|はんたいがわ}にある{半年|はんとし}ごとに、{星|ほし}の{位置|いち}を2{回|かい}{測|はか}ります。'),
  tf('q4', 'inference', 'Stjärnorna i vår del av Vintergatan ligger tätt intill varandra.', False,
     'Mätningarna visar att stjärnorna i vår del av Vintergatan ligger mycket glest.', '{測定|そくてい}によると、{天|あま}の{川|がわ}{銀河|ぎんが}のこのあたりの{星|ほし}はとてもまばらです。'),
  ch('q5', 'inference', 'Varför behöver rymdteleskopet en solsköld?', ['För att hålla teleskopet kallt', 'För att det ska synas från jorden', 'För att skydda astronauterna', 'För att få el från solen'],
     'Den gör att teleskopet förblir mycket kallt och kan se svagt värmeljus från planeter och galaxer långt borta.', 'サンシールドのおかげで{望遠鏡|ぼうえんきょう}はとても{冷|つめ}たく{保|たも}たれ、{遠|とお}くの{惑星|わくせい}や{銀河|ぎんが}からの{弱|よわ}い{熱|ねつ}の{光|ひかり}を{見|み}ることができます。')])
conv = ('Ni pratar om avstånd i rymden och om hur man kan mäta dem.',
 ['Pröva fingret och blunda med ett öga i taget. Hur stort blir hoppet?', 'Hur kan man förklara hur stora avstånden i rymden är för ett barn?',
  'Tror du att det finns liv på någon exoplanet? Varför?', 'Vad skulle du vilja att ett nytt rymdteleskop tog reda på?'])
fd(541, 'matning-av-avstand', 'Mätning av avstånd', '{距離|きょり}の{測定|そくてい}',
   'Lär dig förklara hur astronomer mäter avstånd i rymden med parallax och vad rymdteleskop kan berätta om stjärnor och planeter.',
   '{天文学者|てんもんがくしゃ}が{視差|しさ}を{使|つか}って{宇宙|うちゅう}の{距離|きょり}をどう{測|はか}るか、そして{宇宙望遠鏡|うちゅうぼうえんきょう}が{星|ほし}や{惑星|わくせい}について{何|なに}を{教|おし}えてくれるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'mätning'])
