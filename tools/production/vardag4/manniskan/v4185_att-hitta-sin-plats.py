import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Naoko skriver till en vän', [
 '”Hej Saki! Nu har jag arbetat som sjuksköterska på vårdcentralen i ett halvår. I början var allt svårt: språket, datorn och alla regler. Men nu har jag blivit varm i kläderna. Övning ger färdighet, som svenskarna säger.”',
 '”I min yrkesroll är jag lugn och säker. Jag ger ögondroppar till barn med röda ögon och örondroppar till dem som har ont i örat. I går förklarade jag för en orolig pappa varför vaccin är viktigt. Om många är vaccinerade får vi flockimmunitet, och då skyddas också de minsta bebisarna.”',
 '”Men på kvällarna känner jag mig ibland rotlös. Jag har bott i tre länder på tio år. Jag är inte riktigt japansk längre, men inte heller svensk.”',
 '”I höstas hade jag nästan en identitetskris. Då träffade jag några landsmän på en japansk förening i stan. Det var så skönt att prata japanska och äta onigiri tillsammans.”',
 '”En av dem, Hiroshi, är mycket öppenhjärtig. Han berättade att han också kände sig ensam de första åren. Nu säger han att han har två hem. Kanske blir det så för mig också. Kram, Naoko”'],
 [ch('q1', 'detail', 'Hur länge har Naoko arbetat på vårdcentralen?', ['I ett halvår', 'I tio år', 'I tre år', 'I en vecka'],
     '”Hej Saki! Nu har jag arbetat som sjuksköterska på vårdcentralen i ett halvår.', 'ナオコは{保健|ほけん}センターで{半年|はんとし}{看護師|かんごし}として{働|はたら}いています。'),
  ch('q2', 'usage', 'Vad betyder det att Naoko har ”blivit varm i kläderna”?', ['Hon känner sig säker på jobbet nu.', 'Hon har köpt nya kläder.', 'Hon fryser inte längre.', 'Hon har slutat på jobbet.'],
     'Men nu har jag blivit varm i kläderna.', '「bli varm i kläderna」は、しばらくして{新|あたら}しいことに{慣|な}れ、{自信|じしん}が{持|も}てるようになることです。'),
  tf('q3', 'detail', 'Flockimmunitet kan skydda små bebisar.', True,
     'Om många är vaccinerade får vi flockimmunitet, och då skyddas också de minsta bebisarna.', '{多|おお}くの{人|ひと}が{接種|せっしゅ}していれば{集団免疫|しゅうだんめんえき}ができ、{赤|あか}ちゃんも{守|まも}られます。'),
  ch('q4', 'inference', 'Varför känner sig Naoko ibland rotlös?', ['Hon har bott i många länder.', 'Hon har inget jobb.', 'Hon har inga vänner i Japan.', 'Hon vill flytta hem.'],
     'Jag har bott i tre länder på tio år.', '10{年|ねん}で3つの{国|くに}に{住|す}んだので、どこにも{自分|じぶん}の{場所|ばしょ}がないように{感|かん}じます。'),
  tf('q5', 'detail', 'Hiroshi har alltid känt sig hemma i Sverige.', False,
     'Han berättade att han också kände sig ensam de första åren.', 'ヒロシも、{最初|さいしょ}の{数年|すうねん}は{寂|さび}しかったと{話|はな}しました。')])
conv = ('Ni pratar om att bo i ett nytt land och om vem man är.',
 ['Hur lång tid tog det för dig att bli varm i kläderna på ett nytt jobb eller i en ny skola?', 'Brukar du träffa landsmän när du är utomlands?',
  'Har du någon gång känt dig rotlös? När?', 'Är du olika i din yrkesroll och hemma?'])
v4(185, 'att-hitta-sin-plats', 'Att hitta sin plats', '{自分|じぶん}の{居場所|いばしょ}を{見|み}つける',
   'Lär dig prata om att vänja sig vid ett nytt jobb och ett nytt land och om känslan av att höra hemma.',
   '{新|あたら}しい{仕事|しごと}や{国|くに}に{慣|な}れること、そして{居場所|いばしょ}があるという{気持|きも}ちについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'identitet', 'arbete'])
