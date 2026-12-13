import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.protokoll.2', defSv='En text där polisen skriver ner det som har kommit fram, till exempel vad någon som har sett ett brott har sagt.',
    defJa='{犯罪|はんざい}を{見|み}た{人|ひと}の{話|はなし}など、わかったことを{警察|けいさつ}が{書|か}き{留|と}めた{文書|ぶんしょ}。',
    examples=[{'sv': 'Allt som kvinnan sa skrevs in i protokollet.', 'ja': 'その{女性|じょせい}の{話|はなし}はすべて{調書|ちょうしょ}に{書|か}き{込|こ}まれました。'}])
fix('s.protokoll.3', defSv='Regler för hur datorer ska skicka och ta emot information.',
    defJa='コンピューターが{情報|じょうほう}をどう{送|おく}り{受|う}けするかの{決|き}まり。')
fix('s.finansutskott.1', explanation={
    'sv': 'Finansutskottet är ett av riksdagens 15 utskott. Det bereder budgetpropositionen och bestämmer hur mycket pengar varje område ska få. Därför brukar finansutskottet räknas som ett av de viktigaste utskotten.',
    'ja': '「finansutskott」は{国会|こっかい}の15の{委員会|いいんかい}の{一|ひと}つです。{予算案|よさんあん}を{審議|しんぎ}し、それぞれの{分野|ぶんや}にいくら{割|わ}り{当|あ}てるかを{決|き}めます。そのため、もっとも{重要|じゅうよう}な{委員会|いいんかい}の{一|ひと}つとされています。'})
fix('s.debattera.1', explanation={
    'sv': 'Att debattera betyder att man diskuterar en fråga och att två eller flera sidor försöker få varandra, eller andra som lyssnar, att tycka som de själva. Man debatterar en fråga eller debatterar med någon. I riksdagen debatterar ledamöterna innan de röstar.',
    'ja': '「debattera」は、ある{問題|もんだい}について{議論|ぎろん}し、{二|ふた}つ{以上|いじょう}の{立場|たちば}が、お{互|たが}いや{聞|き}いている{人|ひと}に{自分|じぶん}と{同|おな}じ{考|かんが}えを{持|も}ってもらおうとすることです。「debattera en fråga（{問題|もんだい}を{討論|とうろん}する）」「debattera med någon（{誰|だれ}かと{討論|とうろん}する）」のように{使|つか}います。{国会|こっかい}では、{投票|とうひょう}の{前|まえ}に{議員|ぎいん}たちが{討論|とうろん}します。'})

fix('s.reservation.1', explanation={
 'sv': 'Om ledamöterna i ett utskott inte tycker likadant, bestämmer de flesta vad som ska stå i betänkandet. De som inte håller med kan skriva en reservation, och då får kammaren rösta mellan förslagen. Ordet reservation kan också betyda att man inte är helt säker: Jag har en liten reservation.',
 'ja': '{委員会|いいんかい}で{意見|いけん}がまとまらないとき、{報告書|ほうこくしょ}の{内容|ないよう}は{多数|たすう}の{委員|いいん}が{決|き}めます。{賛成|さんせい}しない{委員|いいん}は{少数意見|しょうすういけん}を{書|か}くことができ、そのとき{本会議|ほんかいぎ}は{案|あん}の{間|あいだ}で{投票|とうひょう}します。「reservation」には、「{少|すこ}し{疑問|ぎもん}がある」という{意味|いみ}もあります。'})
fix('s.konstitutionsutskott.1', explanation={
 'sv': 'Konstitutionsutskottet granskar varje år hur ministrarna har gjort sitt arbete och kan ge dem kritik. Det arbetar också med frågor om grundlagarna, till exempel rätten att säga vad man tycker. Alla riksdagsledamöter kan anmäla en minister till utskottet.',
 'ja': '「konstitutionsutskott」は{略|りゃく}して「KU」とも{呼|よ}ばれます。{毎年|まいとし}、{大臣|だいじん}たちが{仕事|しごと}をどう{行|おこな}ったかを{審査|しんさ}し、{批判|ひはん}することもできます。また、{表現|ひょうげん}の{自由|じゆう}など、{憲法|けんぽう}に{関|かん}する{問題|もんだい}も{扱|あつか}います。{国会議員|こっかいぎいん}は{誰|だれ}でも、{大臣|だいじん}を{憲法委員会|けんぽういいんかい}に{訴|うった}えることができます。'})
reading = ('Från utskott till debatt', [
 'När ett utskott har berett ett ärende, skriver det ett betänkande. I betänkandet står vad utskottet har kommit fram till och vad det föreslår att riksdagen ska besluta. Ibland håller utskottet först en utfrågning, där det ställer frågor till experter eller ministrar.',
 'Ledamöterna i ett utskott är inte alltid eniga. Då bestämmer de flesta vad som ska stå i betänkandet. De som inte håller med kan skriva en reservation, där de förklarar vad de tycker i stället. Allt som sägs och bestäms skrivs ner i ett protokoll.',
 'Sedan debatterar riksdagen betänkandet i kammaren. I en debatt försöker ledamöter från olika partier visa att deras förslag är bäst. Efter debatten röstar riksdagen, och om det finns en reservation får kammaren välja mellan förslagen.',
 'Två utskott har särskilt viktiga uppgifter. Finansutskottet arbetar med statsbudgeten och bestämmer hur mycket pengar varje område ska få. Konstitutionsutskottet arbetar med grundlagarna. Det gör också varje år en granskning av hur ministrarna har gjort sitt arbete.',
 'Granskningen kan sluta med kritik mot en minister, men också med att allt var i ordning. Debatten om granskningen brukar få mycket plats i tidningarna.'],
 [ch('q1', 'usage', 'Vad är ett betänkande?', ['En text där utskottet skriver vad det föreslår', 'Ett möte med experter', 'En debatt i kammaren', 'En lag som redan gäller'],
     'I betänkandet står vad utskottet har kommit fram till och vad det föreslår att riksdagen ska besluta.', '{報告書|ほうこくしょ}には、{委員会|いいんかい}の{結論|けつろん}と、{国会|こっかい}に{何|なに}を{決|き}めてほしいかが{書|か}かれています。'),
  ch('q2', 'detail', 'Vad kan de ledamöter göra som inte håller med de andra i utskottet?', ['Skriva en reservation', 'Hålla en utfrågning', 'Skriva protokollet', 'Granska ministrarna'],
     'De som inte håller med kan skriva en reservation, där de förklarar vad de tycker i stället.', '{賛成|さんせい}しない{委員|いいん}は、{自分|じぶん}の{考|かんが}えを{説明|せつめい}する{少数意見|しょうすういけん}を{書|か}くことができます。'),
  tf('q3', 'detail', 'Kammaren debatterar betänkandet innan den röstar.', True,
     'Efter debatten röstar riksdagen, och om det finns en reservation får kammaren välja mellan förslagen.', '{討論|とうろん}のあとで{国会|こっかい}は{投票|とうひょう}します。'),
  ch('q4', 'detail', 'Vilket utskott granskar hur ministrarna har gjort sitt arbete?', ['Konstitutionsutskottet', 'Finansutskottet', 'Utskottet för trafik', 'Inget utskott'],
     'Det gör också varje år en granskning av hur ministrarna har gjort sitt arbete.', '{憲法委員会|けんぽういいんかい}は{毎年|まいとし}、{大臣|だいじん}たちが{仕事|しごと}をどう{行|おこな}ったかを{審査|しんさ}します。'),
  tf('q5', 'inference', 'En granskning slutar alltid med kritik.', False,
     'Granskningen kan sluta med kritik mot en minister, men också med att allt var i ordning.', '{審査|しんさ}は{批判|ひはん}で{終|お}わることもありますが、{問題|もんだい}がなかったとわかることもあります。')])
conv = ('Ni pratar om debatter och om hur politiker granskas.',
 ['Har du sett en debatt i ett parlament? Vad tyckte du?', 'Är det bra att ledamöter kan skriva en reservation? Varför?',
  'Vem granskar ministrarna i Japan?', 'Vilken fråga skulle du vilja debattera med en politiker?'])
gk(204, 'riksdagsdebatter', 'Betänkanden och debatter', '{報告書|ほうこくしょ}と{討論|とうろん}',
   'Lär dig förklara hur ett utskott skriver fram ett förslag, hur riksdagen debatterar det och hur riksdagen granskar ministrarna.',
   '{委員会|いいんかい}がどのように{提案|ていあん}をまとめ、{国会|こっかい}がそれをどう{討論|とうろん}するのか、そして{国会|こっかい}が{大臣|だいじん}たちをどう{審査|しんさ}するのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'riksdag'],
   factSources=[('Ledamöter som inte håller med utskottets förslag kan anmäla reservation i betänkandet.', 'Riksdagsordningen 10 kap. (riksdagen.se)', 'årligen'),
                ('Konstitutionsutskottet granskar statsrådens tjänsteutövning och lämnar minst en gång om året ett betänkande om granskningen.', 'Regeringsformen 13 kap. 1 § (riksdagen.se)', 'årligen'),
                ('Riksdagen har 15 utskott.', 'Riksdagen: Riksdagens utskott (riksdagen.se)', 'årligen')])
