import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.klara-upp.1', examples=[{'sv': 'Vi pratade och klarade upp allt på fem minuter.', 'ja': '{話|はな}し{合|あ}って、5{分|ふん}ですべての{誤解|ごかい}を{解|と}きました。'}])

reading = ('Johan och Per', [
 'I höstas började Johan på en kvällskurs i matlagning. Han stiftade bekantskap med Kenji, som också var ny i stan. De slog följe till bussen efter kursen och pratade hela vägen. De bytte nummer innan de gick åt olika håll.',
 'Det blev en bra bekantskap, och nu träffas de varje vecka. En kväll berättade Johan om sin styvförälder. Hans mamma är gift med Per, och Johan och Per har inte pratat på ett år.',
 'Det började med ett bråk på mammas födelsedag. Per sa något om Johans jobb, och Johan blev arg och gick hem. – Ring honom, sa Kenji. Ni kan säkert klara upp det.',
 'Johan ringde Per, och de träffades på ett kafé. De pratade länge och öppet. Det var skönt att rensa luften. Per sa att han inte menade något illa, och att han alltid skulle backa upp Johan.',
 'Nu har de försonats, och de har bestämt sig för att lägga det bakom sig. På nästa födelsedag satt de bredvid varandra vid bordet, och mamma var glad.'],
 [ch('q1', 'detail', 'Var lärde Johan känna Kenji?', ['På en kvällskurs i matlagning', 'På jobbet', 'På bussen', 'På ett kafé'],
     'Han stiftade bekantskap med Kenji, som också var ny i stan.', 'ヨハンは{料理|りょうり}の{夜|よる}の{講座|こうざ}でケンジと{知|し}り{合|あ}いました。'),
  ch('q2', 'usage', 'Vad betyder det att de slog följe till bussen?', ['De gick tillsammans till bussen', 'De bråkade vid bussen', 'De sprang för att hinna med bussen', 'De tog olika bussar'],
     'De slog följe till bussen efter kursen och pratade hela vägen.', '「slå följe」は、しばらくいっしょに{歩|ある}いたり{行|い}ったりすることです。'),
  tf('q3', 'detail', 'Johan och Per hade inte pratat på ett år.', True,
     'Hans mamma är gift med Per, och Johan och Per har inte pratat på ett år.', 'ヨハンと{継父|けいふ}のペールは1{年|ねん}{話|はな}していませんでした。'),
  ch('q4', 'usage', 'Vad lovar Per när han säger att han ska backa upp Johan?', ['Att han ska stötta honom', 'Att han ska köra bil åt honom', 'Att han ska flytta', 'Att han ska ringa mamma'],
     'Per sa att han inte menade något illa, och att han alltid skulle backa upp Johan.', 'ペールは、いつもヨハンの{味方|みかた}をして{支|ささ}えると{約束|やくそく}しました。'),
  tf('q5', 'inference', 'Mamma är glad att Johan och Per är sams igen.', True,
     'På nästa födelsedag satt de bredvid varandra vid bordet, och mamma var glad.', '{次|つぎ}の{誕生日|たんじょうび}には{二人|ふたり}が{並|なら}んで{座|すわ}り、お{母|かあ}さんは{喜|よろこ}びました。'),
 ])
conv = ('Ni pratar om att lära känna nya människor och om att bli sams efter ett bråk.',
 ['Var stiftar man bekantskap med nya människor i en ny stad?', 'När brukar du byta nummer med någon du nyss har träffat?',
  'Är det lätt för dig att rensa luften efter ett bråk?', 'Vem brukar backa upp dig när det är svårt?'])
v2(160, 'lara-kanna-folk-och-bli-sams-igen', 'Lära känna folk och bli sams igen', '{人|ひと}と{知|し}り{合|あ}い、{仲直|なかなお}りする',
   'Lär dig berätta hur du lär känna nya människor och hur man pratar ut och blir vänner igen efter ett bråk.',
   '{新|あたら}しい{人|ひと}とどう{知|し}り{合|あ}うか、けんかのあとどう{話|はな}し{合|あ}って{仲直|なかなお}りするかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['relationer', 'vänskap', 'familj'])
