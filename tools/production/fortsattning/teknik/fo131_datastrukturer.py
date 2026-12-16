import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.distribution.1', defSv='När varor, appar eller filmer delas ut till kunder och användare.',
    defJa='{品物|しなもの}やアプリや{映画|えいが}を、{顧客|こきゃく}や{利用者|りようしゃ}に{届|とど}けること。',
    explanation={'sv': 'Distribution handlar om hur något når ut till dem som ska ha det. Förr betydde det mest bilar som körde varor till butiker; i dag kan en app nå miljontals telefoner på en dag genom appbutiker. Skillnaden mot driftsättning är att driftsättning sker på företagets egna servrar, medan distribution betyder att appen skickas ut till användarnas egna enheter.',
                 'ja': '「distribution」は、{何|なに}かを{必要|ひつよう}な{人|ひと}にどう{届|とど}けるかということです。{昔|むかし}は{主|おも}に{車|くるま}で{品物|しなもの}を{店|みせ}に{運|はこ}ぶことでしたが、{今|いま}はアプリがアプリストアを{通|とお}じて{一日|いちにち}で{何百万台|なんびゃくまんだい}もの{電話|でんわ}に{届|とど}くこともあります。「driftsättning（デプロイ）」との{違|ちが}いは、デプロイが{会社|かいしゃ}{自身|じしん}のサーバーで{行|おこな}われるのに{対|たい}し、distributionはアプリを{利用者|りようしゃ}{自身|じしん}の{機器|きき}に{送|おく}り{出|だ}すことです。'})
fix('s.distribution.2', defSv='En variant av ett fritt operativsystem, med vissa appar och inställningar.',
    defJa='{自由|じゆう}なOSの{一種|いっしゅ}で、{特定|とくてい}のアプリや{設定|せってい}がついたもの。')
fix('s.datastruktur.1', defSv='Det sätt som en app eller ett system ordnar och sparar data på, så att det går lätt att hitta och ändra.',
    defJa='アプリやシステムがデータを{並|なら}べて{保存|ほぞん}するしかた。{見|み}つけたり{変|か}えたりしやすくするためのもの。',
    explanation={'sv': 'Om data är saker i ett hem, är datastrukturen sättet att förvara dem: i en hylla, i lådor eller i en hög. Programmeraren väljer datastruktur efter vad appen ska göra mest: hitta saker snabbt, lägga till nya eller ta ut dem i rätt ordning. Ordet struktur betyder ordning i allmänhet; en datastruktur är just ordningen för data i en dator.',
                 'ja': 'データを{家|いえ}の{中|なか}の{物|もの}にたとえると、データ{構造|こうぞう}はそのしまい{方|かた}です。{棚|たな}に{並|なら}べるのか、{箱|はこ}に{入|い}れるのか、{積|つ}み{重|かさ}ねるのか、ということです。プログラマーは、アプリが{一番|いちばん}よくすること、つまり{速|はや}く{見|み}つけるのか、{新|あたら}しいものを{加|くわ}えるのか、{正|ただ}しい{順番|じゅんばん}で{取|と}り{出|だ}すのかによってデータ{構造|こうぞう}を{選|えら}びます。「struktur」は{一般|いっぱん}に「{構造|こうぞう}、まとまり」という{意味|いみ}ですが、「datastruktur」はコンピューターの{中|なか}のデータの{並|なら}べ{方|かた}のことです。'})
fix('s.kö.2', explanation={'sv': 'En kö i en app fungerar som kön i en butik: den som kom först får hjälp först, och den som kommer sist ställer sig längst bak. Datorer använder köer för till exempel samtal till kundtjänst, dokument som ska skrivas ut och meddelanden som ska skickas. En stack fungerar tvärtom: där tas det som kom in sist ut först.',
    'ja': 'アプリのキューは、{店|みせ}の{列|れつ}と{同|おな}じしくみです。{先|さき}に{来|き}た{人|ひと}が{先|さき}に{対応|たいおう}してもらい、{最後|さいご}に{来|き}た{人|ひと}は{一番|いちばん}{後|うし}ろに{並|なら}びます。コンピューターは、たとえばカスタマーサービスへの{電話|でんわ}、{印刷|いんさつ}する{文書|ぶんしょ}、{送信|そうしん}するメッセージなどにキューを{使|つか}います。「stack（スタック）」はその{逆|ぎゃく}で、{最後|さいご}に{入|はい}ったものが{最初|さいしょ}に{取|と}り{出|だ}されます。'})
fix('s.stack.1', defSv='En stor hög av hö eller halm, som man lägger ute på en äng eller en åker.',
    defJa='{牧草地|ぼくそうち}や{畑|はたけ}に{積|つ}み{上|あ}げた、{干|ほ}し{草|くさ}やわらの{大|おお}きな{山|やま}。')
fix('s.stack.2', explanation={'sv': 'Tänk på en hög med rena tallrikar i köket: man lägger den nya tallriken överst och tar också den översta när man behöver en. Så fungerar en stack. När du trycker på ”ångra” i en app tas det senaste du gjorde bort först, eftersom appen har sparat dina steg i en stack. I en kö är det tvärtom: det som kom in först tas ut först. Ordet uttalas som stack i ”han stack”, men betyder något helt annat.',
    'ja': '{台所|だいどころ}の{洗|あら}った{皿|さら}の{山|やま}を{思|おも}い{浮|う}かべてください。{新|あたら}しい{皿|さら}は{一番|いちばん}{上|うえ}に{置|お}き、{使|つか}うときも{一番|いちばん}{上|うえ}の{皿|さら}を{取|と}ります。スタックはこのしくみです。アプリで「{元|もと}に{戻|もど}す」を{押|お}すと、{最後|さいご}にしたことから{先|さき}に{取|と}り{消|け}されます。アプリがあなたの{操作|そうさ}をスタックに{保存|ほぞん}しているからです。キューはその{逆|ぎゃく}で、{先|さき}に{入|はい}ったものが{先|さき}に{出|で}ます。{発音|はつおん}は「han stack（{彼|かれ}は{刺|さ}した・{去|さ}った）」の「stack」と{同|おな}じですが、{意味|いみ}はまったく{違|ちが}います。'})
fix('s.träd.2', defSv='I matematik: en figur av punkter och linjer som grenar sig från en punkt högst upp, där linjerna aldrig bildar en ring.',
    defJa='{数学|すうがく}で、{一番|いちばん}{上|うえ}の{一点|いってん}から{枝分|えだわ}かれしていく、{線|せん}が{輪|わ}にならない{点|てん}と{線|せん}の{図|ず}。',
    explanation={'sv': 'Ett träd i matematik är en graf där allt hänger ihop, men där linjerna aldrig bildar en ring. Man ritar det oftast upp och ner: roten högst upp och löven längst ner. Ett släktträd och mapparna i en dator är vanliga exempel.',
                 'ja': '{数学|すうがく}の「träd」は、すべてがつながっていて、しかも{線|せん}が{輪|わ}にならないグラフです。たいてい{上下|じょうげ}{逆|ぎゃく}さまに{描|か}き、{根|ね}を{一番|いちばん}{上|うえ}に、{葉|は}を{一番|いちばん}{下|した}に{置|お}きます。{家系図|かけいず}やコンピューターのフォルダーがよくある{例|れい}です。'})
fix('s.hierarkisk.1', explanation={'sv': 'Något är hierarkiskt när det är byggt i nivåer: överst finns en sak eller en person, och under den finns flera på varje nivå. Mappar i en dator, ett släktträd och ett företag med chefer och personal är hierarkiska. Svenska arbetsplatser beskrivs ofta som lite hierarkiska, eftersom chefen och personalen pratar med varandra på samma nivå.',
    'ja': '{階層的|かいそうてき}とは、いくつかの{段|だん}でできていることです。{一番|いちばん}{上|うえ}に{一|ひと}つのものや{一人|ひとり}の{人|ひと}がいて、その{下|した}の{段|だん}ごとに{複数|ふくすう}のものがあります。コンピューターのフォルダー、{家系図|かけいず}、{上司|じょうし}と{社員|しゃいん}のいる{会社|かいしゃ}は{階層的|かいそうてき}です。スウェーデンの{職場|しょくば}は、{上司|じょうし}と{社員|しゃいん}が{対等|たいとう}に{話|はな}すので、あまり{階層的|かいそうてき}ではないとよく{言|い}われます。'})
fix('s.uppsättning.2', defSv='När en teater spelar en berättelse på sitt eget sätt och visar den för människor som tittar.')

reading = ('Att ordna data', [
 'När en app ska spara uppgifter måste programmeraren bestämma hur de ska ordnas. Det sättet kallas en datastruktur. Valet beror på vad appen ska göra mest: hitta något snabbt, lägga till nytt eller ta ut saker i rätt ordning.',
 'Två enkla datastrukturer är kö och stack. I en kö tas det som kom in först också ut först, precis som när människor väntar på sin tur hos läkaren. En skrivare använder en kö: dokumenten skrivs ut i den ordning de kom.',
 'I en stack är det tvärtom. Det som lades in sist tas ut först, som en hög med tallrikar. Därför tas det senaste du gjorde bort först när du trycker på ”ångra”.',
 'Många uppgifter är hierarkiska, alltså ordnade i nivåer där vissa delar står över andra. Då passar ett träd. Ett träd består av noder, punkter som är kopplade med linjer. Den översta noden kallas roten, och från den grenar sig resten ut. Mapparna i en dator är ett bra exempel: alla mappar ligger på någon nivå under roten. När man ritar trädet hamnar roten högst upp, fast ett riktigt träd har roten i marken.',
 'Varje nod kan innehålla en uppsättning uppgifter, till exempel namn, adress och telefonnummer för en patient.',
 'När appen är klar måste den nå användarna. Det kallas distribution. Förr såldes mjukvara på skivor i butiker, men i dag sker distributionen nästan alltid genom appbutiker på nätet.'],
 [ch('q1', 'detail', 'Vad tas ut först i en kö?', ['Det som kom in först', 'Det som lades in sist', 'Det som är viktigast', 'Roten'],
     'I en kö tas det som kom in först också ut först, precis som när människor väntar på sin tur hos läkaren.', 'キューでは、{先|さき}に{入|はい}ったものが{先|さき}に{取|と}り{出|だ}されます。'),
  tf('q2', 'detail', 'Roten är den översta noden i ett träd.', True,
     'Den översta noden kallas roten, och från den grenar sig resten ut.', '{一番|いちばん}{上|うえ}のノードを「rot（ルート）」と{呼|よ}びます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Mapparna i datorn är ordnade i nivåer. De är ___.”', ['hierarkiska', 'långsamma', 'tomma', 'snabba'],
     'Många uppgifter är hierarkiska, alltså ordnade i nivåer där vissa delar står över andra.', 'いくつかの{段|だん}に{並|なら}んでいるものは「hierarkisk（{階層的|かいそうてき}）」です。'),
  tf('q4', 'inference', 'Funktionen ”ångra” bygger på en kö.', False,
     'Därför tas det senaste du gjorde bort först när du trycker på ”ångra”.', '{最後|さいご}にしたことが{先|さき}に{消|き}えるので、キューではなくスタックです。'),
  ch('q5', 'inference', 'Hur får de flesta användare en ny app i dag?', ['Genom en appbutik på nätet', 'På en skiva i en butik', 'Genom en kö hos läkaren', 'Med brev'],
     'Förr såldes mjukvara på skivor i butiker, men i dag sker distributionen nästan alltid genom appbutiker på nätet.', '{今|いま}はほとんどの{場合|ばあい}、ネットのアプリストアを{通|とお}じて{配布|はいふ}されます。')])
conv = ('Ni pratar om hur saker ordnas i datorer och i vardagen.',
 ['Hur ordnar du mapparna i din dator eller mobil?', 'Var i vardagen ser du köer och stackar?',
  'Är din arbetsplats eller skola hierarkisk? På vilket sätt?', 'Hur brukar du hitta och hämta nya appar?'])
fo(131, 'datastrukturer', 'Datastrukturer', 'データ{構造|こうぞう}',
   'Lär dig förklara enkla datastrukturer som kö, stack och träd, och hur en app når ut till användarna.',
   'キュー、スタック、ツリーのような{簡単|かんたん}なデータ{構造|こうぞう}と、アプリが{利用者|りようしゃ}に{届|とど}くしくみを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'it', 'programmering'])
