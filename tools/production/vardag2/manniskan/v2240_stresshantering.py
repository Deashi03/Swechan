import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.gå-in-i-väggen.1', synonyms=[{'senseId': 's.utbränd.1', 'relation': 'near'}], explanation={'sv': 'Att gå in i väggen är ett vardagligt uttryck för att bli helt utmattad av stress. Det betyder att man har arbetat för hårt och haft för mycket stress så länge att kroppen och hjärnan plötsligt säger stopp. Egentligen betyder det att springa rakt in i en vägg, och bilden visar att det händer snabbt och känns som en krock.',
 'ja': '「gå in i väggen」は、ストレスで{燃|も}え{尽|つ}きることを{表|あらわ}すくだけた{表現|ひょうげん}です。{働|はたら}きすぎ、ストレスが{長|なが}く{続|つづ}いたために、{体|からだ}と{脳|のう}が{突然|とつぜん}「ストップ」と{言|い}う{状態|じょうたい}を{指|さ}します。{文字|もじ}どおりには「{壁|かべ}にまっすぐぶつかる」という{意味|いみ}で、それが{急|きゅう}に{起|お}こり、{衝突|しょうとつ}のように{感|かん}じられることを{表|あらわ}しています。'})
fix('s.mindfulness.1', explanation={'sv': 'Mindfulness är ett sätt där man tränar på att lägga märke till det som händer just nu, till exempel sin andning eller ljuden runt omkring. Man försöker märka sina tankar utan att tycka att de är bra eller dåliga. Mindfulness används i stresshantering och inom sjukvården i Sverige.',
 'ja': '「mindfulness（マインドフルネス）」は、{呼吸|こきゅう}やまわりの{音|おと}など、{今起|いまお}きていることに{気|き}づく{練習|れんしゅう}をする{方法|ほうほう}です。{自分|じぶん}の{考|かんが}えに{気|き}づいても、それをよい・{悪|わる}いと{判断|はんだん}しないようにします。スウェーデンではストレス{管理|かんり}や{医療|いりょう}の{場|ば}で{使|つか}われています。'},
 usageNote={'sv': 'Målet med mindfulness är att lägga märke till det som händer just nu, inte i första hand att slappna av. En avslappningsövning och annan avslappning handlar mer om att få kroppen lugn.',
 'ja': 'マインドフルネスの{目的|もくてき}は、まず{今|いま}{起|お}きていることに{気|き}づくことで、リラックスすることではありません。リラクゼーションの{練習|れんしゅう}（avslappningsövning）やそのほかのリラックス（avslappning）は、{体|からだ}を{落|お}ち{着|つ}かせることのほうが{中心|ちゅうしん}です。'})

reading = ('För mycket stress', [
 'Anders arbetar på ett stort företag. Den senaste tiden har arbetsbelastningen varit hög. Han jobbar under tidspress, svarar på mejl på kvällen och känner sig pressad hela tiden.',
 'Han sover dåligt, har ont i magen och glömmer saker. – Det är varningssignaler, säger hans chef. Din stressnivå är för hög. Om du inte gör något kan du bli sjuk.',
 'Anders vet vad det betyder. Förra året var det en kollega som gick in i väggen och inte kunde arbeta på sex månader.',
 'Anders går en kurs i stresshantering. Där lär han sig att säga nej när han har för mycket att göra, och att ta en paus varje timme.',
 'Ledaren för kursen visar också en avslappningsövning och lite mindfulness. – Alla behöver avslappning och tid för sig själva, säger hon. Ingen är stresstålig hela tiden.'],
 [ch('q1', 'detail', 'Hur känner sig Anders på jobbet?', ['Pressad', 'Glad', 'Ensam', 'Lugn'],
     'Han jobbar under tidspress, svarar på mejl på kvällen och känner sig pressad hela tiden.', 'アンデシュはいつもプレッシャーを{感|かん}じています。'),
  tf('q2', 'detail', 'Chefen tycker att Anders stressnivå är för hög.', True,
     'Din stressnivå är för hög.', '{上司|じょうし}は、ストレスの{度合|どあ}いが{高|たか}すぎると{言|い}っています。'),
  ch('q3', 'usage', 'Vad betyder det att kollegan gick in i väggen?', ['Kollegan blev så utmattad av stress att hen inte kunde arbeta', 'Kollegan gick in i en vägg på kontoret', 'Kollegan fick ett nytt jobb', 'Kollegan flyttade'],
     'Förra året var det en kollega som gick in i väggen och inte kunde arbeta på sex månader.', '「gå in i väggen」は、ストレスで{燃|も}え{尽|つ}きて{働|はたら}けなくなるという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad lär sig Anders på kursen?', ['Att säga nej när han har för mycket att göra', 'Att jobba snabbare', 'Att svara på mejl på natten', 'Att sova mindre'],
     'Där lär han sig att säga nej när han har för mycket att göra, och att ta en paus varje timme.', '{仕事|しごと}が{多|おお}すぎるときに{断|ことわ}ることと、{毎時間|まいじかん}{休憩|きゅうけい}することを{学|まな}びます。'),
  tf('q5', 'inference', 'Ledaren för kursen tycker att man ska klara stress hela tiden.', False,
     'Ingen är stresstålig hela tiden.', 'いつもストレスに{強|つよ}い{人|ひと}はいない、と{言|い}っています。'),
 ])
conv = ('Ni pratar om stress och om hur man kan hantera den.',
 ['Vilka varningssignaler märker du när du är stressad?', 'Hur ofta tar du en paus när du arbetar eller pluggar?',
  'Har du provat mindfulness eller en avslappningsövning?', 'Är det vanligt att gå in i väggen i Japan?'])
v2(240, 'hantera-stress-pa-jobbet', 'Stresshantering', 'ストレスへの{対処|たいしょ}',
   'Lär dig prata om stress på jobbet, känna igen varningssignaler och berätta vad man kan göra för att må bättre.',
   '{職場|しょくば}のストレスについて{話|はな}し、{危険信号|きけんしんごう}に{気|き}づき、{気分|きぶん}をよくするために{何|なに}ができるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['hälsa', 'arbete', 'stress'])
