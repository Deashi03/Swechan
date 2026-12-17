import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tekanna.1', defSv='En behållare med lock, handtag och pip, som man brygger te i och häller upp te från.',
    defJa='お{茶|ちゃ}をいれて{注|そそ}ぐための、ふたと{取|と}っ{手|て}と{注|そそ}ぎ{口|ぐち}のある{容器|ようき}。')
fix('s.tesil.1', defSv='En liten sak med många små hål som fångar tebladen när man häller upp te.',
    defJa='{小|ちい}さな{穴|あな}がたくさんあいた{道具|どうぐ}で、お{茶|ちゃ}を{注|そそ}ぐときに{茶葉|ちゃば}を{受|う}け{止|と}める。')
fix('s.bryggtid.1', explanation={'sv': 'Bryggtiden är den tid som teet ska ligga i vattnet. Man säger också att teet ska dra: Låt teet dra i tre minuter. Med för lång bryggtid blir teet för starkt och smakar inte gott.',
    'ja': '「bryggtid」は、{茶葉|ちゃば}をお{湯|ゆ}の{中|なか}に{入|い}れておく{時間|じかん}です。「Låt teet dra i tre minuter（お{茶|ちゃ}を3{分|ぷん}{蒸|む}らしてください）」のように「dra」とも{言|い}います。{時間|じかん}が{長|なが}すぎると、お{茶|ちゃ}が{濃|こ}くなりすぎて、おいしくなくなります。'})

reading = ('En butik med bara te', [
 'Aiko och hennes vän Karin går in i en liten butik som bara säljer te. På hyllorna står stora burkar med te i lösvikt. – Hur många tesorter har ni? frågar Karin. – Ungefär hundra, svarar mannen i butiken.',
 '– Svart te och grönt te kommer från samma växt, berättar han. Skillnaden är vad man gör med tebladen efter skörden.',
 'Aiko luktar på ett svart te med citron. – I Sverige smaksätter man ofta teet med frukt och blommor, säger hon. I Japan dricker vi mest grönt te utan något i. Och matcha, som man vispar med varmt vatten, hör till en gammal japansk tradition.',
 'Karin dricker te varje kväll, men nästan alltid med tepåse. – Löste smakar mer, säger mannen. Du behöver bara en tekanna och en tesil. Häll varmt vatten över bladen, vänta lite och häll sedan upp teet genom tesilen.',
 '– Tänk på bryggtiden, säger Aiko. Grönt te blir lätt för starkt om det står för länge. Hemma hos Karin sätter de på vattenkokaren. Karin låter det gröna teet dra i två minuter och häller upp det i två koppar. – Utan honung? frågar hon. – Utan honung, säger Aiko och ler.',
 ], [
  ch('q1', 'detail', 'Hur säljs teet i butiken?', ['I lösvikt ur stora burkar', 'Bara i tepåsar', 'I flaskor', 'Färdigt i koppar'],
     'På hyllorna står stora burkar med te i lösvikt.', '{大|おお}きな{缶|かん}から{量|はか}り{売|う}りで{売|う}られています。'),
  ch('q2', 'detail', 'Vad säger mannen om svart te och grönt te?', ['De kommer från samma växt.', 'De kommer från olika länder.', 'Grönt te är gjort av blommor.', 'Svart te har inga teblad.'],
     '– Svart te och grönt te kommer från samma växt, berättar han.', '{紅茶|こうちゃ}と{緑茶|りょくちゃ}は{同|おな}じ{植物|しょくぶつ}から{作|つく}られます。'),
  ch('q3', 'usage', 'Vad behöver Karin för att brygga löste?', ['En tekanna och en tesil', 'En kaffekvarn', 'En visp och en skål', 'Många tepåsar'],
     'Du behöver bara en tekanna och en tesil.', 'ティーポットと{茶|ちゃ}こしがあれば{十分|じゅうぶん}です。'),
  tf('q4', 'detail', 'I Japan har man oftast frukt i teet.', False,
     'I Japan dricker vi mest grönt te utan något i.', '{日本|にほん}では、たいてい{何|なに}も{入|い}れない{緑茶|りょくちゃ}を{飲|の}みます。'),
  tf('q5', 'inference', 'Aiko vill att Karin tänker på bryggtiden eftersom grönt te kan bli för starkt.', True,
     'Grönt te blir lätt för starkt om det står för länge.', '{緑茶|りょくちゃ}は{長|なが}く{置|お}きすぎると、{濃|こ}くなりすぎやすいからです。'),
 ])
conv = ('Ni är i en butik som säljer te och pratar om vilket te ni tycker om och hur ni brygger det.',
 ['Vilka tesorter dricker du oftast?', 'Använder du tepåse eller löste? Varför?', 'Hur skiljer sig te i Japan från te i Sverige?', 'Har du varit med om en teceremoni? Berätta.'])
v2(146, 'te-och-tesorter', 'Te och tesorter', 'お{茶|ちゃ}とその{種類|しゅるい}',
   'Lär dig prata om olika slags te, vad man brygger te med och hur länge teet ska dra, och jämför svenska och japanska tevanor.',
   'いろいろなお{茶|ちゃ}、お{茶|ちゃ}をいれる{道具|どうぐ}、{蒸|む}らす{時間|じかん}について{話|はな}し、スウェーデンと{日本|にほん}のお{茶|ちゃ}の{習慣|しゅうかん}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['fritid', 'mat', 'te'])
