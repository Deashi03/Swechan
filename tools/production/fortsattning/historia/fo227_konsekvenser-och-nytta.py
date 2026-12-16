import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.värdighet.1', explanation={
 'sv': 'I Sverige står det i lagen att äldre som får hjälp av kommunen ska få ett liv med värdighet. Det betyder att man ska få bestämma själv så mycket som möjligt, att man ska bli bemött med respekt och att man ska få vara ensam när man vill. Värdighet handlar alltså om att alltid se människan, inte bara det hon behöver hjälp med.',
 'ja': 'スウェーデンでは、{自治体|じちたい}の{支援|しえん}を{受|う}ける{高齢者|こうれいしゃ}は{尊厳|そんげん}のある{生活|せいかつ}を{送|おく}れなければならないと{法律|ほうりつ}に{書|か}かれています。できるだけ{自分|じぶん}で{決|き}められること、{敬意|けいい}を{持|も}って{接|せっ}してもらえること、{一人|ひとり}になりたいときにはそっとしておいてもらえること、という{意味|いみ}です。つまり{尊厳|そんげん}とは、{手助|てだす}けが{必要|ひつよう}なことだけでなく、いつもその{人|ひと}{自身|じしん}を{見|み}ることなのです。'})
fix('s.värdighet.2', examples=[{'sv': 'Hon tog emot de tunga nyheterna med värdighet.', 'ja': '{彼女|かのじょ}はつらい{知|し}らせを{落|お}ち{着|つ}いて{受|う}け{止|と}めました。'}])
fix('s.utilitarism.1', explanation={
 'sv': 'Utilitarismen är den mest kända formen av konsekvensetik. Den utvecklades av Jeremy Bentham och John Stuart Mill i England. Tanken är att man ska räkna med hur bra eller dåligt alla mår, och att alla räknas lika mycket.',
 'ja': '{功利主義|こうりしゅぎ}は、もっとも{有名|ゆうめい}な{帰結主義|きけつしゅぎ}です。イギリスのジェレミー・ベンサムとジョン・スチュアート・ミルが{発展|はってん}させました。すべての{人|ひと}の{幸|しあわ}せや{苦|くる}しみを{計算|けいさん}に{入|い}れ、{誰|だれ}もが{同|おな}じ{重|おも}さで{数|かぞ}えられる、という{考|かんが}えです。'})
fix('s.lidande.1', explanation={
 'sv': 'Lidande är substantivet till verbet lida. I Buddhas lära är det ett mycket viktigt ord: allt liv innehåller lidande, men man kan bli fri från det. Ordet är vanligt i nyheter också: Kriget orsakar stort lidande för barnen.',
 'ja': '「lidande」は{動詞|どうし}「lida（{苦|くる}しむ）」の{名詞|めいし}です。ブッダの{教|おし}えではとても{大切|たいせつ}な{言葉|ことば}で、すべての{生|せい}には{苦|く}がともなうが、そこから{自由|じゆう}になれると{説|と}きます。ニュースでもよく{使|つか}われます：Kriget orsakar stort lidande för barnen.（{戦争|せんそう}は{子|こ}どもたちに{大|おお}きな{苦|くる}しみをもたらしている）'})

reading = ('Plikt eller följder?', [
 'Hur vet man om en handling är rätt? Inom etiken finns det två stora svar. Det ena handlar om plikter, det andra om följder.',
 'Pliktetiken säger att vissa saker är rätt eller fel oavsett vad som händer sedan. Den mest kända filosofen här är Immanuel Kant (1724–1804). Han menade att varje handling följer en personlig regel, en maxim. Man ska bara handla efter en maxim som man kan vilja att alla människor följer. Den regeln kallas det kategoriska imperativet. Enligt Kant är varje människa också ett självändamål. Man får aldrig bara använda någon för att nå ett annat mål, eftersom alla har samma värdighet.',
 'Konsekvensetiken tänker tvärtom. Där är en handling rätt om den får goda följder. Den mest kända formen är utilitarismen, som utvecklades i England av Jeremy Bentham och John Stuart Mill. Den säger att vi ska välja det som ger mest nytta för alla som berörs.',
 'Utilitarismen vill alltså öka välbefinnandet och minska lidandet i världen. Men det finns problem. Om många blir lite lyckligare, får man då låta en liten grupp lida mycket? Många säger nej, och här ligger Kant nära: människor får inte offras för andras lycka.',
 'I verkligheten tänker de flesta på båda sätten. Vi frågar oss vad som kommer att hända, men också vad vi har lovat och vad vi är skyldiga andra.',
 ], [
 ch('q1', 'detail', 'Vad kallar Kant en personlig regel som man handlar efter?', ['En maxim', 'En nytta', 'Ett lidande', 'En följd'],
    'Han menade att varje handling följer en personlig regel, en maxim.',
    'カントは、{行動|こうどう}が{従|したが}う{個人的|こじんてき}なルールを「{格率|かくりつ}」と{呼|よ}びました。'),
 ch('q2', 'detail', 'När är en handling rätt enligt konsekvensetiken?', ['När den får goda följder', 'När den följer en plikt', 'När man har lovat något', 'När den är gammal'],
    'Där är en handling rätt om den får goda följder.',
    '{帰結主義|きけつしゅぎ}では、よい{結果|けっか}をもたらす{行|おこな}いが{正|ただ}しいとされます。'),
 tf('q3', 'usage', 'Att vara ett självändamål betyder att man bara är ett medel för att nå andra mål.', False,
    'Man får aldrig bara använda någon för att nå ett annat mål, eftersom alla har samma värdighet.',
    '「självändamål」は、ほかの{目的|もくてき}のための{手段|しゅだん}ではなく、それ{自体|じたい}に{価値|かち}があるものです。'),
 ch('q4', 'inference', 'Varför skulle Kant vara emot att låta en liten grupp lida för att många ska bli lyckligare?', ['Människor får inte offras för andras lycka', 'Han tyckte att lycka var fel', 'Han ville minska nyttan', 'Han kom från England'],
    'Många säger nej, och här ligger Kant nära: människor får inte offras för andras lycka.',
    'カントによれば、{人|ひと}をほかの{人|ひと}の{幸|しあわ}せのための{手段|しゅだん}にしてはいけません。'),
 tf('q5', 'detail', 'Utilitarismen utvecklades i England.', True,
    'Den mest kända formen är utilitarismen, som utvecklades i England av Jeremy Bentham och John Stuart Mill.',
    '{功利主義|こうりしゅぎ}は、イギリスでベンサムとミルによって{発展|はってん}しました。'),
 ])
conv = ('Ni pratar om plikter, följder och vad som gör en handling rätt.',
 ['Tänker du mest på följderna eller på dina plikter när du fattar ett viktigt beslut?', 'Har du en egen maxim som du försöker följa?',
  'Kan man räkna ut nytta och lidande?', 'Finns det situationer där det är rätt att ljuga?'])
fo(227, 'konsekvenser-och-nytta', 'Konsekvenser och nytta', '{結果|けっか}と{効用|こうよう}',
   'Lär dig jämföra pliktetik och konsekvensetik och tala om Kant och utilitarismen.',
   '{義務論|ぎむろん}と{帰結主義|きけつしゅぎ}を{比|くら}べ、カントと{功利主義|こうりしゅぎ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['filosofi', 'etik'],
   factSources=[
    ('Immanuel Kant (1724–1804) formulerade det kategoriska imperativet: handla endast efter den maxim som du samtidigt kan vilja ska bli allmän lag. Han menade också att människan ska behandlas som ändamål och aldrig blott som medel.', 'Nationalencyklopedin, uppslagsorden Kant, Immanuel och kategoriska imperativet', 'aldrig'),
    ('Utilitarismen är en konsekvensetisk teori som utvecklades av Jeremy Bentham och John Stuart Mill i England. En handling är rätt om den leder till största möjliga lycka eller nytta för alla som berörs.', 'Nationalencyklopedin, uppslagsordet utilitarism', 'aldrig')])
