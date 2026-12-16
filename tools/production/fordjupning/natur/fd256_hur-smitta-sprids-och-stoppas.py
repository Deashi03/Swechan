import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Fyra vägar för smitta', [
 'Smitta kan ta sig från en människa till en annan på flera sätt. Inom vården brukar man skilja mellan några olika smittvägar. När man vet hur en sjukdom sprids, vet man också hur man bäst skyddar sig.',
 'Den vanligaste vägen i vardagen är kontaktsmitta. Smittan går då via händer och saker. En sjuk person hostar i handen och öppnar sedan en dörr. Nästa person tar i samma dörrhandtag och sedan i sitt ansikte. Det bästa skyddet är enkelt: att tvätta händerna ofta med tvål och vatten. När smittan i stället sprids genom luften, kan ett munskydd hjälpa. Därför bär läkare munskydd under en operation.',
 'Smitta kan också komma med mat. Salmonella är en bakterie som kan finnas i rå kyckling och i ägg. Den som äter sådan mat kan få matförgiftning, med kräkningar, diarré och feber. Man skyddar sig genom att steka kycklingen ordentligt och hålla rått kött borta från annan mat.',
 'En tredje väg är blodsmitta. Då går virus eller bakterier över från en människa till en annan genom blod, till exempel om flera använder samma spruta. Inom vården använder man därför en ny spruta varje gång.',
 'Även djur kan föra smitta vidare. I Sverige är fästingar det största problemet, eftersom de kan bära på sjukdomar som påverkar både huden och hjärnan. I varma länder kan myggor sprida allvarliga sjukdomar. Ett djur eller en människa som bär på en smitta och kan ge den till andra kallas smittbärare. Ofta känner smittbäraren sig inte själv sjuk, och det gör smittan svår att upptäcka.'],
 [ch('q1', 'detail', 'Hur går kontaktsmitta?', ['Via händer och saker', 'Genom blod', 'Genom mat', 'Genom myggor'],
     'Smittan går då via händer och saker.', '{接触感染|せっしょくかんせん}では、{手|て}や{物|もの}を{通|とお}して{病気|びょうき}がうつります。'),
  ch('q2', 'usage', 'Varför bär läkare munskydd under en operation?', ['För att smitta inte ska spridas genom luften', 'För att skydda sig mot fästingar', 'För att inte få salmonella', 'För att undvika blodsmitta'],
     'När smittan i stället sprids genom luften, kan ett munskydd hjälpa.', '{空気|くうき}を{通|とお}して{広|ひろ}がる{病気|びょうき}には、マスクが{役|やく}に{立|た}ちます。'),
  tf('q3', 'detail', 'Salmonella kan finnas i ägg.', True,
     'Salmonella är en bakterie som kan finnas i rå kyckling och i ägg.', 'サルモネラ{菌|きん}は{生|なま}の{鶏肉|とりにく}や{卵|たまご}にいることがあります。'),
  tf('q4', 'detail', 'Inom vården använder man samma spruta flera gånger.', False,
     'Inom vården använder man därför en ny spruta varje gång.', '{医療|いりょう}の{現場|げんば}では、{毎回|まいかい}{新|あたら}しい{注射器|ちゅうしゃき}を{使|つか}います。'),
  ch('q5', 'inference', 'Varför är det svårt att upptäcka smitta från en smittbärare?', ['Smittbäraren känner sig ofta inte själv sjuk', 'Smittbäraren är alltid ett djur', 'Smittbäraren bor i varma länder', 'Smittbäraren tvättar händerna'],
     'Ofta känner smittbäraren sig inte själv sjuk, och det gör smittan svår att upptäcka.', '{保菌者|ほきんしゃ}は{自分|じぶん}では{病気|びょうき}だと{感|かん}じないことが{多|おお}いので、{見|み}つけにくいのです。')])
conv = ('Ni pratar om hur man skyddar sig mot smitta i vardagen.',
 ['När brukar du använda munskydd, och när brukar folk i Sverige göra det?', 'Hur ofta tvättar du händerna under en dag?',
  'Har du hittat en fästing på dig någon gång? Vad gjorde du då?', 'Vad gör du för att inte få matförgiftning när du lagar mat?'])
fd(256, 'hur-smitta-sprids-och-stoppas', 'Hur smitta sprids och stoppas', '{病気|びょうき}がうつる{道|みち}と{防|ふせ}ぎ{方|かた}',
   'Lär dig förklara på vilka olika sätt en smitta kan spridas och berätta vad man kan göra för att skydda sig själv och andra.',
   '{病気|びょうき}がうつるさまざまな{道筋|みちすじ}を{説明|せつめい}し、{自分|じぶん}やほかの{人|ひと}を{守|まも}るために{何|なに}ができるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['biologi', 'smitta', 'hälsa'])
