import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ritbord.1', explanation={
 'sv': 'Förr ritade man alla ritningar för hand vid ett ritbord, med linjaler och pennor. I dag gör nästan alla det i datorn, men ett ritbord kan fortfarande finnas hos dem som ritar hus och hos konstnärer. Ordet används ibland bildligt: en idé som bara finns på ritbordet är inte byggd än.',
 'ja': '{昔|むかし}は、{定規|じょうぎ}とペンを{使|つか}って{製図台|せいずだい}ですべての{図面|ずめん}を{手|て}でかいていました。{今|いま}ではほとんどの{人|ひと}がパソコンでかきますが、{家|いえ}を{設計|せっけい}する{人|ひと}や{芸術家|げいじゅつか}のところには{今|いま}も{製図台|せいずだい}があることがあります。{比喩的|ひゆてき}にも{使|つか}われ、「på ritbordet（{製図台|せいずだい}の{上|うえ}）」にしかないアイデアは、まだ{形|かたち}になっていないという{意味|いみ}です。'})
reading = ('Från ritbord till dator', [
 'En sak har tre dimensioner, men ett papper har bara två. Därför ritar man saken i flera vyer, alltså bilder från olika håll. Oftast ritar man den framifrån, från sidan och ovanifrån, och lägger vyerna bredvid varandra. Tillsammans visar de hur saken ser ut från alla håll. Från sidan ser man till exempel hur tjock en telefon är, medan man ovanifrån ser hur stor skärmen är.',
 'Men vyerna visar bara utsidan. Hur ser saken ut på insidan? Tänk dig att du skär itu ett äpple. Då ser du kärnorna, som inte syns utifrån. På en ritning kan man göra likadant: man låtsas skära itu saken och ritar det man då ser. Det kallas ett tvärsnitt.',
 'En sprängskiss fungerar på ett annat sätt. Där skär man inte igenom saken, utan ritar alla delar en bit från varandra, i rätt ordning. Då ser man hur de sitter ihop. Sprängskisser finns ofta i beskrivningar till möbler som man ska bygga ihop själv.',
 'Förr ritade man alla ritningar för hand vid ett ritbord, ett stort snett bord med linjaler och pennor. I dag gör nästan alla det i ett CAD-program i datorn. Där kan man ändra ett mått på några sekunder och skriva ut nya ritningar direkt.',
 'I ett CAD-program bygger man en CAD-modell, en sak som finns i datorn med längd, bredd och höjd. Man kan vrida den och titta på den från alla håll. Först ritar man varje detalj för sig, till exempel ett lock eller en axel. Sedan sätter man ihop detaljerna i en sammanställning, som visar hela produkten. Där kan man se om alla delar passar ihop innan något tillverkas.'],
 [ch('q1', 'detail', 'Vilka vyer ritar man oftast?', ['Framifrån, från sidan och ovanifrån', 'Bara framifrån', 'Underifrån och bakifrån', 'Från insidan'],
     'Oftast ritar man den framifrån, från sidan och ovanifrån, och lägger vyerna bredvid varandra.', 'たいてい、{前|まえ}、{横|よこ}、{上|うえ}から{見|み}た{図|ず}をかきます。'),
  tf('q2', 'inference', 'Ett tvärsnitt visar det som inte syns utifrån.', True,
     'På en ritning kan man göra likadant: man låtsas skära itu saken och ritar det man då ser.', '{断面図|だんめんず}は、{物|もの}を{切|き}ったと{考|かんが}えて、{外|そと}からは{見|み}えない{内側|うちがわ}をかいたものです。'),
  ch('q3', 'usage', 'Var hittar man ofta en sprängskiss?', ['I beskrivningen till en möbel', 'På en karta', 'I en bok om äpplen', 'På ett kvitto'],
     'Sprängskisser finns ofta i beskrivningar till möbler som man ska bygga ihop själv.', '{分解図|ぶんかいず}は、{自分|じぶん}で{組|く}み{立|た}てる{家具|かぐ}の{説明書|せつめいしょ}によく{載|の}っています。'),
  tf('q4', 'detail', 'I dag ritar de flesta fortfarande vid ett ritbord.', False,
     'I dag gör nästan alla det i ett CAD-program i datorn.', '{今|いま}ではほとんどの{人|ひと}がパソコンのCADソフトでかいています。'),
  ch('q5', 'inference', 'Varför sätter man ihop detaljerna i en sammanställning?', ['För att se om alla delar passar ihop', 'För att göra delarna mindre', 'För att skära itu dem', 'För att rita dem för hand'],
     'Där kan man se om alla delar passar ihop innan något tillverkas.', '{組立図|くみたてず}で、{作|つく}る{前|まえ}にすべての{部品|ぶひん}がうまく{合|あ}うかを{確|たし}かめられます。')])
conv = ('Ni pratar om ritningar, beskrivningar och att bygga saker.',
 ['Har du byggt ihop en möbel med hjälp av en sprängskiss? Hur gick det?', 'Har du provat ett CAD-program eller något annat program för att rita?',
  'Tror du att det är bättre att lära sig rita för hand först? Varför?', 'Vilken sak hemma skulle du vilja se ett tvärsnitt av?'])
fd(375, 'tvarsnitt-och-vyer', 'Tvärsnitt och vyer', '{断面図|だんめんず}と{投影図|とうえいず}',
   'Lär dig förklara hur man visar en sak från olika håll och inifrån på en ritning, och hur man ritar och sätter ihop delar i datorn.',
   '{図面|ずめん}で{物|もの}をいろいろな{方向|ほうこう}や{内側|うちがわ}から{示|しめ}す{方法|ほうほう}、そしてパソコンで{部品|ぶひん}をかいて{組|く}み{合|あ}わせる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ritning', 'teknik', 'CAD'])
