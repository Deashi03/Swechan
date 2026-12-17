import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.muskel.1', examples=[{'sv': 'Dagen efter passet gör musklerna i benen ont.', 'ja': 'トレーニングの{翌日|よくじつ}、{脚|あし}の{筋肉|きんにく}が{痛|いた}みます。'}])
fix('s.kettlebell.1', examples=[{'sv': 'Hon svänger en kettlebell mellan benen och upp framför sig.', 'ja': '{彼女|かのじょ}はケトルベルを{脚|あし}の{間|あいだ}から{体|からだ}の{前|まえ}まで{振|ふ}り{上|あ}げます。'}])
fix('s.bänkpress.1', defSv='En övning där man ligger på rygg på en bänk och trycker upp en skivstång tills armarna är raka.',
    defJa='ベンチにあおむけに{寝|ね}て、バーベルを{腕|うで}がまっすぐになるまで{押|お}し{上|あ}げる{種目|しゅもく}。',
    examples=[{'sv': 'Han klarar bänkpress med sextio kilo.', 'ja': '{彼|かれ}はベンチプレスで60キロを{上|あ}げられます。'}])
fix('s.armhävning.1', defSv='En övning där man har händerna och fötterna mot golvet och trycker upp kroppen med armarna, med kroppen rak.',
    defJa='{手|て}と{足|あし}を{床|ゆか}につけ、{体|からだ}をまっすぐにしたまま{腕|うで}で{体|からだ}を{押|お}し{上|あ}げる{運動|うんどう}。')
reading = ('Rätt teknik först', [
 'Omar är fyrtio år och vill börja träna med vikter. Han går till ett gym nära jobbet och får hjälp av tränaren Lisa. – Starka muskler är bra för hela kroppen, säger hon. Enligt Folkhälsomyndigheten bör vuxna träna musklerna minst två gånger i veckan. Man behöver inte vilja bygga muskler för att det ska vara bra för en.',
 'På gymmet finns det maskiner, hantlar, skivstänger och kettlebells. Lisa börjar med övningar utan vikter: armhävningar och knäböj. – Först tekniken, sedan vikterna, säger hon. I knäböj ska ryggen vara rak och knäna peka åt samma håll som fötterna.',
 'Efter några veckor får Omar prova marklyft. Lisa sätter lätta viktskivor på skivstången. Omar böjer knäna, håller ryggen rak och lyfter stången från golvet tills han står upprätt.',
 'Sedan lägger han sig på bänken för att göra bänkpress. Lisa står bakom honom, så att hon kan ta stången om han inte orkar. – Lugnt och fint, säger hon. Ta det långsamt.',
 'Omar vill inte bli lika stor som de starkaste männen på gymmet. – Jag vill bara orka lyfta mina barn och bära hem mat från affären utan att få ont i ryggen, säger han.'],
 [ch('q1', 'detail', 'Hur ofta bör vuxna träna musklerna enligt Folkhälsomyndigheten?', ['Minst två gånger i veckan', 'Varje dag', 'En gång i månaden', 'Bara när man vill bygga muskler'],
     'Enligt Folkhälsomyndigheten bör vuxna träna musklerna minst två gånger i veckan.', '{少|すく}なくとも{週|しゅう}に2{回|かい}です。'),
  ch('q2', 'detail', 'Vad börjar Lisa med?', ['Övningar utan vikter', 'Tunga marklyft', 'Bänkpress', 'Bara maskiner'],
     'Lisa börjar med övningar utan vikter: armhävningar och knäböj.', 'ウエイトを{使|つか}わない{種目|しゅもく}から{始|はじ}めます。'),
  ch('q3', 'usage', 'Vad menar Lisa med ”Först tekniken, sedan vikterna”?', ['Man ska lära sig göra rörelsen rätt innan man lyfter tungt', 'Man ska köpa nya maskiner till gymmet', 'Man ska lyfta så tungt som möjligt direkt', 'Man ska alltid träna på maskiner'],
     '– Först tekniken, sedan vikterna, säger hon.', '{重|おも}いものを{持|も}ち{上|あ}げる{前|まえ}に、{正|ただ}しいフォームを{身|み}につけるという{意味|いみ}です。'),
  tf('q4', 'detail', 'I marklyft böjer Omar ryggen när han lyfter stången.', False,
     'Omar böjer knäna, håller ryggen rak och lyfter stången från golvet tills han står upprätt.', '{曲|ま}げるのはひざで、{背中|せなか}はまっすぐに{保|たも}ちます。'),
  tf('q5', 'inference', 'Omar tränar för att klara vardagen bättre.', True,
     '– Jag vill bara orka lyfta mina barn och bära hem mat från affären utan att få ont i ryggen, säger han.', '{子|こ}どもを{抱|だ}き{上|あ}げたり、{買|か}った{食|た}べ{物|もの}を{家|いえ}まで{運|はこ}んだりできるように{鍛|きた}えています。')])
conv = ('Ni pratar om att träna med vikter, på gym eller hemma.',
 ['Har du provat att träna med vikter? Vad tyckte du?', 'Vilka övningar kan man göra hemma utan redskap?',
  'Varför tror du att tekniken är så viktig när man lyfter?', 'Tränar du helst med maskiner eller med hantlar och skivstång?'])
vd(191, 'vikter-pa-gymmet', 'Vikter och övningar på gymmet', 'ジムのウエイトと{種目|しゅもく}',
   'Lär dig att prata om att träna med vikter: vad som finns på ett gym, vanliga övningar och varför rätt teknik är viktigare än tunga vikter.',
   'ウエイトトレーニングについて、ジムにある{器具|きぐ}、よくある{種目|しゅもく}、{重|おも}さより{正|ただ}しいフォームが{大切|たいせつ}な{理由|りゆう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'träning', 'gym'],
   factSources=[('Folkhälsomyndigheten rekommenderar att vuxna gör muskelstärkande fysisk aktivitet minst två gånger i veckan.', 'Folkhälsomyndigheten, Riktlinjer för fysisk aktivitet och stillasittande (2021)', 'årligen')])
