import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.påsklämma.1', examples=[{'sv': 'Sätt en påsklämma på påsen med kaffe.', 'ja': 'コーヒーの{袋|ふくろ}をクリップで{留|と}めてください。'}])

reading = ('Yuki får se huset', [
 'Yuki ska bo några veckor hos Johans familj i ett stort hus utanför Umeå. Johan möter henne vid entrén. – Välkommen! Kom in, säger han.',
 'Först kommer de in i hallen. Där tar Yuki av sig skorna, precis som hemma i Japan. Till vänster ligger ett grovkök med tvättmaskin. – Där har vi smutsiga skor och kläder efter skogen, säger Johan.',
 'Sedan visar han köket. Vid fönstret finns en matplats med ett stort bord för åtta personer. Bredvid köket ligger vardagsrummet med soffa och öppen spis. – Här sitter vi på kvällarna och pratar, säger Johan.',
 'På övervåningen finns två barnrum och ett allrum där barnen spelar spel och tittar på film. Föräldrarnas sovrum har en egen klädkammare. – Den är nästan lika stor som min lägenhet i Tokyo, skrattar Yuki.',
 'Till sist kommer de till gästrummet. Det blir Yukis rum. På bordet står en skål med kakor och en liten påse med kaffe. Påsen är stängd med en påsklämma. – Ta så mycket du vill, säger Johan.'],
 [ch('q1', 'detail', 'Var tar Yuki av sig skorna?', ['I hallen', 'I grovköket', 'I allrummet', 'I gästrummet'],
     'Där tar Yuki av sig skorna, precis som hemma i Japan.', 'ユキは{玄関|げんかん}ホールで{靴|くつ}を{脱|ぬ}ぎます。'),
  ch('q2', 'usage', 'Vad har familjen i grovköket?', ['En tvättmaskin och smutsiga skor och kläder', 'Ett stort bord', 'Soffa och öppen spis', 'Spel och filmer'],
     'Till vänster ligger ett grovkök med tvättmaskin.', '{家事室|かじしつ}には{洗濯機|せんたくき}があり、{汚|よご}れた{靴|くつ}や{服|ふく}を{置|お}きます。'),
  tf('q3', 'detail', 'Allrummet ligger på övervåningen.', True,
     'På övervåningen finns två barnrum och ett allrum där barnen spelar spel och tittar på film.', '2{階|かい}には{子|こ}ども{部屋|べや}が2つと{団|だん}らん{室|しつ}があります。'),
  tf('q4', 'inference', 'Yukis lägenhet i Tokyo är mycket stor.', False,
     '– Den är nästan lika stor som min lägenhet i Tokyo, skrattar Yuki.', 'ウォークインクローゼットと{同|おな}じくらいの{大|おお}きさなので、ユキの{部屋|へや}は{小|ちい}さいと{分|わ}かります。'),
  ch('q5', 'inference', 'Varför ligger det kakor och kaffe i gästrummet?', ['Familjen vill att Yuki ska känna sig välkommen.', 'Johan har glömt dem där.', 'Barnen leker där.', 'Det är familjens matplats.'],
     '– Ta så mycket du vill, säger Johan.', 'ヨハンはユキを{歓迎|かんげい}して、{好|す}きなだけ{食|た}べていいと{言|い}っています。')])
conv = ('Ni pratar om rummen i ett hem och om hur man använder dem.',
 ['Vilka rum finns i ditt hem? Vilket använder du mest?', 'Har du ett gästrum? Var sover gäster hos dig?', 'Vilka rum är vanliga i Sverige men inte i Japan, eller tvärtom?', 'Hur skulle ditt drömhus se ut?'])
v3(123, 'husets-olika-rum', 'Husets olika rum', '{家|いえ}のいろいろな{部屋|へや}',
   'Lär dig visa någon runt i ett hus, berätta vad de olika rummen heter och säga vad man brukar göra i varje rum.',
   '{家|いえ}の{中|なか}を{案内|あんない}し、いろいろな{部屋|へや}の{名前|なまえ}と、それぞれの{部屋|へや}でふだん{何|なに}をするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'rum'])
