import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.lok.1', defSv='En tung maskin på spår som har motorn och drar vagnar efter sig.')
fix('s.spårfordon.1', defSv='Allt som kör på spår, till exempel ett tåg, ett lok eller en spårvagn.',
 explanation={'sv': 'Spårfordon är ett samlingsord för allt som kör på spår: tåg, lok, spårvagnar och tunnelbanor. Ordet är vanligt i nyheter och på arbetsplatser, till exempel när en region köper nya spårfordon. I vardagen säger man oftare tåg eller spårvagn.',
 'ja': '「spårfordon」は、{列車|れっしゃ}、{機関車|きかんしゃ}、{路面電車|ろめんでんしゃ}、{地下鉄|ちかてつ}の{車両|しゃりょう}など、レールの{上|うえ}を{走|はし}るものをまとめて{呼|よ}ぶ{言葉|ことば}です。{地域|ちいき}が{新|あたら}しい{車両|しゃりょう}を{買|か}うときなど、ニュースや{職場|しょくば}でよく{使|つか}われます。ふだんの{会話|かいわ}では「tåg」や「spårvagn」のほうがよく{使|つか}われます。'})
fix('s.ellok.1', defSv='En maskin på spår som drar ett tåg med kraft från el.',
 explanation={'sv': 'Ett ellok får sin el från kontaktledningen ovanför spåret. Det drar tåg med saker, och ibland också tåg med människor. Ellok är tystare än diesellok och släpper inte ut någon rök.',
 'ja': '{電気機関車|でんききかんしゃ}は、{線路|せんろ}の{上|うえ}の{架線|かせん}から{電気|でんき}を{取|と}ります。{貨物列車|かもつれっしゃ}を{引|ひ}き、ときには{旅客列車|りょかくれっしゃ}も{引|ひ}きます。ディーゼル{機関車|きかんしゃ}より{静|しず}かで、{煙|けむり}も{出|だ}しません。'})
fix('s.diesellok.1', defSv='En maskin som drar ett tåg på spår där det inte finns någon kontaktledning.')
fix('s.personvagn.1', examples=[{'sv': 'Tåget till Kiruna har sex personvagnar och en restaurangvagn.', 'ja': 'キルナ{行|ゆ}きの{列車|れっしゃ}には、{客車|きゃくしゃ}が6{両|りょう}と{食堂車|しょくどうしゃ}が1{両|りょう}あります。'}])
reading = ('Vad är egentligen ett tåg?', [
 'I vardagen säger vi bara tåg, men inom järnvägen finns det många ord för olika sorters spårfordon. Det viktigaste är skillnaden mellan tåg som dras av ett lok och tåg som har motorerna i vagnarna.',
 'Ett lok är en tung maskin som drar vagnar efter sig. Det finns inga resenärer i loket, bara föraren, som sitter i förarhytten längst fram. Ett ellok får sin kraft från kontaktledningen ovanför spåret. Ett diesellok har en egen motor och kan därför köra på spår där det inte finns någon kontaktledning. Det låter mer och släpper ut rök.',
 'Ett lok kan dra både personvagnar, där resenärerna sitter, och godsvagnar med varor som timmer, malm eller containrar. Långa tåg med gods dras nästan alltid av lok.',
 'De flesta persontåg i Sverige i dag är i stället motorvagnar. Då sitter motorerna under golvet, och resenärerna sitter i samma vagnar. Ett tågsätt är en grupp vagnar som alltid sitter ihop, med en förarhytt i varje ände. När det är många resenärer kan man koppla ihop två eller tre tågsätt till ett längre tåg.',
 'Ett tåg med lok måste ha loket i rätt ände. Förr fick man flytta loket vid ändstationen innan tåget kunde åka tillbaka. I dag har många sådana tåg en styrvagn i andra änden. Den har ingen motor, men den har en förarhytt. På tillbakavägen sitter föraren i styrvagnen, och loket skjuter tåget bakifrån.'],
 [ch('q1', 'detail', 'Var får ett ellok sin kraft ifrån?', ['Från kontaktledningen', 'Från en egen motor med diesel', 'Från styrvagnen', 'Från godsvagnarna'],
     'Ett ellok får sin kraft från kontaktledningen ovanför spåret.', '{電気機関車|でんききかんしゃ}は、{線路|せんろ}の{上|うえ}の{架線|かせん}から{力|ちから}を{得|え}ます。'),
  tf('q2', 'detail', 'I en motorvagn sitter motorerna under golvet.', True,
     'Då sitter motorerna under golvet, och resenärerna sitter i samma vagnar.', 'その{場合|ばあい}、モーターは{床|ゆか}の{下|した}にあり、{乗客|じょうきゃく}は{同|おな}じ{車両|しゃりょう}に{座|すわ}ります。'),
  ch('q3', 'usage', 'Vilken sorts vagn används för malm och timmer?', ['Godsvagn', 'Personvagn', 'Styrvagn', 'Motorvagn'],
     'Ett lok kan dra både personvagnar, där resenärerna sitter, och godsvagnar med varor som timmer, malm eller containrar.', '{機関車|きかんしゃ}は、{乗客|じょうきゃく}が{座|すわ}る{客車|きゃくしゃ}も、{丸太|まるた}や{鉱石|こうせき}、コンテナなどの{荷物|にもつ}を{積|つ}んだ{貨車|かしゃ}も{引|ひ}けます。'),
  ch('q4', 'inference', 'Varför används diesellok fortfarande?', ['Vissa spår saknar kontaktledning', 'De är tystare än ellok', 'De har plats för resenärer', 'De släpper inte ut rök'],
     'Ett diesellok har en egen motor och kan därför köra på spår där det inte finns någon kontaktledning.', 'ディーゼル{機関車|きかんしゃ}は{自分|じぶん}のエンジンを{持|も}っているので、{架線|かせん}のない{線路|せんろ}も{走|はし}れます。'),
  tf('q5', 'inference', 'Med en styrvagn behöver man inte flytta loket vid ändstationen.', True,
     'På tillbakavägen sitter föraren i styrvagnen, och loket skjuter tåget bakifrån.', '{帰|かえ}りは{運転士|うんてんし}が{制御客車|せいぎょきゃくしゃ}に{座|すわ}り、{機関車|きかんしゃ}が{後|うし}ろから{列車|れっしゃ}を{押|お}します。')])
conv = ('Ni pratar om tåg och om att resa med tåg.',
 ['Hur ofta reser du med tåg? Vart?', 'Vad är skillnaden mellan tågen i Sverige och i Japan, tycker du?',
  'Skulle du vilja sitta i förarhytten en gång? Varför?', 'Varför tror du att gods i Sverige ofta går med tåg?'])
fd(226, 'lok-och-motorvagnar', 'Lok och motorvagnar', '{機関車|きかんしゃ}と{動力車|どうりょくしゃ}',
   'Lär dig förklara skillnaden mellan olika sorters järnvägsfordon och hur ett tåg är sammansatt.',
   'いろいろな{種類|しゅるい}の{鉄道車両|てつどうしゃりょう}の{違|ちが}いと、{列車|れっしゃ}がどのように{組|く}み{立|た}てられているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'järnväg'])
