import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.elnät.1', explanation={'sv': 'Elnätet är som ett stort nät av ledningar över hela landet. Spänningen är mycket hög i de stora kraftledningarna och lägre i kablarna som går in i husen. När elnätet skadas, till exempel av hårda vindar, blir det strömavbrott.',
 'ja': '{送電網|そうでんもう}は、{国|くに}じゅうに{張|は}りめぐらされた{大|おお}きな{網|あみ}のようなものです。{大|おお}きな{送電線|そうでんせん}では{電圧|でんあつ}がとても{高|たか}く、{家|いえ}に{入|はい}るケーブルでは{低|ひく}くなっています。{強|つよ}い{風|かぜ}などで{送電網|そうでんもう}が{壊|こわ}れると、{停電|ていでん}になります。'})
reading = ('Från laddning till elnät', [
 'Två laddningar påverkar varandra med en kraft. Lika laddningar stöter bort varandra, och olika laddningar dras till varandra. Coulombs lag säger hur stor kraften är. Den blir större ju större laddningarna är, och mindre ju längre ifrån varandra de är. Om avståndet blir dubbelt så stort, blir kraften fyra gånger mindre.',
 'Runt en laddning finns ett elektriskt fält. Man kan inte se det, men man kan rita det med fältlinjer. Pilarna visar åt vilket håll kraften går, från plus mot minus. Där linjerna ligger tätt är fältet starkt.',
 'I många skolor finns en van de Graaff-generator. Den samlar mycket laddning på en stor kula av metall. Om man rör vid kulan får varje hårstrå samma laddning, och då reser sig håret.',
 'I naturen blir de elektriska fälten mycket större. Under ett åskväder samlas laddning i molnen, och det blir ett starkt fält mellan molnet och marken. Till slut hoppar laddningen genom luften som en blixt.',
 'I ett batteri är laddningarna skilda åt. Elektronerna går ut från minuspolen, genom sladden och lampan, och tillbaka till pluspolen. Hemma kommer elen i stället från elnätet. Den förs i kraftledningar från kraftverken, och spänningen är mycket hög i de stora ledningarna.',
 'Hur tjock en kabel ska vara beror på hur mycket ström den ska föra. En kabel med större tvärsnittsarea har lägre resistans. Om kabeln är för tunn blir den varm, och då kan den gå sönder eller till och med börja brinna.'],
 [ch('q1', 'detail', 'Vad händer med kraften enligt Coulombs lag om avståndet blir dubbelt så stort?', ['Den blir fyra gånger mindre', 'Den blir dubbelt så stor', 'Den blir hälften så stor', 'Den blir inte annorlunda'],
     'Om avståndet blir dubbelt så stort, blir kraften fyra gånger mindre.', '{距離|きょり}が2{倍|ばい}になると、{力|ちから}は4{分|ぶん}の1になります。'),
  ch('q2', 'usage', 'Vad visar fältlinjerna?', ['Åt vilket håll kraften går', 'Hur tjock kabeln är', 'Var minuspolen är', 'Hur mycket ström som går'],
     'Pilarna visar åt vilket håll kraften går, från plus mot minus.', '{矢印|やじるし}は、{力|ちから}がどちらの{方向|ほうこう}にはたらくかを{示|しめ}しています。'),
  tf('q3', 'inference', 'Håret reser sig eftersom hårstråna får samma laddning och stöter bort varandra.', True,
     'Om man rör vid kulan får varje hårstrå samma laddning, och då reser sig håret.', 'ヴァンデグラフ{起電機|きでんき}の{球|たま}に{触|さわ}ると、{髪|かみ}の{毛|け}がみな{同|おな}じ{電荷|でんか}をもつので、{髪|かみ}が{逆立|さかだ}ちます。'),
  tf('q4', 'detail', 'Elektronerna i ett batteri går ut från pluspolen.', False,
     'Elektronerna går ut från minuspolen, genom sladden och lampan, och tillbaka till pluspolen.', '{電子|でんし}はマイナス{極|きょく}から{出|で}て、{導線|どうせん}と{電球|でんきゅう}を{通|とお}り、プラス{極|きょく}へ{戻|もど}ります。'),
  ch('q5', 'inference', 'Varför ska en spis ha en tjock kabel?', ['Den behöver mycket ström, och en tunn kabel blir varm', 'Den har ett starkt elektriskt fält', 'Den är kopplad till minuspolen', 'Den står nära en kraftledning'],
     'Om kabeln är för tunn blir den varm, och då kan den gå sönder eller till och med börja brinna.', 'ケーブルが{細|ほそ}すぎると{熱|あつ}くなり、{壊|こわ}れたり、{燃|も}え{出|だ}したりすることもあります。')])
conv = ('Ni pratar om elektricitet i naturen och hemma.',
 ['Har du provat en van de Graaff-generator eller sett en? Vad hände?', 'Vad gör du när det blir åskväder?',
  'Har du varit med om ett strömavbrott? Vad gjorde du då?', 'Varför tror du att man inte får gå nära en kraftledning som har gått sönder?'])
fd(145, 'elektriska-falt-och-elnatet', 'Elektriska fält och elnätet', '{電場|でんば}と{送電網|そうでんもう}',
   'Lär dig förklara hur laddningar påverkar varandra, hur man ritar ett elektriskt fält och hur elen kommer från kraftverket hem till dig.',
   '{電荷|でんか}どうしがどのように{力|ちから}をおよぼし{合|あ}うか、{電場|でんば}をどう{描|えが}くか、そして{電気|でんき}が{発電所|はつでんしょ}から{家|いえ}までどう{届|とど}くかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'elektricitet'])
