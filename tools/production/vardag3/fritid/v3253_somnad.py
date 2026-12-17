import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.sömnad.1', defSv='Att sy, till exempel kläder, för hand eller med en maskin.')
fix('s.sy.1', defSv='Sätta ihop tyg med nål och tråd eller med en maskin, eller göra kläder på det sättet.')
fix('s.sy.2', defSv='Stänga ett sår med stygn.')
fix('s.tyg.1', examples=[{'sv': 'Jag köpte två meter tyg med blommor till en kjol.', 'ja': 'スカートを{作|つく}るために、{花柄|はながら}の{生地|きじ}を２メートル{買|か}いました。'}])
fix('s.nåla.1', defSv='Sätta ihop eller hålla något på plats med knappnålar, till exempel två bitar tyg eller ett mönster på tyget.')
reading = ('En kjol till Mia', [
 'Aiko har hittat ett tyg med blommor i en tygaffär och vill sy en kjol till Mia. Hon har inte hållit på med sömnad sedan skolan i Japan, men hon har lånat en symaskin av Eriks mamma.',
 'Först mäter hon Mia med ett måttband. Sedan lägger hon mönstret på tyget och nålar fast det med knappnålar. Hon klipper till två delar och lämnar en centimeter extra runt om.',
 'Nu ska hon trä symaskinen. Tråden från trådrullen ska gå genom flera små hål och till sist genom nålen. Det tar tio minuter. Sedan syr Aiko ihop delarna på båda sidorna.',
 'Mia provar kjolen. Den är för stor. Aiko får ta bort tråden på ena sidan och sy den en gång till. Hon sätter tillbaka alla knappnålar i nåldynan så att ingen trampar på dem.',
 'Till sist syr hon kanten längst ner för hand med små stygn. Mia är nöjd och vill ha en likadan kjol till sin docka. Av bitarna som blev över tänker Aiko sy ett litet lapptäcke.'],
 [ch('q1', 'detail', 'Vad gör Aiko innan hon klipper till tyget?', ['Hon nålar fast mönstret på tyget', 'Hon syr ihop delarna', 'Hon provar kjolen på Mia', 'Hon syr kanten för hand'],
     'Sedan lägger hon mönstret på tyget och nålar fast det med knappnålar.', '{型紙|かたがみ}を{布|ぬの}の{上|うえ}に{置|お}いて、{待|ま}ち{針|ばり}で{留|と}めます。'),
  ch('q2', 'inference', 'Varför måste Aiko sy ena sidan en gång till?', ['Kjolen är för stor', 'Tråden tog slut', 'Tyget gick sönder', 'Mia tycker inte om färgen'],
     'Den är för stor.', 'スカートが{大|おお}きすぎたので、{縫|ぬ}い{直|なお}さなければなりません。'),
  ch('q3', 'usage', 'Vad betyder det att trä symaskinen?', ['Att dra tråden genom hålen och nålen', 'Att sätta i en ny nål', 'Att klippa av tråden', 'Att sy för hand'],
     'Tråden från trådrullen ska gå genom flera små hål och till sist genom nålen.', 'ミシンに{糸|いと}をかけて、{最後|さいご}に{針|はり}に{通|とお}すことです。'),
  tf('q4', 'detail', 'Aiko syr kanten längst ner på symaskinen.', False,
     'Till sist syr hon kanten längst ner för hand med små stygn.', 'すそは{手|て}で{細|こま}かく{縫|ぬ}いました。'),
  tf('q5', 'inference', 'Aiko tänker använda tyget som blev över.', True,
     'Av bitarna som blev över tänker Aiko sy ett litet lapptäcke.', '{残|のこ}った{布|ぬの}で{小|ちい}さなパッチワークキルトを{作|つく}るつもりです。')])
conv = ('Ni pratar om att sy och laga kläder själv.',
 ['Har du sytt något själv? Vad var det?', 'Lärde du dig sömnad i skolan?',
  'Lagar du dina kläder, eller köper du nya?', 'Vad skulle du vilja sy om du hade en symaskin?'])
v3(253, 'somnad', 'Sömnad', '{裁縫|さいほう}',
   'Lär dig berätta hur man syr ett plagg hemma, från tyg och mönster till färdigt plagg, och vad man gör när det inte passar.',
   '{家|いえ}で{服|ふく}を{縫|ぬ}う{流|なが}れを、{布|ぬの}と{型紙|かたがみ}から{仕上|しあ}がりまで{説明|せつめい}し、サイズが{合|あ}わないときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hobby', 'hantverk', 'textil'])
