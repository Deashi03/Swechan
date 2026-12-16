import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mätcylinder.1', examples=[
 {'sv': 'Mät upp en halv deciliter vatten i mätcylindern.', 'ja': 'メスシリンダーで{水|みず}を50ミリリットル{量|はか}ってください。'}])
fix('s.explosiv.1', explanation={
 'sv': 'Ett explosivt ämne kan reagera på en bråkdel av en sekund, och då bildas mycket gas, värme och ett högt ljud. Farosymbolen visar ett föremål som sprängs i bitar. Fyrverkerier och vissa gaser är explosiva.',
 'ja': '「explosiv」な{物質|ぶっしつ}は、{一瞬|いっしゅん}で{反応|はんのう}して、たくさんのガスと{熱|ねつ}、{大|おお}きな{音|おと}を{出|だ}すことがあります。{絵表示|えひょうじ}には、ばらばらに{爆発|ばくはつ}する{物|もの}が{描|か}かれています。{花火|はなび}や{一部|いちぶ}のガスは{爆発性|ばくはつせい}です。'})
reading = ('Att mäta rätt och arbeta säkert', [
 'I ett kemilaboratorium måste man kunna mäta noga. För att mäta volymen av en vätska använder man en mätcylinder, ett högt och smalt glas med en skala på sidan. För att väga små mängder använder man en analysvåg. Den kan visa massan ner till en tiondels milligram. Därför står den i en låda av glas, så att luften i rummet inte påverkar resultatet.',
 'Även det bästa instrumentet kan visa fel efter en tid. Därför måste man kalibrera det. Man väger till exempel en vikt som man vet exakt hur tung den är. Om vågen visar ett annat värde, ställer man in den så att den visar rätt.',
 'Lika viktigt är att arbeta säkert. Många kemikalier är farliga, och på förpackningen finns då en farosymbol: en bild i en röd ram som står på ena hörnet. Symbolerna ser likadana ut i hela EU, och liknande symboler används i Japan.',
 'Symbolerna visar på vilket sätt ett ämne är farligt. Ett explosivt ämne kan plötsligt sprängas, till exempel om det blir varmt. Ett oxiderande ämne ger ifrån sig syre och kan få en brand att bli mycket kraftigare. Symbolen för gas under tryck visar en gastub och varnar för att tuben kan sprängas om den blir för varm. Ett hälsofarligt ämne kan göra människor sjuka, och ett miljöfarligt ämne kan skada djur och växter, särskilt i vatten.',
 'Den som arbetar i ett laboratorium har alltid labbrock och skyddsglasögon. En labbrock skyddar kläderna och huden om något stänker. Den ska hänga kvar i laboratoriet, så att man inte bär med sig farliga ämnen hem.'],
 [ch('q1', 'detail', 'Varför står en analysvåg i en låda av glas?', ['Så att luften i rummet inte påverkar resultatet', 'Så att ingen kan stjäla den', 'Så att den inte blir smutsig', 'Så att den håller sig varm'],
     'Därför står den i en låda av glas, så att luften i rummet inte påverkar resultatet.', '{部屋|へや}の{空気|くうき}が{結果|けっか}に{影響|えいきょう}しないように、ガラスのケースに{入|はい}っています。'),
  ch('q2', 'usage', 'Vad gör man när man kalibrerar en våg?', ['Man ställer in den så att den visar rätt', 'Man gör den ren', 'Man väger en vätska', 'Man byter ut den mot en ny'],
     'Om vågen visar ett annat värde, ställer man in den så att den visar rätt.', 'はかりが{違|ちが}う{値|あたい}を{示|しめ}したら、{正|ただ}しい{値|あたい}になるように{調整|ちょうせい}します。'),
  tf('q3', 'detail', 'Farosymbolerna ser olika ut i olika länder i EU.', False,
     'Symbolerna ser likadana ut i hela EU, och liknande symboler används i Japan.', '{絵表示|えひょうじ}はEU{全体|ぜんたい}で{同|おな}じです。'),
  ch('q4', 'inference', 'Varför ska man inte förvara ett oxiderande ämne nära papper?', ['Det kan få en brand att bli mycket kraftigare', 'Det kan göra papperet blått', 'Det kan sprängas av papper', 'Det blir hälsofarligt'],
     'Ett oxiderande ämne ger ifrån sig syre och kan få en brand att bli mycket kraftigare.', '{酸化性|さんかせい}の{物質|ぶっしつ}は{酸素|さんそ}を{出|だ}すので、{火事|かじ}がずっと{激|はげ}しくなることがあります。'),
  tf('q5', 'detail', 'Man ska inte ta med sig labbrocken hem.', True,
     'Den ska hänga kvar i laboratoriet, så att man inte bär med sig farliga ämnen hem.', '{危険|きけん}な{物質|ぶっしつ}を{家|いえ}に{持|も}ち{帰|かえ}らないように、{白衣|はくい}は{実験室|じっけんしつ}に{置|お}いておきます。')])
conv = ('Ni pratar om säkerhet med kemikalier i laboratoriet och hemma.',
 ['Vilka produkter hemma hos dig har en farosymbol på förpackningen?', 'Har du arbetat i ett laboratorium? Vad var viktigast för säkerheten där?',
  'Hur lämnar man farligt avfall i Japan och i Sverige?', 'Varför tror du att det är bra att symbolerna ser likadana ut i många länder?'])
fd(337, 'matinstrument-och-farosymboler', 'Mätinstrument och farosymboler', '{測定器|そくていき}と{危険|きけん}の{絵表示|えひょうじ}',
   'Lär dig beskriva hur man mäter noggrant i ett laboratorium och förklara vad farosymbolerna på kemikalier betyder.',
   '{実験室|じっけんしつ}でどのように{正確|せいかく}に{測|はか}るかを{説明|せつめい}し、{化学薬品|かがくやくひん}の{危険|きけん}を{示|しめ}す{絵表示|えひょうじ}の{意味|いみ}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'säkerhet'])
