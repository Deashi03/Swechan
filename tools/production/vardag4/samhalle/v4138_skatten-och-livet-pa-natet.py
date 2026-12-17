import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En fråga om skatt', [
 'Yuki säljer egna koppar och skålar på nätet. I våras skulle hon deklarera för första gången i Sverige, och hon var osäker. Är pengarna från försäljningen skattepliktiga?',
 'Hon frågade i en grupp på nätet, och många svarade snällt. – Lön och vinst från ett företag är skattepliktiga, skrev en kvinna. Men barnbidraget är skattefritt. En man berättade att han fick kvarskatt förra året, eftersom han hade haft två jobb.',
 'Men ett nättroll skrev att Yuki borde lära sig svenska innan hon ställde frågor. Yuki blev ledsen. Andra i gruppen skrev att hon inte skulle svara. – Sådant är näthat, och det kan man anmäla, skrev någon.',
 'Yuki tänkte på sin dotter, som blev utsatt för nätmobbning i skolan förra året. Det var en svår tid för hela familjen.',
 'Efter det började Yuki använda mobilen mindre. – Appar kan vara beroendeframkallande, säger hon. Och man hamnar lätt i en filterbubbla. Nu läser hon nyheterna i tidningen i stället. I juni kom en glad nyhet: hon fick skatteåterbäring.'],
 [ch('q1', 'detail', 'Vad var Yuki osäker på när hon skulle deklarera?', ['Om pengarna från försäljningen var skattepliktiga', 'Om hon fick sälja koppar på nätet', 'Om barnbidraget var skattefritt', 'Om hon hade två jobb'],
     'Är pengarna från försäljningen skattepliktiga?', 'ユキは、{販売|はんばい}で{得|え}たお{金|かね}に{税金|ぜいきん}がかかるかどうかがわかりませんでした。'),
  tf('q2', 'usage', 'Den som har två jobb kan få betala skatt i efterhand.', True,
     'En man berättade att han fick kvarskatt förra året, eftersom han hade haft två jobb.', '{仕事|しごと}を{二|ふた}つ{持|も}っていた{男性|だんせい}は、{後|あと}から{税金|ぜいきん}を{追加|ついか}で{払|はら}うことになりました。'),
  ch('q3', 'inference', 'Varför skrev nättrollet elaka saker?', ['För att göra Yuki ledsen och skapa bråk', 'För att hjälpa Yuki', 'För att sälja något', 'För att svara på frågan om skatt'],
     'Men ett nättroll skrev att Yuki borde lära sig svenska innan hon ställde frågor.', '{荒|あ}らしは{質問|しつもん}に{答|こた}えず、ユキを{傷|きず}つけてけんかを{起|お}こそうとしています。'),
  tf('q4', 'detail', 'Yukis dotter har blivit mobbad på nätet.', True,
     'Yuki tänkte på sin dotter, som blev utsatt för nätmobbning i skolan förra året.', 'ユキの{娘|むすめ}は{去年|きょねん}、{学校|がっこう}でネットいじめにあいました。'),
  ch('q5', 'detail', 'Vad hände i juni?', ['Yuki fick skatteåterbäring.', 'Yuki fick kvarskatt.', 'Yuki slutade sälja koppar.', 'Yuki deklarerade.'],
     'I juni kom en glad nyhet: hon fick skatteåterbäring.', '6{月|がつ}に、ユキは{税金|ぜいきん}の{還付|かんぷ}を{受|う}けました。')])
conv = ('Du pratar med en vän om skatt och om att vara aktiv på nätet.',
 ['Hur deklarerar man i Sverige, och hur gör man i Japan?', 'Vad gör du om någon skriver något elakt till dig på nätet?',
  'Tror du att du lever i en filterbubbla? Varför eller varför inte?', 'Hur kan skolor och föräldrar arbeta mot nätmobbning?'])
v4(138, 'skatten-och-livet-pa-natet', 'Skatten och livet på nätet', '{税金|ぜいきん}とネットの{生活|せいかつ}',
   'Lär dig förstå vad man ska betala skatt på och prata om problem som man kan möta i grupper och appar på nätet.',
   '{何|なに}に{税金|ぜいきん}がかかるかを{理解|りかい}し、ネットのグループやアプリで{出会|であ}う{問題|もんだい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['samhälle', 'skatt', 'internet'])
