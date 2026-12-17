import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Olika sorters borgar', [
 'Alla borgar såg inte likadana ut. Hur en borg var byggd berodde på var den låg och vad den skulle skydda. Men alla hade samma mål: att vara så svåra att ta som möjligt. Därför försökte man befästa dem på olika sätt.',
 'En av de äldsta borgtyperna i Europa är borgkullen. Man byggde upp en hög backe av jord, grävde en vallgrav runt den och satte ett torn av trä på toppen. En höjdborg ligger i stället högt uppe på ett berg, där fienden måste gå uppför för att nå den. En vattenborg är omgiven av en sjö eller en bred vallgrav, så att man bara kan komma dit över en bro eller med båt. I Skåne finns flera sådana borgar.',
 'Ett kastell är en liten men mycket stark borg. Den byggdes ofta för att skydda en viktig plats, till exempel en hamn eller vägen in till en stad. Kastellet behövde inte vara stort. Det viktiga var att det kunde stoppa fienden på rätt plats.',
 'Under en belägring visade det sig hur bra försvarsverken var. Försvararna sköt från tornen och murarna, ofta med armborst, som kunde skjuta genom en rustning. En stark borg kunde hålla stånd i flera månader och slå tillbaka anfall efter anfall, även om fienden var många fler.',
 'När kanonerna blev bättre på 1500-talet kunde de flesta gamla borgar inte längre stå emot. Många revs eller fick förfalla. I dag är en borgruin ofta allt som finns kvar: några murar och kanske ett torn. Men ruinerna visar fortfarande hur människor en gång försökte skydda sig.',
 ], [
  ch('q1', 'detail', 'Hur byggde man en borgkulle?', ['Man byggde upp en hög backe av jord med ett torn på toppen', 'Man byggde borgen på en ö', 'Man byggde den högt uppe på ett berg', 'Man byggde den i en hamn'],
     'Man byggde upp en hög backe av jord, grävde en vallgrav runt den och satte ett torn av trä på toppen.', '{土|つち}で{高|たか}い{丘|おか}を{築|きず}き、まわりに{堀|ほり}を{掘|ほ}って、{頂上|ちょうじょう}に{木|き}の{塔|とう}を{建|た}てました。'),
  ch('q2', 'usage', 'Hur kom man till en vattenborg?', ['Över en bro eller med båt', 'Uppför ett berg', 'Genom en tunnel', 'Med häst över fälten'],
     'En vattenborg är omgiven av en sjö eller en bred vallgrav, så att man bara kan komma dit över en bro eller med båt.', '{水城|みずじろ}は{湖|みずうみ}や{幅広|はばひろ}い{堀|ほり}に{囲|かこ}まれているので、{橋|はし}か{船|ふね}でしか{行|い}けません。'),
  tf('q3', 'detail', 'Ett kastell var alltid en mycket stor borg.', False,
     'Kastellet behövde inte vara stort.', '「kastell」は{大|おお}きい{必要|ひつよう}はありませんでした。'),
  ch('q4', 'detail', 'Vad kunde ett armborst göra enligt texten?', ['Skjuta genom en rustning', 'Slå sönder en mur', 'Skjuta över ett berg', 'Bygga en bro'],
     'Försvararna sköt från tornen och murarna, ofta med armborst, som kunde skjuta genom en rustning.', '{守|まも}る{側|がわ}は、{鎧|よろい}を{貫|つらぬ}くことのできる{弩|いしゆみ}で、{塔|とう}や{城壁|じょうへき}から{射|い}ました。'),
  tf('q5', 'inference', 'Bättre kanoner var en orsak till att många borgar blev ruiner.', True,
     'När kanonerna blev bättre på 1500-talet kunde de flesta gamla borgar inte längre stå emot.', '1500{年代|ねんだい}に{大砲|たいほう}が{進歩|しんぽ}すると、ほとんどの{古|ふる}い{城|しろ}はもう{持|も}ちこたえられなくなりました。'),
 ])
conv = ('Ni jämför olika sorters borgar och slott.',
 ['Vilken borgtyp tycker du verkar svårast att ta? Varför?', 'Finns det japanska slott som är byggda på berg eller omgivna av vatten?', 'Har du besökt en borgruin? Vad kändes det som att vara där?', 'Varför tror du att människor tycker om att besöka gamla ruiner?'])
fd(311, 'kastell-och-borgtyper', 'Kastell och borgtyper', '{要塞|ようさい}と{城|しろ}の{種類|しゅるい}',
   'Lär dig beskriva olika sorters medeltida borgar och hur de försvarades. Du kan också förklara på svenska varför de flesta borgar blev ruiner när kanonerna blev bättre.',
   'さまざまな{種類|しゅるい}の{中世|ちゅうせい}の{城|しろ}と、それらがどう{守|まも}られたかを{説明|せつめい}できるようになります。また、{大砲|たいほう}が{進歩|しんぽ}したとき、ほとんどの{城|しろ}が{廃墟|はいきょ}になった{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'medeltid', 'borgar'])
