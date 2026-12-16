import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ädellövskog.1', defSv='En skog där det mest växer ädellövträd, till exempel ek, bok och ask.',
 defJa='ナラ、ブナ、トネリコなどの{貴重|きちょう}な{広葉樹|こうようじゅ}がおもに{生|は}えている{森|もり}。',
 explanation={'sv': 'Ädellövträd är en grupp lövträd som behöver ett ganska varmt klimat och bra jord, bland annat ek, bok, ask, alm och lönn. En ädellövskog är en skog där sådana träd dominerar. I Sverige finns den mest i söder och längs kusterna. Ädellövskogen är mycket artrik, och det finns särskilda regler i lagen för hur man får använda den.',
 'ja': '「ädellövträd」は、{比較的|ひかくてき}{暖|あたた}かい{気候|きこう}とよい{土|つち}を{必要|ひつよう}とする{広葉樹|こうようじゅ}のグループで、ナラ、ブナ、トネリコ、ニレ、カエデなどが{含|ふく}まれます。「ädellövskog」は、こうした{木|き}が{中心|ちゅうしん}の{森|もり}です。スウェーデンではおもに{南部|なんぶ}と{海岸|かいがん}{沿|ぞ}いにあります。{生|い}き{物|もの}の{種類|しゅるい}がとても{多|おお}く、その{管理|かんり}のしかたについては{法律|ほうりつ}に{特別|とくべつ}な{規則|きそく}があります。'})
reading = ('När lövskogen vaknar', [
 'Ett lövträd har löv i stället för barr, och de flesta lövträd fäller löven på hösten. I norra Sverige är björken vanligast, men i söder finns också ädellövskog. Där växer träd som behöver ett ganska varmt klimat och bra jord, till exempel ek, bok, ask och lind. Ädellövskogen är mycket artrik, och det finns särskilda regler för hur man får använda den.',
 'I Skåne och Blekinge finns stora bokskogar. Bokarna står tätt och har släta grå stammar. När bokarna har fått sina löv blir det så mörkt att nästan inga andra växter klarar sig på marken.',
 'Lindens löv ser ut som hjärtan, och blommorna doftar sött på sommaren. Asken har löv som består av många små blad på rad. Under de höga träden finns ofta ett buskskikt med hassel och unga träd. På hasseln växer hasselnötter, som både människor och djur äter.',
 'Det mest spännande i lövskogen händer på våren. Före lövsprickningen når solen ända ner till marken. Då passar vitsippan på att blomma, ofta i april och maj. Ibland är marken helt vit av vitsippor. Vitsippan måste hinna blomma och samla energi innan träden får sina löv och det blir mörkt.',
 'I fuktig lövskog kan det också växa ramslök. Man känner igen den på att den luktar starkt av vitlök. Många plockar ramslök på våren och använder den i sallad eller soppa. Men man måste vara försiktig, för några giftiga växter har blad som ser ganska lika ut.'],
 [ch('q1', 'detail', 'Var i Sverige finns ädellövskog?', ['I söder', 'I norra Sverige', 'Bara i fjällen', 'Bara på öar'],
     'I norra Sverige är björken vanligast, men i söder finns också ädellövskog.', 'スウェーデン{北部|ほくぶ}ではシラカバがいちばん{多|おお}いですが、{南部|なんぶ}には{温帯|おんたい}{落葉|らくよう}{広葉樹林|こうようじゅりん}もあります。'),
  tf('q2', 'inference', 'I en bokskog växer det mycket på marken på sommaren.', False,
     'När bokarna har fått sina löv blir det så mörkt att nästan inga andra växter klarar sig på marken.', 'ブナに{葉|は}が{出|で}ると{森|もり}はとても{暗|くら}くなり、{地面|じめん}ではほかの{植物|しょくぶつ}がほとんど{育|そだ}ちません。'),
  ch('q3', 'detail', 'Vilket träd har löv som ser ut som hjärtan?', ['Lind', 'Ask', 'Hassel', 'Bok'],
     'Lindens löv ser ut som hjärtan, och blommorna doftar sött på sommaren.', 'シナノキの{葉|は}はハートのような{形|かたち}で、{夏|なつ}には{花|はな}が{甘|あま}く{香|かお}ります。'),
  ch('q4', 'inference', 'Varför blommar vitsippan tidigt på våren?', ['Den behöver ljus innan träden får löv', 'Den klarar inte varmt väder', 'Den växer bara i barrskog', 'Den behöver mörker för att blomma'],
     'Vitsippan måste hinna blomma och samla energi innan träden får sina löv och det blir mörkt.', 'ヤブイチゲは、{木|き}に{葉|は}が{出|で}て{暗|くら}くなる{前|まえ}に、{花|はな}を{咲|さ}かせてエネルギーをためなければなりません。'),
  ch('q5', 'usage', 'Hur känner man igen ramslök?', ['Den luktar starkt av vitlök', 'Den har löv som hjärtan', 'Den har släta grå stammar', 'Den blommar på hösten'],
     'Man känner igen den på att den luktar starkt av vitlök.', 'ラムソンは、ニンニクのような{強|つよ}いにおいで{見分|みわ}けられます。')])
conv = ('Ni pratar om våren i skogen och om att plocka saker i naturen.',
 ['Vilka tecken på våren brukar du se först?', 'Har du plockat något ätbart i naturen, till exempel ramslök eller nötter?',
  'Vilka lövträd är vanliga där du kommer ifrån?', 'Varför tror du att det finns särskilda regler för ädellövskog?'])
fd(304, 'lovskogen-pa-varen', 'Lövskogen på våren', '{春|はる}の{広葉樹林|こうようじゅりん}',
   'Lär dig beskriva den svenska lövskogen, känna igen några vanliga lövträd och förklara varför många växter blommar tidigt på våren.',
   'スウェーデンの{広葉樹林|こうようじゅりん}について{説明|せつめい}し、よく{見|み}られる{広葉樹|こうようじゅ}を{見分|みわ}け、なぜ{多|おお}くの{植物|しょくぶつ}が{春|はる}の{早|はや}い{時期|じき}に{花|はな}を{咲|さ}かせるのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['biologi', 'skog'])
