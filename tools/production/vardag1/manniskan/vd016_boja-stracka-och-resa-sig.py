import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Idrott efter matten', [
 'Klassen har haft matte i två timmar. Nu är det äntligen idrott, och alla vill sträcka på benen.',
 'I idrottshallen sitter eleverna först på golvet. När läraren Lena kommer in, reser sig alla. Hon ber dem stå i en ring.',
 '– Sträck armarna upp mot taket, säger Lena. Sedan ska eleverna sträcka ut armarna åt sidorna. Lena visar hur man ska böja sig fram och ta i golvet. Man får gärna böja på knäna.',
 'Efter det gör de tjugo knäböjar. Sedan ska alla lägga sig ner på mattorna. Först ska de ligga på rygg, och sedan ska de ligga på mage och lyfta armarna.',
 'Till sist leker de en lek. När musiken slutar ska man huka sig snabbt. Albin sätter sig på huk, och Ida kryper ihop som en liten boll. När musiken börjar igen måste alla ställa sig upp.',
 'Innan lektionen slutar frågar Lena om någon har en fråga. Ida räcker upp handen. – Får vi leka den leken nästa gång också?'],
 [ch('q1', 'detail', 'Vad har klassen gjort innan idrotten?', ['Haft matte', 'Sprungit', 'Ätit lunch', 'Haft musik'],
     'Klassen har haft matte i två timmar.', 'クラスは2{時間|じかん}、{数学|すうがく}の{授業|じゅぎょう}を{受|う}けていました。'),
  ch('q2', 'detail', 'Vad gör eleverna när Lena kommer in?', ['De reser sig', 'De lägger sig ner', 'De springer ut', 'De räcker upp handen'],
     'När läraren Lena kommer in, reser sig alla.', 'レーナ{先生|せんせい}が{入|はい}ってくると、みんな{立|た}ち{上|あ}がります。'),
  tf('q3', 'detail', 'Eleverna måste ha raka knän när de försöker ta i golvet.', False,
     'Man får gärna böja på knäna.', '{床|ゆか}に{触|さわ}るとき、{膝|ひざ}を{曲|ま}げてもかまいません。'),
  ch('q4', 'usage', 'Vilket uttryck betyder att man går en liten stund efter att ha suttit länge?', ['Sträcka på benen', 'Sträcka ut armarna', 'Sätta sig på huk', 'Böja på knäna'],
     'Nu är det äntligen idrott, och alla vill sträcka på benen.', '「sträcka på benen」は、{長|なが}く{座|すわ}っていたあとで{少|すこ}し{体|からだ}を{動|うご}かすことです。'),
  tf('q5', 'inference', 'Ida tyckte om leken.', True,
     '– Får vi leka den leken nästa gång också?', 'イーダは{次|つぎ}もそのゲームをしたいと{言|い}っているので、{楽|たの}しかったのでしょう。')])
conv = ('Ni pratar om rörelser och om att sitta stilla länge.',
 ['Hur ofta reser du dig när du sitter länge?', 'Kan du ta i golvet utan att böja på knäna?', 'Hur många knäböjar orkar du göra?', 'Vilka lekar hade ni på idrotten när du gick i skolan?'])
vd(16, 'boja-stracka-och-resa-sig', 'Böja, sträcka och resa sig', '{体|からだ}を{曲|ま}げる、{伸|の}ばす、{立|た}ち{上|あ}がる',
   'Lär dig förstå och ge enkla instruktioner om hur kroppen ska röra sig, till exempel på en idrottslektion.',
   '{体育|たいいく}の{授業|じゅぎょう}などで、{体|からだ}の{動|うご}かし{方|かた}についての{簡単|かんたん}な{指示|しじ}を{理解|りかい}したり{出|だ}したりできるようになります。',
   'A2', reading, conv, tags=['kroppen', 'rörelse'])
