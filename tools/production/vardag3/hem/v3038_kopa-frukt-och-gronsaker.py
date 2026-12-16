import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Frukt och grönt', [
 'Aiko handlar frukt och grönsaker. Potatis och lök säljs i lösvikt. Hon lägger potatisen i en fruktpåse.',
 'I den här butiken väger man själv. Aiko lägger påsen på vågen och trycker på bilden av en potatis. Sedan sätter hon etiketten på påsen.',
 'Bananerna köper hon i en klase. Hon tar också ett knippe dill och en ask jordgubbar. Jordgubbarna är billiga nu när de är i säsong.',
 'Mango säljs styckvis. Aiko känner på dem för att se om de är mogna. Ett äpple är stött, och några bananer är bruna och mosiga. Dem tar hon inte.',
 'Hon väljer gärna närodlade grönsaker, men gurkan kommer från Spanien. Potatisen kommer däremot från en gård bara några mil bort.',
 'I kassan betalar Aiko med kort. Hon och grannen Karin ska laga mat ihop i helgen och dela på kostnaden, så Aiko sparar en kopia av kvittot i mobilen.'],
 [ch('q1', 'detail', 'Hur säljs potatisen?', ['I lösvikt', 'Styckvis', 'I en ask', 'I ett knippe'],
     'Potatis och lök säljs i lösvikt.', 'じゃがいもと{玉|たま}ねぎは{量|はか}り{売|う}りです。'),
  ch('q2', 'usage', 'Vad betyder det att mango säljs styckvis?', ['Man betalar för varje frukt.', 'Man betalar efter vikt.', 'Man måste köpa en hel ask.', 'Mangon är gratis.'],
     'Mango säljs styckvis.', '「styckvis」は、{重|おも}さではなく{一個|いっこ}ごとに{払|はら}うという{意味|いみ}です。'),
  tf('q3', 'inference', 'Jordgubbarna är billiga för att det är rätt tid på året för dem.', True,
     'Jordgubbarna är billiga nu när de är i säsong.', 'いちごは{今|いま}が{旬|しゅん}なので{安|やす}いです。'),
  tf('q4', 'detail', 'Aiko köper de mosiga bananerna.', False,
     'Dem tar hon inte.', 'アイコは{茶色|ちゃいろ}くてぐにゃぐにゃのバナナを{買|か}いません。'),
  ch('q5', 'detail', 'Varför sparar Aiko en kopia av kvittot?', ['Hon och Karin ska dela på kostnaden.', 'Hon vill lämna tillbaka gurkan.', 'Butiken kräver det.', 'Hon har betalat för mycket.'],
     'Hon och grannen Karin ska laga mat ihop i helgen och dela på kostnaden, så Aiko sparar en kopia av kvittot i mobilen.', 'アイコは{週末|しゅうまつ}に{近所|きんじょ}のカリンと{料理|りょうり}をして{費用|ひよう}を{分|わ}けるので、レシートの{控|ひか}えを{携帯|けいたい}に{保存|ほぞん}します。')])
conv = ('Ni pratar om att köpa frukt och grönsaker: lösvikt eller styckvis, hur man väljer mogen frukt och om ni köper närodlat.',
 ['Hur ser du om en avokado är mogen?', 'Köper du frukt i lösvikt eller i förpackning?', 'Vilka frukter är i säsong just nu?', 'Köper du gärna närodlade grönsaker?'])
v3(38, 'kopa-frukt-och-gronsaker', 'Köpa frukt och grönsaker', '{果物|くだもの}と{野菜|やさい}を{買|か}う',
   'Lär dig handla frukt och grönsaker: väga själv, välja mogna och fina varor, säga hur mycket du vill ha och prata om varifrån maten kommer.',
   '{果物|くだもの}や{野菜|やさい}の{買|か}い{方|かた}を{学|まな}びます。{自分|じぶん}で{重|おも}さを{量|はか}り、{熟|じゅく}したいい{物|もの}を{選|えら}び、どのくらい{欲|ほ}しいかを{言|い}い、{食|た}べ{物|もの}の{産地|さんち}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['handel', 'butik', 'mat'])
