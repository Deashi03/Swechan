import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bärighet.1', examples=[
 {'sv': 'Bron har för dålig bärighet för tunga lastbilar.', 'ja': 'その{橋|はし}は{耐荷力|たいかりょく}が{低|ひく}すぎて、{重|おも}いトラックは{通|とお}れません。'},
 {'sv': 'På våren sänks bärigheten på många grusvägar.', 'ja': '{春|はる}には、{多|おお}くの{砂利道|じゃりみち}で{耐荷力|たいかりょく}の{制限|せいげん}が{引|ひ}き{下|さ}げられます。'}])
reading = ('Ytan som vi kör på', [
 'Det översta lagret på en väg kallas beläggning. Det kan vara asfalt, betong eller sten, men i Sverige är de flesta större vägar asfalterade. Asfalt består av sten och grus som har blandats med ett svart och klibbigt ämne som kommer från olja.',
 'Asfalten tillverkas på ett asfaltverk, där man värmer upp sten och grus och blandar dem med det svarta ämnet. Asfalten måste vara varm när den läggs, så lastbilarna kör den snabbt till vägen. Där häller de den i en asfaltläggare, en stor maskin som går långsamt framåt och lämnar efter sig ett jämnt svart lager. Efter den kommer en tung maskin som packar asfalten. Sist målar man vägmarkeringen, till exempel mittlinjen och linjerna vid kanten.',
 'Med tiden slits beläggningen. Tunga lastbilar och dubbdäck nöter ner asfalten där hjulen kör, och det bildas hjulspår. När det regnar blir vatten stående i spåren, och bilarna kan få sämre grepp. Ett annat problem är skarvar, de ställen där ny asfalt möter gammal. Där kan vatten komma in, och vägen går lättare sönder.',
 'Alla vägar har inte asfalt. På små vägar med lite trafik lägger man ofta oljegrus, en billigare beläggning av grus som har blandats med olja. Ute på landet finns det också många grusvägar, där inget håller ihop gruset. Där dammar det när bilarna kör.',
 'En viktig fråga för alla vägar är bärigheten, alltså hur tunga bilar och lastbilar vägen klarar. På våren, när tjälen går ur marken, blir många grusvägar mjuka. Då kan kommunen sätta upp skyltar om att bärigheten är sänkt, och tunga lastbilar får inte köra där förrän vägen har torkat.'],
 [ch('q1', 'detail', 'Var tillverkas asfalten?', ['På ett asfaltverk', 'På vägen', 'I en asfaltläggare', 'På en grusväg'],
     'Asfalten tillverkas på ett asfaltverk, där man värmer upp sten och grus och blandar dem med det svarta ämnet.', 'アスファルトはアスファルトプラントで{作|つく}られます。'),
  ch('q2', 'usage', 'Vad gör en asfaltläggare?', ['Lägger ut ett jämnt lager asfalt', 'Målar linjer på vägen', 'Värmer upp sten och grus', 'Tar bort gammal asfalt'],
     'Där häller de den i en asfaltläggare, en stor maskin som går långsamt framåt och lämnar efter sig ett jämnt svart lager.', 'フィニッシャーは、ゆっくり{進|すす}みながらアスファルトを{平|たい}らに{敷|し}く{機械|きかい}です。'),
  tf('q3', 'detail', 'Hjulspår bildas där hjulen nöter ner asfalten.', True,
     'Tunga lastbilar och dubbdäck nöter ner asfalten där hjulen kör, och det bildas hjulspår.', '{重|おも}いトラックやスパイクタイヤがアスファルトをすり{減|へ}らすと、わだちができます。'),
  ch('q4', 'inference', 'Varför är en skarv en svag punkt i vägen?', ['Vatten kan komma in där', 'Den är målad vit', 'Den är gjord av grus', 'Den är för varm'],
     'Där kan vatten komma in, och vägen går lättare sönder.', '{継|つ}ぎ{目|め}からは{水|みず}が{入|はい}り{込|こ}むので、{道路|どうろ}が{傷|いた}みやすくなります。'),
  tf('q5', 'inference', 'Tunga lastbilar kan få köra på mjuka grusvägar hela våren.', False,
     'Då kan kommunen sätta upp skyltar om att bärigheten är sänkt, och tunga lastbilar får inte köra där förrän vägen har torkat.', '{春|はる}に{道|みち}がやわらかくなると、{乾|かわ}くまで{重|おも}いトラックは{通|とお}れないことがあります。')])
conv = ('Ni pratar om vägarna där ni bor och om att resa på landet.',
 ['Har du kört eller cyklat på en grusväg? Hur var det?', 'Har du sett när en väg asfalteras? Hur luktade det?',
  'Varför tror du att många vägar på landet inte är asfalterade?', 'Hur är vägarna i Japan jämfört med i Sverige?'])
fd(342, 'asfalt-och-belaggning', 'Asfalt och beläggning', 'アスファルトと{舗装|ほそう}',
   'Lär dig förklara hur asfalt tillverkas och läggs, varför vägar slits och vilka andra sorters vägar som finns.',
   'アスファルトがどう{作|つく}られ{敷|し}かれるか、なぜ{道路|どうろ}がすり{減|へ}るか、そしてほかにどんな{種類|しゅるい}の{道|みち}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['väg', 'byggteknik'])
