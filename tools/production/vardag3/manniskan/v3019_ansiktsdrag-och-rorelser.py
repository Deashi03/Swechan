import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Kursen på torsdagar', [
 'På torsdagar går Kenji på en kurs där man lär sig rita. I kväll ska de rita en levande modell, en man som heter Per. Per är blond och har ett runt, vänligt ansikte.',
 'Läraren Karin börjar med ansiktsdragen. – Titta noga på näsan, säger hon. Se hur näsborrarna ser ut från sidan. Och när Per ler får han en smilgrop i ena kinden. Den är svår att rita!',
 'Efter en halvtimme behöver Per röra på sig. Han vrider på huvudet åt höger och vänster och rullar med axlarna. – Min vänstra axel gick ur led en gång när jag spelade fotboll, berättar han. Därför måste jag vara försiktig med den.',
 'Sedan sitter Per stilla igen, men ibland vickar han lite på tårna, och då skrattar alla.',
 'Bredvid Kenji sitter Yuki, som är mörkhårig precis som han. – Nästa vecka kommer en annan modell, säger Karin. Hon är äldre och lite överviktig. Vi ritar kroppen precis som den är. Alla kroppar är fina att rita.'],
 [ch('q1', 'detail', 'Hur ser Per ut?', ['Han är blond och har ett runt ansikte', 'Han är mörkhårig och smal', 'Han har glasögon och kort hår', 'Han är gammal och har grått hår'],
     'Per är blond och har ett runt, vänligt ansikte.', 'ペールは{金髪|きんぱつ}で、{丸|まる}くてやさしそうな{顔|かお}をしています。'),
  ch('q2', 'usage', 'Vad är en smilgrop?', ['En liten grop i kinden när man ler', 'Ett hål i näsan', 'En sorts penna', 'En del av axeln'],
     'Och när Per ler får han en smilgrop i ena kinden.', '「smilgrop」は、{笑|わら}うとほおにできる{小|ちい}さなくぼみ、つまり「えくぼ」です。'),
  tf('q3', 'detail', 'Per har haft problem med en axel.', True,
     'Min vänstra axel gick ur led en gång när jag spelade fotboll, berättar han.', 'ペールはサッカーをしていたときに、{左|ひだり}の{肩|かた}を{脱臼|だっきゅう}したことがあります。'),
  tf('q4', 'inference', 'Alla på kursen har ljust hår.', False,
     'Bredvid Kenji sitter Yuki, som är mörkhårig precis som han.', 'ケンジもユキも{黒|くろ}っぽい{髪|かみ}なので、みんなが{明|あか}るい{髪|かみ}というわけではありません。'),
  ch('q5', 'inference', 'Vad tycker Karin om att rita olika kroppar?', ['Alla kroppar är fina att rita', 'Bara smala kroppar är fina', 'Det är tråkigt', 'Man ska rita kroppen smalare'],
     'Alla kroppar är fina att rita.', 'カリンは、どんな{体|からだ}も{描|か}く{価値|かち}がある、{美|うつく}しいと{考|かんが}えています。')])
conv = ('Ni pratar om att beskriva människors utseende och hur kroppen rör sig.',
 ['Hur skulle du beskriva ditt eget ansikte?', 'Har du eller någon du känner smilgropar?', 'Vilka rörelser gör du när du har suttit stilla länge?',
  'Är det vanligt att prata om hur andra ser ut i Japan? Och i Sverige?'])
v3(19, 'ansiktsdrag-och-rorelser', 'Ansiktsdrag och rörelser', '{顔立|かおだ}ちと{体|からだ}の{動|うご}き',
   'Lär dig beskriva hur någon ser ut i ansiktet och på håret, och berätta hur man rör på huvudet, axlarna och tårna.',
   '{人|ひと}の{顔|かお}や{髪|かみ}の{見|み}た{目|め}を{説明|せつめい}し、{頭|あたま}や{肩|かた}やつま{先|さき}をどう{動|うご}かすかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kroppen', 'utseende', 'rörelser'])
