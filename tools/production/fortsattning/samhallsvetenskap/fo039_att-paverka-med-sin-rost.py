import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Mer än att välja parti', [
 'I riksdagsvalet gäller fyraprocentsspärren. Ett parti som får mindre än fyra procent av rösterna i hela landet får inga mandat. Det gör det svårt för ett småparti, alltså ett litet parti med få väljare, att komma in i riksdagen. Spärren gynnar därför de större partierna. Bland de partier som kommer in ska utjämningsmandaten sedan utjämna skillnaderna mellan röster och mandat.',
 'Därför tänker många väljare på mer än vilket parti de tycker bäst om. De funderar också på vad deras röst gör för resultatet. Det kallas att taktikrösta. Om ett litet parti ligger strax under spärren kan väljare från ett större parti ge det en stödröst. Om partiet klarar spärren kan det arbeta tillsammans med deras eget parti efter valet.',
 'Svenska väljare kan också påverka vilka personer som får platserna. Det kallas personval. Man ger en personröst genom att kryssa en kandidat på valsedeln. Rösten räknas först som en röst på partiet. Men en kandidat som får minst fem procent av partiets röster i valkretsen kan gå före andra på listan.',
 'Ibland röstar man inte på partier eller personer alls, utan om en viss fråga. Det kallas folkomröstning. Sverige har haft sex folkomröstningar i hela landet, till exempel om kärnkraft år 1980 och om EU år 1994. Alla har bara varit ett råd till politikerna. Resultatet måste alltså inte följas, men politikerna brukar ändå lyssna på det.'],
 [ch('q1', 'detail', 'Hur stor del av rösterna i hela landet måste ett parti få för att få mandat i riksdagen?', ['Minst fyra procent', 'Minst fem procent', 'Minst tolv procent', 'Minst tjugo procent'],
     'Ett parti som får mindre än fyra procent av rösterna i hela landet får inga mandat.', '{全国|ぜんこく}で4パーセント{未満|みまん}の{党|とう}は{議席|ぎせき}を{得|え}られません。'),
  tf('q2', 'detail', 'En personröst räknas först som en röst på partiet.', True,
     'Rösten räknas först som en röst på partiet.', '{個人票|こじんひょう}は、まず{党|とう}への{一票|いっぴょう}として{数|かぞ}えられます。'),
  ch('q3', 'usage', 'Vilket ord passar? Han tycker mest om ett stort parti, men han gav ett litet parti en … för att hjälpa det över spärren.', ['stödröst', 'personröst', 'folkomröstning', 'fyraprocentsspärr'],
     'Om ett litet parti ligger strax under spärren kan väljare från ett större parti ge det en stödröst.', '{小|ちい}さな{党|とう}を{阻止条項|そしじょうこう}の{上|うえ}に{押|お}し{上|あ}げるための{票|ひょう}は「stödröst（{支援票|しえんひょう}）」です。'),
  tf('q4', 'inference', 'Politikerna i Sverige måste alltid göra som folket röstade i en folkomröstning.', False,
     'Resultatet måste alltså inte följas, men politikerna brukar ändå lyssna på det.', 'スウェーデンの{国民投票|こくみんとうひょう}は{助言|じょげん}にすぎず、{結果|けっか}に{従|したが}う{義務|ぎむ}はありません。'),
  ch('q5', 'inference', 'Varför ger en väljare en stödröst till ett litet parti?', ['För att partiet kan arbeta med väljarens eget parti efter valet', 'För att väljaren tycker bäst om det lilla partiet', 'För att få gå före andra på listan', 'För att det ska bli en folkomröstning'],
     'Om partiet klarar spärren kan det arbeta tillsammans med deras eget parti efter valet.', 'その{党|とう}が{基準|きじゅん}を{超|こ}えれば、{選挙後|せんきょご}に{自分|じぶん}の{支持|しじ}する{党|とう}と{協力|きょうりょく}できるからです。')])
conv = ('Ni pratar om hur man kan använda sin röst på olika sätt.',
 ['Skulle du kunna tänka dig att taktikrösta? Varför eller varför inte?', 'Är det bra att väljarna kan ge personröster? Varför?',
  'Har Japan haft någon folkomröstning? Vilka frågor skulle passa för en folkomröstning?', 'Är det rättvist att en spärr gynnar stora partier?'])
fo(39, 'att-paverka-med-sin-rost', 'Att påverka med sin röst', '{票|ひょう}で{影響|えいきょう}を{与|あた}える',
   'Lär dig förklara hur väljare kan använda sin röst på olika sätt, från att hjälpa ett litet parti till att rösta om en enda fråga.',
   '{小|ちい}さな{党|とう}を{助|たす}けることから、{一|ひと}つの{問題|もんだい}について{投票|とうひょう}することまで、{有権者|ゆうけんしゃ}が{票|ひょう}をさまざまに{使|つか}う{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'val'])
