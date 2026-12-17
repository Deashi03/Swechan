import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.parti.3', defSv='En viss mängd varor som har gjorts, köpts eller skickats samtidigt.')
fix('s.partiledare.1', defSv='Den person som är ledare för ett parti.')
fix('s.lokalavdelning.1', examples=[
    {'sv': 'Partiets lokalavdelning träffas en gång i månaden.', 'ja': 'その{政党|せいとう}の{地方支部|ちほうしぶ}は{月|つき}に{一度|いちど}{集|あつ}まります。'},
    {'sv': 'Hon har ansvar för partiets lokalavdelning i staden.', 'ja': '{彼女|かのじょ}は{町|まち}にある{党|とう}の{地方支部|ちほうしぶ}の{責任者|せきにんしゃ}です。'}])
fix('s.ungdomsförbund.1', explanation={
    'sv': 'De flesta svenska riksdagspartier har ett ungdomsförbund. Där kan unga människor, upp till ungefär 30 år, diskutera politik och lära sig hur ett parti fungerar. Ungdomsförbunden har egna ledare och tycker ibland annorlunda än partiet.',
    'ja': 'スウェーデンの{国会|こっかい}に{議席|ぎせき}を{持|も}つ{政党|せいとう}の{多|おお}くには、{青年組織|せいねんそしき}があります。だいたい30{歳|さい}までの{若|わか}い{人|ひと}たちが{政治|せいじ}を{議論|ぎろん}し、{政党|せいとう}の{仕組|しく}みを{学|まな}びます。{青年組織|せいねんそしき}には{独自|どくじ}のリーダーがいて、{党|とう}と{意見|いけん}が{違|ちが}うこともあります。'})

fix('s.ungdomsförbund.1', examples=[
 {'sv': 'Hon började i partiets ungdomsförbund när hon var femton.', 'ja': '{彼女|かのじょ}は15{歳|さい}のときにその{党|とう}の{青年組織|せいねんそしき}に{入|はい}りました。'},
 {'sv': 'Ungdomsförbundet var emot partiets förslag.', 'ja': '{青年組織|せいねんそしき}は{党|とう}の{案|あん}に{反対|はんたい}しました。'}])
fix('s.partiprogram.1', examples=[
 {'sv': 'I partiprogrammet står det att partiet vill lägga mer pengar på skolan.', 'ja': '{党綱領|とうこうりょう}には、{党|とう}が{学校|がっこう}にもっとお{金|かね}を{使|つか}いたいと{書|か}いてあります。'},
 {'sv': 'Partiet antog ett nytt partiprogram.', 'ja': 'その{党|とう}は{新|あたら}しい{党綱領|とうこうりょう}を{採択|さいたく}しました。'}])
reading = ('Yuki går med i ett parti', [
 'Yuki har bott i Göteborg i sex år. Hon har alltid varit intresserad av politik, men hon har aldrig varit medlem i något parti. I våras bestämde hon sig för att engagera sig.',
 'Först läste hon partiprogrammen för flera riksdagspartier på nätet. Ett partiprogram är en text där partiet skriver vad det tycker och vad det vill göra. Till slut valde Yuki ett parti som tyckte som hon i de sakfrågor som var viktigast för henne: skolan och miljön.',
 'Det var lätt att gå med i partiet. Hon anmälde sig på nätet och betalade medlemsavgiften. Några dagar senare ringde någon från partiets lokalavdelning i Göteborg och bjöd in henne till ett möte. Lokalavdelningen träffas en gång i månaden på ett kafé.',
 'På mötet fanns både unga från ungdomsförbundet och äldre medlemmar som hade varit med i trettio år. En av dem förklarade hur partiet fungerar. Medlemmarna väljer partiledaren, som är partiets ansikte utåt. Partisekreteraren ser till att det praktiska arbetet fungerar, till exempel inför ett val.',
 'I höst ska partiet ha ett stort möte och välja en ny partiledare. Partisekreteraren har redan börjat planera mötet. Yuki vet inte vem hon ska rösta på än. Hennes svenska vänner tycker att det är lite roligt att hon har blivit så engagerad.'],
 [ch('q1', 'detail', 'Vilka sakfrågor var viktigast för Yuki?', ['Skolan och miljön', 'Skatter och trafik', 'Vården och polisen', 'Kontakten med andra länder'],
     'Till slut valde Yuki ett parti som tyckte som hon i de sakfrågor som var viktigast för henne: skolan och miljön.', 'ユキにとって{一番|いちばん}{大切|たいせつ}な{課題|かだい}は、{学校|がっこう}と{環境|かんきょう}でした。'),
  ch('q2', 'detail', 'Vad gjorde Yuki när hon gick med i partiet?', ['Hon anmälde sig på nätet och betalade medlemsavgiften', 'Hon skrev ett partiprogram', 'Hon blev partisekreterare', 'Hon gick till riksdagen'],
     'Hon anmälde sig på nätet och betalade medlemsavgiften.', 'ネットで{申|もう}し{込|こ}み、{会費|かいひ}を{払|はら}いました。'),
  tf('q3', 'detail', 'Lokalavdelningen träffas varje vecka.', False,
     'Lokalavdelningen träffas en gång i månaden på ett kafé.', '{地方支部|ちほうしぶ}は{月|つき}に{一度|いちど}、カフェで{集|あつ}まります。'),
  ch('q4', 'usage', 'Vem ser till att det praktiska arbetet i partiet fungerar?', ['Partisekreteraren', 'Partiledaren', 'Ungdomsförbundet', 'Statsministern'],
     'Partisekreteraren ser till att det praktiska arbetet fungerar, till exempel inför ett val.', '{選挙|せんきょ}の{準備|じゅんび}など、{党|とう}の{実務|じつむ}がうまくいくようにするのは{幹事長|かんじちょう}です。'),
  tf('q5', 'inference', 'Yuki har redan bestämt vem hon vill ha som ny partiledare.', False,
     'Yuki vet inte vem hon ska rösta på än.', 'ユキは、{誰|だれ}に{投票|とうひょう}するかまだ{決|き}めていません。')])
conv = ('Ni pratar om att vara medlem i ett parti eller en förening.',
 ['Är du eller har du varit medlem i en förening? Vad gjorde ni?', 'Vilka sakfrågor är viktigast för dig?',
  'Skulle du kunna tänka dig att gå med i ett parti? Varför eller varför inte?', 'Är det vanligt att unga är med i politiska ungdomsförbund i Japan?'])
gk(167, 'att-vara-med-i-ett-parti', 'Att vara med i ett parti', '{政党|せいとう}に{入|はい}る',
   'Lär dig berätta hur man blir medlem i ett svenskt parti, hur ett parti är ordnat och vad medlemmarna kan göra.',
   'スウェーデンの{政党|せいとう}にどうやって{入|はい}るのか、{政党|せいとう}がどのような{組織|そしき}なのか、そしてメンバーが{何|なに}をできるのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['politik', 'partier'])
