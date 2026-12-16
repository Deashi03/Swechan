import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.vispa.1', frame={'subject': 'Hon', 'complement': 'äggen'})
fix('s.vispgrädde.1', defSv='En tjock sorts mjölk med mycket fett, som man kan vispa.')
fix('s.fluffig.1', examples=[{'sv': 'Vispgrädden blir fluffig när man vispar den.', 'ja': 'ホイップ{用|よう}クリームは{泡立|あわだ}てるとふわふわになります。'}],
    explanation={'sv': 'Fluffig vispgrädde är full av luft. Den är lätt och mjuk, nästan som ett moln.',
     'ja': '「fluffig」なホイップクリームは{空気|くうき}をたくさん{含|ふく}んでいます。{軽|かる}くてやわらかく、まるで{雲|くも}のようです。'})

reading = ('En tårta till Kenji', [
 'Kenji fyller trettio år på lördag, och Sara vill baka en tårta med jordgubbar. Hon vill också göra små kakor till kaffet.',
 'Först gör hon själva kakan. Hon vispar ägg och socker. Med en vanlig visp tar det lång tid, så hon tar fram elvispen. Efter några minuter är smeten ljus och fluffig.',
 'Sedan gör hon en kräm i en kastrull. Hon rör hela tiden med en slev, så att krämen inte bränns och blir jämn.',
 'När kakan har blivit kall vispar hon vispgrädde. Hon lägger krämen, vispgrädden och jordgubbarna på kakan.',
 'Sedan gör hon en deg till de små kakorna. Hon lägger den på bordet och kavlar ut den med kaveln, tills den är tunn. Det är svårare än hon trodde.',
 'När Kenji kommer hem på kvällen står tårtan på bordet. – Har du gjort den själv? frågar han. – Ja, svarar Sara. Men nästa år köper vi den nog.',
 ], [
  ch('q1', 'detail', 'Vad vill Sara göra till kaffet?', ['Små kakor', 'En tårta med choklad', 'Bröd', 'Ingenting'],
     'Hon vill också göra små kakor till kaffet.', 'サラはコーヒーに{合|あ}う{小|ちい}さなクッキーも{作|つく}りたいと{思|おも}っています。'),
  tf('q2', 'detail', 'Sara vispar ägg och socker med en vanlig visp hela tiden.', False,
     'Med en vanlig visp tar det lång tid, så hon tar fram elvispen.', 'ふつうの{泡立|あわだ}て{器|き}では{時間|じかん}がかかるので、ハンドミキサーを{使|つか}います。'),
  ch('q3', 'usage', 'Varför rör Sara hela tiden i krämen?', ['Så att den inte bränns och blir jämn', 'Så att den blir kall', 'Så att den blir fluffig', 'Så att den blir grön'],
     'Hon rör hela tiden med en slev, så att krämen inte bränns och blir jämn.', '{焦|こ}げないように、そしてなめらかになるように、ずっとかき{混|ま}ぜます。'),
  ch('q4', 'detail', 'Vad använder Sara för att göra degen tunn?', ['En kavel', 'En slev', 'En visp', 'En elvisp'],
     'Hon lägger den på bordet och kavlar ut den med kaveln, tills den är tunn.', 'サラはめん{棒|ぼう}で{生地|きじ}を{薄|うす}くのばします。'),
  tf('q5', 'inference', 'Det var mycket arbete att göra tårtan.', True,
     'Men nästa år köper vi den nog.', '{手間|てま}がかかったので、サラは「{来年|らいねん}はたぶん{買|か}おう」と{言|い}っています。'),
 ])
conv = ('Ni pratar om att baka och om tårtor till fest.',
 ['Vilken tårta tycker du bäst om?', 'Har du bakat en tårta själv? Hur gick det?', 'Vilka saker har du i köket för att baka?', 'Vad äter man på en födelsedag i Japan?'])
v2(77, 'vispa-och-rora', 'Vispa och röra', '{泡立|あわだ}てる・かき{混|ま}ぜる',
   'Lär dig förklara hur man gör när man bakar: vispa, röra och kavla, och vilka saker man använder i köket.',
   'お{菓子|かし}を{作|つく}るときに、{泡立|あわだ}てる、かき{混|ま}ぜる、めん{棒|ぼう}でのばすといった{作業|さぎょう}や、{台所|だいどころ}で{使|つか}う{道具|どうぐ}について{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'bakning', 'köket'])
