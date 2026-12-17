import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Budgivningen', [
 'Elsa och Simon vill köpa sin första bostadsrätt. En kall söndag i november går de på visning av en trea i en förort till Stockholm. I annonsen står det att utgångspriset är ganska lågt för området.',
 'Mäklaren står i hallen och hälsar på alla. Det är fullt av människor i lägenheten. – Det här är ett populärt objekt, säger hon. Det är redan tjugo spekulanter som har frågat om det. Elsa fryser om händerna, så hon har pulsvärmare under jackan.',
 'Dagen efter börjar budgivningen. Mäklaren skickar ett sms varje gång någon lägger ett nytt bud. Elsa och Simon har bestämt hur mycket de kan betala. De budar två gånger på kvällen.',
 'Sedan går det fort. Ett annat par lägger bud efter bud, och priset går upp och upp. Till sist slutar Elsa och Simon att buda. Lägenheten blir för dyr för dem.',
 'På onsdagen ser de slutpriset på nätet. Det är mycket högre än utgångspriset. – Det är ofta så i Stockholm, säger Simon. Nästa söndag går vi på en ny visning.'],
 [ch('q1', 'detail', 'Vad står i annonsen?', ['Att utgångspriset är ganska lågt för området', 'Att lägenheten är mycket dyr', 'Att det inte blir någon visning', 'Att slutpriset är högt'],
     'I annonsen står det att utgångspriset är ganska lågt för området.', '{広告|こうこく}には、その{地域|ちいき}にしては{売|う}り{出|だ}し{価格|かかく}がかなり{安|やす}いと{書|か}いてあります。'),
  ch('q2', 'usage', 'Vad menar mäklaren med ”spekulanter”?', ['Personer som vill köpa bostaden', 'Personer som säljer bostaden', 'Personer som bor i huset', 'Personer som arbetar med mäklaren'],
     'Det är redan tjugo spekulanter som har frågat om det.', '「spekulant」はその{物件|ぶっけん}を{買|か}いたいと{思|おも}っている{人|ひと}です。'),
  tf('q3', 'detail', 'Mäklaren berättar om nya bud med sms.', True,
     'Mäklaren skickar ett sms varje gång någon lägger ett nytt bud.', '{誰|だれ}かが{新|あたら}しい{額|がく}を{出|だ}すたびに、{不動産業者|ふどうさんぎょうしゃ}がSMSを{送|おく}ります。'),
  tf('q4', 'detail', 'Elsa och Simon köper lägenheten.', False,
     'Till sist slutar Elsa och Simon att buda.', '{値段|ねだん}が{高|たか}くなりすぎたので、{入札|にゅうさつ}をやめました。'),
  ch('q5', 'inference', 'Vad tror Simon om priser på bostäder i Stockholm?', ['De går ofta upp mycket under budgivningen.', 'De är alltid låga.', 'De står fast i annonsen.', 'De går ofta ner.'],
     '– Det är ofta så i Stockholm, säger Simon.', 'ストックホルムでは{最終価格|さいしゅうかかく}が{売|う}り{出|だ}し{価格|かかく}よりずっと{高|たか}くなることがよくあると{思|おも}っています。')])
conv = ('Ni pratar om att köpa eller hyra en bostad.',
 ['Har du varit på en visning någon gång? Hur var det?', 'Vad tittar du på först i en bostadsannons?',
  'Vad tycker du om att flera personer budar på samma bostad?', 'Hur köper man en bostad i Japan?'])
v4(38, 'visning-och-budgivning', 'Visning och budgivning', '{内覧会|ないらんかい}と{入札|にゅうさつ}',
   'Lär dig förstå hur det går till att köpa en bostad i Sverige, från annonsen och visningen till budgivningen.',
   'スウェーデンで{住宅|じゅうたく}を{買|か}う{流|なが}れを、{広告|こうこく}や{内覧|ないらん}から{入札|にゅうさつ}まで{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'boende', 'bostadsköp'])
