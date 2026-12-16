import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.lågt-blodsocker.1', examples=[{'sv': 'Vid lågt blodsocker kan man bli darrig och hungrig.', 'ja': '{低血糖|ていけっとう}になると、{震|ふる}えたりお{腹|なか}がすいたりします。'}])
fix('s.känning.1', explanation={'sv': 'I Sverige säger personer med diabetes att de får en känning när blodsockret blir för lågt, till exempel efter träning eller för mycket insulin. Man blir darrig, hungrig, blek och kanske förvirrad. Då ska man snabbt äta eller dricka något sött, som druvsocker eller juice. Det är bra att veta om någon i klassen har diabetes.',
 'ja': 'スウェーデンでは、{糖尿病|とうにょうびょう}の{人|ひと}が、{運動|うんどう}のあとやインスリンの{打|う}ちすぎで{血糖値|けっとうち}が{下|さ}がりすぎることを「känning」と{言|い}います。{震|ふる}え・{空腹感|くうふくかん}・{顔色|かおいろ}の{悪|わる}さ、{混乱|こんらん}などが{出|で}ます。そのときは、ブドウ{糖|とう}やジュースなど{甘|あま}いものをすぐに{食|た}べたり{飲|の}んだりします。クラスに{糖尿病|とうにょうびょう}の{人|ひと}がいるか{知|し}っておくとよいでしょう。'})

reading = ('Emma har diabetes', [
 'Emma i Elsas klass har diabetes. Hon fick den när hon var åtta år. Hennes farfar har också diabetes, men han säger att han har sockersjuka. Han har vuxendiabetes och behöver inget insulin.',
 'Emma måste mäta blodsockret flera gånger om dagen. Förr använde hon en blodsockermätare och stack sig i fingret. Nu har hon en liten mätare på armen som skickar värdet till mobilen.',
 'Före lunch tar hon insulin med en insulinpenna. Som diabetiker måste hon räkna hur mycket hon äter.',
 'Högt blodsocker gör henne törstig och trött. Men lågt blodsocker blir farligt snabbare. En gång fick hon en känning på idrotten. Hon blev darrig och blek och åt snabbt druvsocker.',
 'Läraren förklarar för klassen att kroppen gör om maten till socker i blodet, och att insulinet behövs för att sockret ska komma in i kroppens celler. – Om Emma blir blek och darrig ska ni säga till mig direkt, säger hon.'],
 [ch('q1', 'usage', 'Vad kallar farfar sin diabetes?', ['Sockersjuka', 'Känning', 'Insulin', 'Blodsocker'],
     'Hennes farfar har också diabetes, men han säger att han har sockersjuka.', 'おじいさんは、{糖尿病|とうにょうびょう}を{古|ふる}い{言|い}い{方|かた}で「sockersjuka」と{呼|よ}んでいます。'),
  ch('q2', 'detail', 'Hur mäter Emma blodsockret nu?', ['Med en liten mätare på armen', 'Med en termometer', 'Hos läkaren', 'Med ett blodprov på sjukhuset'],
     'Nu har hon en liten mätare på armen som skickar värdet till mobilen.', '{今|いま}は{腕|うで}に{小|ちい}さな{測定器|そくていき}をつけていて、{値|あたい}がスマホに{送|おく}られます。'),
  tf('q3', 'detail', 'Högt blodsocker blir farligt snabbare än lågt blodsocker.', False,
     'Men lågt blodsocker blir farligt snabbare.', '{低血糖|ていけっとう}のほうが、{早|はや}く{危険|きけん}になります。'),
  ch('q4', 'detail', 'Vad gör Emma när hon får en känning?', ['Hon äter druvsocker', 'Hon tar insulin', 'Hon springer', 'Hon sover'],
     'Hon blev darrig och blek och åt snabbt druvsocker.', '{震|ふる}えて{顔色|かおいろ}が{悪|わる}くなり、すぐにブドウ{糖|とう}を{食|た}べました。'),
  tf('q5', 'inference', 'Emmas farfar har en annan sorts diabetes än Emma.', True,
     'Han har vuxendiabetes och behöver inget insulin.', 'おじいさんは2{型|がた}{糖尿病|とうにょうびょう}で、インスリンを{使|つか}っていません。エマはインスリンが{必要|ひつよう}です。'),
 ])
conv = ('Ni pratar om diabetes och om hur man kan hjälpa någon som har det.',
 ['Känner du någon som har diabetes?', 'Vad ska man göra om någon får en känning?',
  'Varför tror du att typ 2-diabetes blir vanligare?', 'Vad äter man för att hålla blodsockret jämnt?'])
v2(231, 'diabetes-och-blodsocker', 'Diabetes och blodsocker', '{糖尿病|とうにょうびょう}と{血糖|けっとう}',
   'Lär dig prata om diabetes: hur man mäter blodsockret, tar insulin och vad man gör när blodsockret blir för lågt.',
   '{血糖値|けっとうち}の{測|はか}り{方|かた}、インスリンの{打|う}ち{方|かた}、{血糖値|けっとうち}が{下|さ}がりすぎたときにどうするかなど、{糖尿病|とうにょうびょう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'sjukdom', 'kroppen'])
