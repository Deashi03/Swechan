import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.hjärna.2', defSv='Förmågan att tänka.')
fix('s.neuron.1', defSv='En cell i hjärnan och i kroppen som skickar signaler; samma sak som nervcell.',
 defJa='{脳|のう}や{体|からだ}の{中|なか}にあって{信号|しんごう}を{送|おく}る{細胞|さいぼう}。nervcellと{同|おな}じ。')
fix('s.neuralt-nätverk.1', explanation={
 'sv': 'Ett neuralt nätverk är en sorts modell som har fått sin idé från hjärnan. Det består av många enkla delar som sitter i lager och är kopplade till varandra. Nästan all modern AI, till exempel bildigenkänning och språkmodeller som skriver text, bygger på neurala nätverk. Ordet nätverk används också om datorer på internet och om människor man känner, men det är andra betydelser.',
 'ja': 'ニューラルネットワークは、{脳|のう}からアイデアを{得|え}たモデルの{一種|いっしゅ}です。たくさんの{単純|たんじゅん}な{単位|たんい}（ニューロン）が{層|そう}になって{並|なら}び、お{互|たが}いにつながっています。{画像認識|がぞうにんしき}や{文章|ぶんしょう}を{書|か}く{言語|げんご}モデルなど、ほとんどの{現代|げんだい}のAIはニューラルネットワークにもとづいています。「nätverk」はインターネットのコンピューターや{人|ひと}のつながりにも{使|つか}いますが、それらは{別|べつ}の{意味|いみ}です。'})
reading = ('Ett nätverk som liknar hjärnan', [
 'Ett neuralt nätverk är en sorts modell i datorn som har fått sin idé från hjärnan. I hjärnan skickar miljarder nervceller signaler till varandra. Ett neuralt nätverk försöker efterlikna det, men på ett mycket enklare sätt.',
 'Nätverket består av många små delar som kallas neuroner. En neuron tar emot tal från andra neuroner, räknar ihop dem och skickar ett nytt tal vidare. Neuronerna sitter i lager. Det första lagret tar emot indata, till exempel en bild, och det sista lagret ger svaret.',
 'Mellan två neuroner finns en vikt. Vikten är ett tal som bestämmer hur starkt signalen ska gå vidare. En stor vikt gör signalen starkare, medan en liten vikt kan försvaga den så mycket att den nästan inte betyder något. När nätverket tränas ändras vikterna lite i taget.',
 'Ett stort nätverk har miljarder vikter och kan lära sig mycket. Men om datan är otillräcklig, kan nätverket lära sig fel saker. Det kan till exempel lära sig brus, alltså små fel i datan, eller mönster som bara finns där av en slump. Då klarar det inte nya exempel.',
 'Ingen människa kan läsa alla vikter i ett stort nätverk. Därför är det ofta svårt att veta varför nätverket ger ett visst svar.'],
 [ch('q1', 'detail', 'Var i nätverket kommer svaret ut?', ['I det sista lagret', 'I det första lagret', 'I vikterna', 'I hjärnan'],
     'Det första lagret tar emot indata, till exempel en bild, och det sista lagret ger svaret.', '{答|こた}えを{出|だ}すのは{最後|さいご}の{層|そう}です。'),
  tf('q2', 'detail', 'Ett neuralt nätverk fungerar precis som hjärnan.', False,
     'Ett neuralt nätverk försöker efterlikna det, men på ett mycket enklare sätt.', 'ニューラルネットワークは{脳|のう}をまねていますが、ずっと{単純|たんじゅん}です。'),
  ch('q3', 'usage', 'Vad gör en liten vikt med en signal?', ['Den försvagar signalen', 'Den gör signalen starkare', 'Den skickar signalen till hjärnan', 'Den tar bort neuronen'],
     'En stor vikt gör signalen starkare, medan en liten vikt kan försvaga den så mycket att den nästan inte betyder något.', '{小|ちい}さな{重|おも}みは{信号|しんごう}を{弱|よわ}めます。'),
  tf('q4', 'inference', 'Med för lite data kan ett nätverk hitta mönster som inte finns på riktigt.', True,
     'Det kan till exempel lära sig brus, alltså små fel i datan, eller mönster som bara finns där av en slump.', 'データが{足|た}りないと、{偶然|ぐうぜん}のパターンやノイズを{学|まな}んでしまうことがあります。'),
  ch('q5', 'inference', 'Varför är det svårt att veta varför ett stort nätverk svarar som det gör?', ['Det har för många vikter för att en människa ska kunna läsa dem', 'Det har bara ett lager', 'Det har inga neuroner', 'Det tränas aldrig'],
     'Ingen människa kan läsa alla vikter i ett stort nätverk.', '{重|おも}みが{多|おお}すぎて、{人間|にんげん}にはすべてを{読|よ}むことができません。')])
conv = ('Ni pratar om skillnaden mellan människor och datorer.',
 ['På vilket sätt liknar ett neuralt nätverk hjärnan, och på vilket sätt är det annorlunda?', 'Skulle du lita på ett svar om ingen kan förklara varför det blev så?',
  'Vad kan en människa lära sig av ett enda exempel, som en dator inte kan?', 'Tror du att datorer någon gång kommer att tänka som människor?'])
fo(208, 'neurala-natverk', 'Neurala nätverk', 'ニューラルネットワーク',
   'Lär dig förklara hur ett neuralt nätverk är byggt, hur signaler går genom det och varför det kan lära sig fel saker.',
   'ニューラルネットワークのしくみ、{信号|しんごう}がどう{伝|つた}わるか、そしてなぜ{間違|まちが}ったことを{学|まな}んでしまうことがあるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'ai'])
