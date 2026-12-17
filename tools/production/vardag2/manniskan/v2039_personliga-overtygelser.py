import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.av-princip.1', explanation={'sv': 'Den som gör något av princip gör det för att det följer en regel som hen tror på, även när det blir svårt eller dyrt. Många väljer till exempel att inte flyga av princip, för att de vill skydda naturen, eller att aldrig köpa vissa saker. Ibland säger man det också om något man aldrig gör, nästan som en vana: hon svarar inte på reklamsamtal av princip.',
    'ja': '「av princip（{主義|しゅぎ}として）」{何|なに}かをする{人|ひと}は、{大変|たいへん}でもお{金|かね}がかかっても、{自分|じぶん}が{信|しん}じるきまりに{従|したが}ってそうします。たとえば{自然|しぜん}を{守|まも}りたいので{主義|しゅぎ}として{飛行機|ひこうき}に{乗|の}らない{人|ひと}や、ある{物|もの}を{決|けっ}して{買|か}わない{人|ひと}がたくさんいます。「{彼女|かのじょ}は{主義|しゅぎ}として{営業電話|えいぎょうでんわ}には{出|で}ない」のように、{習慣的|しゅうかんてき}に{決|けっ}してしないことについても{使|つか}います。'})
fix('s.principfast.1', explanation={'sv': 'En principfast människa följer sina principer, även när andra försöker få hen att ändra sig eller när det kostar något. Det är oftast ett positivt ord, nära rakryggad. Men den som är alltför principfast kan också uppfattas som en person som aldrig vill ändra sig och som är svår att komma överens med.',
    'ja': '「principfast」な{人|ひと}は、ほかの{人|ひと}に{考|かんが}えを{変|か}えさせられそうになっても、{損|そん}をしても、{自分|じぶん}の{原則|げんそく}に{従|したが}います。たいていはよい{意味|いみ}で、「rakryggad（まっすぐな）」に{近|ちか}い{言葉|ことば}です。でも、あまりに{原則|げんそく}にこだわりすぎると、{決|けっ}して{考|かんが}えを{変|か}えない、{折|お}り{合|あ}いをつけにくい{人|ひと}だと{思|おも}われることもあります。'})
fix('s.gå-emot.1', explanation={'sv': 'Att gå emot något betyder att man gör tvärtom mot det man borde eller det någon vill. Man kan gå emot sina principer, det man själv tror på eller sina föräldrar.',
    'ja': '「gå emot」は、すべきことや{誰|だれ}かが{望|のぞ}むことと{反対|はんたい}のことをすることです。{自分|じぶん}の{原則|げんそく}や、{自分|じぶん}が{信|しん}じていること、{両親|りょうしん}に{逆|さか}らうことができます。'})

reading = ('Sofia säger ifrån', [
 'Sofia har en dotter som är sex månader. Under dotterns spädbarnstid är Sofia hemma från jobbet. Hon har mycket tid att tänka på vad hon står för och vad hon vill lära sin dotter.',
 'Sofia har många principer. Hon äter till exempel inte kött av princip. I många år har hon kämpat för djurens rätt i en förening.',
 'En dag skriver hennes bror Daniel ett elakt skämt om en kollega på nätet. Sofia blir ledsen. Hon skriver under skämtet att hon tar avstånd från det. – Jag tycker om dig, men det här går emot allt jag tror på, skriver hon.',
 'Daniel blir arg. Han tycker att hon borde ha ringt honom i stället. Men Sofias vän Anna tycker att hon var rakryggad. – Det är inte lätt att säga nej till sin egen familj, säger Anna.',
 'Sofias mamma säger att Sofia alltid har varit principfast, redan som barn. – Du har integritet, säger hon. Men glöm inte att prata med Daniel också. Samma kväll ringer Sofia sin bror, och de pratar i en timme.',
 ], [
  ch('q1', 'detail', 'Varför är Sofia hemma från jobbet?', ['Hon har en liten dotter.', 'Hon är sjuk.', 'Hon har semester.', 'Hon har slutat på jobbet.'],
     'Under dotterns spädbarnstid är Sofia hemma från jobbet.', '{娘|むすめ}が{赤|あか}ちゃんの{間|あいだ}、ソフィアは{仕事|しごと}を{休|やす}んで{家|いえ}にいます。'),
  tf('q2', 'detail', 'Sofia äter kött ibland.', False,
     'Hon äter till exempel inte kött av princip.', 'ソフィアは{主義|しゅぎ}として{肉|にく}を{食|た}べません。'),
  ch('q3', 'usage', 'Vad gör Sofia när hon ”tar avstånd från” skämtet?', ['Hon säger tydligt att hon inte står för det.', 'Hon skrattar åt det.', 'Hon skickar det till sina vänner.', 'Hon glömmer det.'],
     'Hon skriver under skämtet att hon tar avstånd från det.', 'ソフィアは、そのジョークには{同意|どうい}できないとはっきり{書|か}きました。'),
  ch('q4', 'inference', 'Varför blir Daniel arg?', ['Han ville att Sofia skulle prata med honom direkt.', 'Han tycker inte om Anna.', 'Sofia skrev ett skämt om honom.', 'Sofia glömde hans födelsedag.'],
     'Han tycker att hon borde ha ringt honom i stället.', 'ダニエルは、ソフィアが{代|か}わりに{電話|でんわ}してくれればよかったと{思|おも}っています。'),
  tf('q5', 'inference', 'Sofias mamma vill att Sofia och Daniel ska prata med varandra.', True,
     'Men glöm inte att prata med Daniel också.', 'お{母|かあ}さんは「ダニエルとも{話|はな}すのを{忘|わす}れないで」と{言|い}っています。'),
 ])
conv = ('Ni pratar om principer och om att stå för det man tycker.',
 ['Har du någon princip som du alltid följer?', 'Har du någon gång sagt ifrån när en vän eller en släkting gjorde fel?', 'Är det bättre att säga ifrån öppet eller att prata i enrum?', 'Vem tycker du är rakryggad? Varför?'])
v2(39, 'personliga-overtygelser', 'Personliga övertygelser', '{個人|こじん}の{信念|しんねん}',
   'Lär dig berätta vad du tror på och vilka regler du följer, och säga att du inte håller med om något.',
   '{自分|じぶん}が{何|なに}を{信|しん}じ、どんなきまりを{守|まも}っているかを{話|はな}し、{何|なに}かに{同意|どうい}できないと{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'värderingar', 'relationer'])
