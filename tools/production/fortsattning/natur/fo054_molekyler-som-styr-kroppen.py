import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.pollen.1', defSv='Ett fint gult pulver från blommor och träd, som många får problem med på våren.',
 defJa='{花|はな}や{木|き}から{出|で}る{細|こま}かい{黄色|きいろ}い{粉|こな}。{春|はる}になると、{多|おお}くの{人|ひと}がこれに{悩|なや}まされる。')
fix('s.blockera.2', explanation={
 'sv': 'Att blockera något är att stå i vägen så att det inte kommer fram. Det kan vara en väg, en dörr eller en receptor i en cell. En medicin kan till exempel blockera en receptor, så att signalen inte når fram.',
 'ja': '「blockera」は、じゃまをして{何|なに}かが{通|とお}れないようにすることです。{道|みち}やドア、{細胞|さいぼう}の{受容体|じゅようたい}などをふさぐときに{使|つか}います。たとえば{薬|くすり}が{受容体|じゅようたい}をふさぐと、シグナルが{届|とど}かなくなります。'})
fix('s.histamin.1', defSv='Ett ämne som kroppen släpper ut vid en allergi. Det gör att det kliar och att man får rinnande näsa.',
 defJa='アレルギーのときに{体|からだ}が{出|だ}す{物質|ぶっしつ}。かゆみや{鼻水|はなみず}の{原因|げんいん}になる。',
 explanation={
 'sv': 'Histamin är en signalmolekyl som vissa celler i kroppen släpper ut när de tror att något är farligt, till exempel pollen. Histaminet binder till receptorer och gör att det sväller och kliar i näsan och ögonen. Många allergitabletter blockerar histaminets receptorer.',
 'ja': 'ヒスタミンは、{体|からだ}の{一部|いちぶ}の{細胞|さいぼう}が、{花粉|かふん}などを{危険|きけん}だと{判断|はんだん}したときに{出|だ}すシグナル{分子|ぶんし}です。ヒスタミンが{受容体|じゅようたい}に{結合|けつごう}すると、{鼻|はな}や{目|め}が{腫|は}れてかゆくなります。アレルギーの{薬|くすり}の{多|おお}くは、ヒスタミンの{受容体|じゅようたい}をふさぎます。'})
fix('s.läkemedel.1', defSv='Medicin som man använder för att förebygga eller lindra sjukdomar eller för att bli frisk.',
 defJa='{病気|びょうき}を{予防|よぼう}したり、{和|やわ}らげたり、{治|なお}したりするための{薬|くすり}。')
reading = ('Molekyler som bär meddelanden och gener', [
 'I kroppen finns det många viktiga molekyler. Några bär meddelanden mellan celler, och en enda sorts molekyl bär hela arvsmassan.',
 'På våren är det mycket pollen i luften. Den som har allergi mot pollen reagerar starkt på det. Vissa celler i näsan och ögonen tror att pollenet är farligt och släpper ut histamin. Histaminet binder till receptorer, och då kliar det och rinner ur näsan.',
 'Många läkemedel mot allergi blockerar receptorerna för histamin. Då kan histaminet inte binda till dem, och signalen når inte fram. Koffein verkar på ett liknande sätt. Det blockerar receptorer i hjärnan för ett ämne som gör oss trötta. Därför känner man sig piggare efter en kopp kaffe.',
 'Den molekyl som bär arvsmassan heter DNA. Den består av två långa kedjor av nukleotider, som sitter efter varandra som pärlor på ett band. De två kedjorna är vridna runt varandra i en dubbelspiral, ungefär som en vriden stege.',
 'RNA liknar DNA, men det har oftast bara en kedja. Cellen gör kopior av sina gener i form av RNA och använder dem när den bygger proteiner.'],
 [ch('q1', 'detail', 'Vad släpper cellerna ut när de tror att pollenet är farligt?', ['Histamin', 'Koffein', 'RNA', 'Nukleotider'],
     'Vissa celler i näsan och ögonen tror att pollenet är farligt och släpper ut histamin.', '{花粉|かふん}を{危険|きけん}だと{判断|はんだん}した{細胞|さいぼう}は、ヒスタミンを{出|だ}します。'),
  ch('q2', 'usage', 'Hur verkar många läkemedel mot allergi?', ['De blockerar receptorerna för histamin', 'De tar bort pollenet', 'De gör mer histamin', 'De ändrar DNA:t'],
     'Många läkemedel mot allergi blockerar receptorerna för histamin.', 'アレルギーの{薬|くすり}の{多|おお}くは、ヒスタミンの{受容体|じゅようたい}をふさぎます。'),
  tf('q3', 'inference', 'Koffein gör att signalen om trötthet inte når fram.', True,
     'Det blockerar receptorer i hjärnan för ett ämne som gör oss trötta.', 'カフェインは{眠|ねむ}くさせる{物質|ぶっしつ}の{受容体|じゅようたい}をふさぐので、{眠|ねむ}けのシグナルが{届|とど}きません。'),
  ch('q4', 'detail', 'Vilken form har DNA?', ['En dubbelspiral', 'En enda rak kedja', 'En boll', 'Ett lås'],
     'De två kedjorna är vridna runt varandra i en dubbelspiral, ungefär som en vriden stege.', 'DNAは、2{本|ほん}の{鎖|くさり}がねじれ{合|あ}った{二重|にじゅう}らせんの{形|かたち}をしています。'),
  tf('q5', 'detail', 'RNA har oftast två kedjor, precis som DNA.', False,
     'RNA liknar DNA, men det har oftast bara en kedja.', 'RNAはふつう1{本|ぽん}の{鎖|くさり}しかありません。')])
conv = ('Ni pratar om allergier, kaffe och arvsmassa.',
 ['Har du eller någon du känner allergi? Mot vad?', 'Hur mycket kaffe eller te dricker du varje dag?',
  'Är pollenallergi vanligt i Japan? När på året är det värst?', 'Vad skulle du vilja veta om ditt eget DNA?'])
fo(54, 'molekyler-som-styr-kroppen', 'Molekyler som styr kroppen', '{体|からだ}をコントロールする{分子|ぶんし}',
   'Lär dig förklara vad som händer i kroppen vid en allergi, hur läkemedel och koffein kan blockera signaler och hur DNA och RNA är byggda.',
   'アレルギーのとき{体|からだ}の{中|なか}で{何|なに}が{起|お}こるか、{薬|くすり}やカフェインがどのようにシグナルをふさぐか、そしてDNAとRNAがどのような{構造|こうぞう}をしているかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'molekyler'])
