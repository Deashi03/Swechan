import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Ett lån mellan vänner', [
 'Förrförra veckan lånade Jonas en cykel av sin vän Ida. Hans egen cykel var trasig, och han behövde komma till jobbet.',
 'Nu har han fått tillbaka sin egen cykel, och han vill lämna Idas. Han skickar ett sms: – Hej! Jag vill bara förvarna dig om att jag kommer med cykeln i övermorgon, på torsdag. Passar det?',
 'Ida svarar snabbt: – Det går bra. Men om du har tid, kan du också ta med de hundra kronor som du är skyldig mig? Det är inte brådskande, men jag behöver dem till helgen.',
 'På torsdagen kommer Jonas med cykeln. Den är i lika gott skick som när han fick den, och han har till och med pumpat däcken. Han ger henne pengarna också.',
 '– Tack för att du är så pålitlig, säger Ida. – Nej, det är jag som ska tacka för hjälpen, svarar Jonas. Nu är vi kvitt.',
 'Innan han går säger han: – Om du behöver hjälp med något, meddela mig bara.',
 ], [
  ch('q1', 'detail', 'När lånade Jonas cykeln?', ['Förrförra veckan', 'Förra veckan', 'I går', 'I övermorgon'],
     'Förrförra veckan lånade Jonas en cykel av sin vän Ida.', 'ヨナスは{先々週|せんせんしゅう}イーダから{自転車|じてんしゃ}を{借|か}りました。'),
  tf('q2', 'detail', 'Ida behöver pengarna i dag.', False,
     'Det är inte brådskande, men jag behöver dem till helgen.', '{急|いそ}ぎではなく、{週末|しゅうまつ}までに{必要|ひつよう}だと{言|い}っています。'),
  ch('q3', 'usage', 'Vad betyder det att cykeln är i gott skick?', ['Den ser bra ut och fungerar.', 'Den är trasig.', 'Den är mycket gammal.', 'Den är ny från affären.'],
     'Den är i lika gott skick som när han fick den, och han har till och med pumpat däcken.', '「gott skick」は、{見|み}た{目|め}もよく、ちゃんと{動|うご}くという{意味|いみ}です。'),
  ch('q4', 'inference', 'Varför säger Jonas att de är kvitt?', ['Han har gett tillbaka både cykeln och pengarna.', 'Ida är skyldig honom pengar.', 'Cykeln är trasig.', 'Han vill låna mer.'],
     'Han ger henne pengarna också.', '{自転車|じてんしゃ}もお{金|かね}も{返|かえ}したので、もう{貸|か}し{借|か}りがありません。'),
  tf('q5', 'inference', 'Jonas säger till Ida innan han kommer.', True,
     '– Hej! Jag vill bara förvarna dig om att jag kommer med cykeln i övermorgon, på torsdag.', 'ヨナスは{行|い}く{前|まえ}にショートメッセージで{前|まえ}もって{知|し}らせます。'),
 ])
conv = ('Ni pratar om att låna saker och pengar av vänner och grannar.',
 ['Brukar du låna saker av vänner eller grannar? Vad?', 'Tycker du att det är svårt att be någon betala tillbaka?', 'Vad gör en person pålitlig, tycker du?', 'Hur tackar man för hjälpen i Japan? Ger man något tillbaka?'])
v2(55, 'lana-och-betala-tillbaka', 'Låna och betala tillbaka', '{借|か}りて{返|かえ}す',
   'Lär dig prata om att låna och lämna tillbaka saker och pengar, säga till i förväg när du kommer och tacka den som har hjälpt dig.',
   '{物|もの}やお{金|かね}を{借|か}りて{返|かえ}すこと、いつ{行|い}くかを{前|まえ}もって{伝|つた}えること、{助|たす}けてくれた{人|ひと}にお{礼|れい}を{言|い}うことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'vänner', 'pengar'])
