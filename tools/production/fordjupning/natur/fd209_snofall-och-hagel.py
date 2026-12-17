import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.singla.2', defSv='Kasta upp ett mynt och låta sidan som kommer upp bestämma.',
    examples=[{'sv': 'Vi singlade ett mynt om vem som skulle börja.', 'ja': 'どちらが{先|さき}に{始|はじ}めるか、コインを{投|な}げて{決|き}めました。'}])
reading = ('När det faller is från himlen', [
 'I Sverige faller nederbörden ofta som snö under vintern. Ett snöfall börjar högt uppe i molnen, där det är kallare än noll grader. Där bildas små iskristaller, som växer och blir till snöflingor. Hur snön blir när den når marken beror mest på temperaturen i luften under molnet.',
 'När det är mycket kallt och torrt blir snön lätt. Flingorna singlar långsamt ner, och på marken ligger de löst. Den här pudersnön är perfekt för skidåkning. Om temperaturen är nära noll grader smälter flingorna lite på vägen ner och fastnar i varandra. Då blir det blötsnö, som är tung att skotta. Är det ännu lite varmare kommer snöblandat regn.',
 'Om det samtidigt blåser hårt kan det bli snöyra. Snön flyger runt i luften, och man ser nästan ingenting. Det är farligt att köra bil, och ibland stänger man vägar.',
 'I norra Sverige kan snötäcket ligga kvar i flera månader, ibland från oktober till maj. I södra Sverige smälter snön ofta efter några dagar. En klar natt efter ett snöfall kan det bli mycket kallt. När meteorologen säger att det blir uppklarnande på kvällen, betyder det alltså ofta att natten blir kall.',
 'Hagel är något annat än snö. Det bildas i stora bymoln, där starka vindar bär små bitar av is upp och ner. För varje gång fryser ett nytt lager is fast, och till slut blir kornen så tunga att de faller. Därför haglar det oftast på sommaren, i samband med åska, och inte på vintern.'],
 [ch('q1', 'detail', 'Vad bestämmer mest hur snön blir när den når marken?', ['Temperaturen i luften under molnet', 'Hur högt molnet är', 'Hur mycket det blåser', 'Vilken tid på dagen det är'],
     'Hur snön blir när den når marken beror mest på temperaturen i luften under molnet.', '{地面|じめん}に{届|とど}く{雪|ゆき}の{性質|せいしつ}は、おもに{雲|くも}の{下|した}の{空気|くうき}の{温度|おんど}で{決|き}まります。'),
  tf('q2', 'detail', 'Blötsnö är lätt att skotta.', False,
     'Då blir det blötsnö, som är tung att skotta.', '{湿|しめ}った{雪|ゆき}は{重|おも}くて、{雪|ゆき}かきが{大変|たいへん}です。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Stora flingor … ner från himlen.”', ['singlade', 'haglade', 'blåste', 'skottade'],
     'Flingorna singlar långsamt ner, och på marken ligger de löst.', '「singla」は、{雪|ゆき}がひらひらとゆっくり{舞|ま}い{落|お}ちることです。'),
  ch('q4', 'inference', 'Varför haglar det oftast på sommaren?', ['Hagel bildas i stora bymoln vid åska', 'Det är för varmt för snö på vintern', 'Snötäcket smälter på sommaren', 'Det blir uppklarnande på kvällen'],
     'Därför haglar det oftast på sommaren, i samband med åska, och inte på vintern.', 'ひょうは{雷|かみなり}をともなう{大|おお}きな{積乱雲|せきらんうん}でできるので、{夏|なつ}によく{降|ふ}ります。'),
  tf('q5', 'inference', 'Efter ett uppklarnande på kvällen kan natten bli kall.', True,
     'När meteorologen säger att det blir uppklarnande på kvällen, betyder det alltså ofta att natten blir kall.', '{夜|よる}に{晴|は}れると、{夜|よる}は{寒|さむ}くなることが{多|おお}いです。')])
conv = ('Ni pratar om snö, hagel och vinterväder.',
 ['Vilken sorts snö tycker du bäst om?', 'Har du varit med om snöyra eller hagel? Vad hände?',
  'Hur mycket snö kommer det där du kommer ifrån?', 'Vad behöver man tänka på när man kör bil på vintern?'])
fd(209, 'snofall-och-hagel', 'Snöfall och hagel', '{降雪|こうせつ}とひょう',
   'Lär dig beskriva olika sorters snö och vinterväder, förklara hur hagel bildas och förstå en väderprognos för vintern.',
   'いろいろな{雪|ゆき}や{冬|ふゆ}の{天気|てんき}を{描写|びょうしゃ}し、ひょうがどのようにできるかを{説明|せつめい}し、{冬|ふゆ}の{天気予報|てんきよほう}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'väder'])
