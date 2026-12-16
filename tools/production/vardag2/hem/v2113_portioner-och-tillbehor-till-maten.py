import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.pommes-frites.1', defSv='Långa smala bitar av potatis som man har lagat i mycket het olja.')

reading = ('Lunch på Kvarnen', [
 'På lördag går Aiko, Erik, Mia och Leo på lunch på restaurangen Kvarnen. Den är känd för sina generösa portioner.',
 'Erik väljer kyckling. – Vilket tillbehör vill du ha? frågar en kvinna som jobbar där. – Pommes frites, ris eller klyftpotatis. – Klyftpotatis, tack, säger Erik. Här gräddar de den i ugnen, så den är inte så fet.',
 'Leo är bara sju år, så han får en barnportion. Mia är tolv och vill ha en vanlig portion. – Tror du att en barnportion räcker till? frågar Aiko. – Nej, jag är jättehungrig, säger Mia.',
 'Maten kommer, och tallrikarna är fulla. Leo äter upp allt och frågar om han får ta om. – Här får man ta om sallad och bröd så mycket man vill, säger Erik.',
 'Läsken har gratis påfyllning, så Mia går och fyller på sitt glas två gånger.',
 'Efteråt orkar ingen äta mer. – Jag orkar inte gå hem, säger Erik och skrattar. Nästa gång tar jag också en barnportion.',
 ], [
  ch('q1', 'detail', 'Vad är restaurangen känd för?', ['Sina generösa portioner', 'Sin billiga läsk', 'Sina kakor', 'Sitt goda kaffe'],
     'Den är känd för sina generösa portioner.', 'そのレストランは{量|りょう}がたっぷりなことで{有名|ゆうめい}です。'),
  ch('q2', 'detail', 'Vilket tillbehör väljer Erik?', ['Klyftpotatis', 'Pommes frites', 'Ris', 'Sallad'],
     '– Klyftpotatis, tack, säger Erik.', 'エリックはくし{形|がた}のポテトを{選|えら}びます。'),
  tf('q3', 'detail', 'Mia får en barnportion.', False,
     'Mia är tolv och vill ha en vanlig portion.', 'ミアはふつうの{量|りょう}を{頼|たの}みます。お{子様|こさま}{用|よう}はレオです。'),
  ch('q4', 'usage', 'Vad betyder det att Leo vill ta om?', ['Han vill ha mer mat en gång till.', 'Han vill gå hem.', 'Han vill ha en ny tallrik.', 'Han vill betala.'],
     'Leo äter upp allt och frågar om han får ta om.', '「ta om」は、{食|た}べ{終|お}えたあとにもう{一度|いちど}{料理|りょうり}を{取|と}る、つまりおかわりすることです。'),
  tf('q5', 'inference', 'Erik har ätit för mycket.', True,
     '– Jag orkar inte gå hem, säger Erik och skrattar.', 'エリックは{食|た}べすぎて、{家|いえ}まで{歩|ある}けないと{冗談|じょうだん}を{言|い}っています。'),
 ])
conv = ('Ni pratar om att äta på restaurang och om hur stora portionerna är.',
 ['Brukar du ta om när du äter hos någon?', 'Vilket tillbehör tycker du bäst om?', 'Är portionerna större i Sverige eller i Japan, tycker du?', 'Vad tycker du om gratis påfyllning?'])
v2(113, 'portioner-och-tillbehor-till-maten', 'Portioner och tillbehör', '{料理|りょうり}の{量|りょう}とつけ{合|あ}わせ',
   'Lär dig beställa mat med rätt tillbehör, säga hur mycket du vill ha och fråga om du får ta mer.',
   'つけ{合|あ}わせを{選|えら}んで{料理|りょうり}を{注文|ちゅうもん}し、どれくらいの{量|りょう}がほしいかを{言|い}って、おかわりしてもいいか{聞|き}けるようになります。',
   'B1', reading, conv, tags=['mat', 'restaurang'])
