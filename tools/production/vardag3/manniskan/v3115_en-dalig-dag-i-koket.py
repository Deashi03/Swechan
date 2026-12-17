import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.fingertoppskänsla.1', explanation={'sv': 'Fingertoppskänsla är känseln i fingertopparna. Den är mycket fin, och den behövs till exempel när man känner på små saker. Oftast används ordet ändå bildligt, om att förstå hur andra människor känner sig.', 'ja': '「fingertoppskänsla」は{指先|ゆびさき}の{感覚|かんかく}のことです。とても{敏感|びんかん}で、たとえば{小|ちい}さなものに{触|さわ}るときに{必要|ひつよう}です。それでも、たいていは{比喩的|ひゆてき}に、ほかの{人|ひと}の{気持|きも}ちがわかるという{意味|いみ}で{使|つか}います。'})
reading = ('En dålig dag i köket', [
 'Kenji arbetar som kock på en restaurang i Göteborg. I dag är ingen bra dag. Han har varit förkyld i flera dagar, och näsan är täppt. Då är det svårt att känna smaken på maten.',
 'På morgonen råkar han sticka sig på ett vasst ben i en fisk. Lite senare tar han i en brännhet stekpanna utan handske och bränner sig på handen. – Aj! skriker han.',
 'Hans kollega Per kommer in med tunga säckar med potatis. Per är en kraftig man med muskulösa armar, och han bär två säckar i taget.',
 'I går var Kenji på en konsert, och musiken var mycket hög. Nu piper det i öronen. – Det kan vara tinnitus, säger Per. Om det inte går över ska du gå till en läkare. Kenjis ögon är också torra och röda, så han tar ögondroppar i pausen.',
 'Sedan lagar chefen Anna sin fisksoppa. – Det vattnas i munnen på mig, säger Kenji. Anna ser att han inte mår bra. Hon har fingertoppskänsla och säger: – Ta lite soppa och gå hem och vila, Kenji. Vi klarar oss i kväll.'],
 [ch('q1', 'detail', 'Varför är det svårt för Kenji att känna smaken på maten?', ['Han har täppt näsa', 'Maten är för varm', 'Han har bränt sig', 'Han är trött'],
     'Han har varit förkyld i flera dagar, och näsan är täppt.', 'ケンジは{何日|なんにち}も{風邪|かぜ}をひいていて、{鼻|はな}が{詰|つ}まっています。'),
  tf('q2', 'detail', 'Kenji bränner sig på en stekpanna.', True,
     'Lite senare tar han i en brännhet stekpanna utan handske och bränner sig på handen.', '{手袋|てぶくろ}をせずにやけどするほど{熱|あつ}いフライパンを{持|も}って、{手|て}をやけどしました。'),
  ch('q3', 'usage', 'Vad betyder det att Per är kraftig?', ['Han är stor och bred med en stark kropp', 'Han är mycket snabb', 'Han är lång och mager', 'Han är sjuk och svag'],
     'Per är en kraftig man med muskulösa armar, och han bär två säckar i taget.', 'ここでの「kraftig」は、{体|からだ}が{大|おお}きくてがっしりしているという{意味|いみ}です。'),
  ch('q4', 'inference', 'Varför piper det i Kenjis öron?', ['Musiken på konserten var mycket hög', 'Han är förkyld', 'Han har bränt sig', 'Han har tagit ögondroppar'],
     'I går var Kenji på en konsert, och musiken var mycket hög.', 'きのうのコンサートの{音楽|おんがく}がとても{大|おお}きかったので、{耳鳴|みみな}りがしています。'),
  tf('q5', 'inference', 'Anna förstår hur Kenji mår.', True,
     'Anna ser att han inte mår bra.', 'アンナはケンジの{具合|ぐあい}が{悪|わる}いことに{気|き}づき、{思|おも}いやりをもって{家|いえ}に{帰|かえ}らせます。')])
conv = ('Ni pratar om kroppens sinnen och om små olyckor.',
 ['Har du bränt dig eller stuckit dig någon gång? Vad hände?', 'När vattnas det i munnen på dig?', 'Vad gör du när näsan är täppt?',
  'Känner du någon som har fingertoppskänsla med andra människor?'])
v3(115, 'en-dalig-dag-i-koket', 'En dålig dag i köket', '{厨房|ちゅうぼう}でのついていない{一日|いちにち}',
   'Lär dig berätta om små skador och besvär i kroppen, om hur du känner smak, ljud och värme, och beskriva hur någon är byggd.',
   '{体|からだ}の{小|ちい}さなけがや{不調|ふちょう}、{味|あじ}や{音|おと}や{熱|あつ}さの{感|かん}じ{方|かた}について{話|はな}し、{人|ひと}の{体格|たいかく}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kroppen', 'sinnen', 'arbete'])
