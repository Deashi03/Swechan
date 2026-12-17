import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ögla.1', examples=[{'sv': 'Gör en ögla på snöret och dra tråden genom den.', 'ja': 'ひもで{輪|わ}を{作|つく}り、そこに{糸|いと}を{通|とお}します。'}])
fix('s.silvertråd.1', examples=[{'sv': 'Armbandet är gjort av silvertråd och små blå pärlor.', 'ja': 'このブレスレットは{銀線|ぎんせん}と{小|ちい}さな{青|あお}いビーズでできています。'}])

reading = ('Naokos första ring', [
 'Naoko har alltid tyckt om smycken. Hemma gör hon armband och halsband av glaspärlor som hon sätter på en tunn tråd. Nu vill hon lära sig mer, så hon har börjat på en kurs i silversmide.',
 'Första kvällen får alla en bit silvertråd. Läraren visar hur man böjer tråden till en ögla. Naoko gör många små öglor, sätter en blå pärla i varje och har snart ett armband.',
 'Veckan efter gör de ringar. Naoko hamrar silvret så att ytan får ett mönster. Sedan måste hon sätta ihop ändarna, och det är svårt, så läraren hjälper henne. Till sist arbetar hon länge med ringen tills den blir blank.',
 'Karin, som sitter bredvid, gör en berlock till sin dotters armband: ett litet hjärta som ska hänga i kedjan. Hon vill gravera dotterns namn på baksidan.',
 'Sista kvällen har gruppen en liten tävling. Alla röstar på det finaste smycket, och läraren räknar ihop rösterna. Karins hjärta vinner, och prispengarna räcker till ny silvertråd till hela gruppen.',
 'Hemma lägger Naoko ringen i en liten låda. Den är inte perfekt, men den är handgjord, och ingen annan har en likadan.',
 ], [
  ch('q1', 'detail', 'Vad gör Naoko hemma innan hon börjar på kursen?', ['Armband och halsband av glaspärlor', 'Ringar av silver', 'Berlocker av guld', 'Lådor av trä'],
     'Hemma gör hon armband och halsband av glaspärlor som hon sätter på en tunn tråd.', '{家|いえ}では、ガラスのビーズを{細|ほそ}い{糸|いと}に{通|とお}して、ブレスレットやネックレスを{作|つく}っています。'),
  ch('q2', 'detail', 'Vad gör Naoko av silvertråden första kvällen?', ['Ett armband', 'En kedja', 'En ring', 'Ett hjärta'],
     'Naoko gör många små öglor, sätter en blå pärla i varje och har snart ett armband.', 'ナオコは{小|ちい}さな{輪|わ}をたくさん{作|つく}り、それぞれに{青|あお}いビーズをつけて、ブレスレットを{作|つく}ります。'),
  ch('q3', 'usage', 'Varför hamrar Naoko silvret?', ['För att ytan ska få ett mönster', 'För att ringen ska bli större', 'För att sätta fast en sten', 'För att ringen ska bli blank'],
     'Naoko hamrar silvret så att ytan får ett mönster.', '{表面|ひょうめん}に{模様|もよう}をつけるために、{銀|ぎん}をハンマーでたたきます。'),
  tf('q4', 'detail', 'Karin vill gravera sitt eget namn på berlocken.', False,
     'Hon vill gravera dotterns namn på baksidan.', 'カリンは{自分|じぶん}ではなく、{娘|むすめ}の{名前|なまえ}を{裏|うら}に{刻|きざ}みたいと{思|おも}っています。'),
  tf('q5', 'inference', 'Naoko är nöjd med ringen fast den inte är perfekt.', True,
     'Den är inte perfekt, men den är handgjord, och ingen annan har en likadan.', '{完璧|かんぺき}ではありませんが、{手作|てづく}りで、{同|おな}じものを{持|も}っている{人|ひと}はいません。'),
 ])
conv = ('Ni pratar om smycken och om att göra saker för hand.',
 ['Har du gjort ett smycke eller något annat för hand?', 'Vilka smycken tycker du om att ha på dig?', 'Vad är bra med handgjorda saker?', 'Vilken kurs i hantverk skulle du vilja gå?'])
v2(29, 'gora-egna-smycken', 'Göra egna smycken', '{手作|てづく}りのアクセサリー',
   'Lär dig berätta hur man gör enkla smycken av pärlor och silver på en kurs, och vad som är svårt eller roligt med det.',
   '{講座|こうざ}でビーズや{銀|ぎん}を{使|つか}って{簡単|かんたん}なアクセサリーを{作|つく}る{方法|ほうほう}と、どこが{難|むずか}しいか、{楽|たの}しいかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'hantverk', 'smycken'])
