import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

reading = ('En kväll om att samtala', [
 'Varje höst ordnar biblioteket i en mellanstor svensk stad en kväll om en viktig samhällsfråga. I år handlar den om samtalsklimatet: Varför är det så svårt att diskutera i dag?',
 'Kvällen börjar med ett panelsamtal. På scenen sitter en journalist, en politiker och Maja, 17 år. Journalisten säger att samhällsdebatten har blivit hårdare. Många vågar inte längre uttala sig i offentligheten, eftersom de är rädda för elaka ord. – Yttrandefrihetsgrundlagen skyddar det som sägs i radio och tv, men ingen lag kan göra människor modiga, säger hon.',
 'Maja håller inte med om allt. – Unga vill ta plats, men vi får sällan komma till tals, säger hon. Förra året startade hon en namninsamling för fler bussar, och nu har hon börjat engagera sig i en förening för unga.',
 'Politikern berättar att kommunen har börjat med medborgardialog. Alla som bor i kommunen kan delta och få inflytande över hur pengarna används. – Vi behöver mer dialog och lite mindre debatt, säger hon. Om man först lyssnar på varandra är det ofta lättare att mötas på mitten.',
 'Till sist säger journalisten att ett land behöver åsiktsmångfald, och att man inte måste vara opinionsbildare för att säga vad man tycker. – Bibliotek och folkbildning är viktiga, säger hon. Här kan alla träffas och lära sig att diskutera.',
 ], [
  ch('q1', 'detail', 'Vad handlar kvällen om i år?', ['Samtalsklimatet', 'Nya böcker', 'Bussar i staden', 'Klimatet och vädret'],
     'I år handlar den om samtalsklimatet: Varför är det så svårt att diskutera i dag?', '{議論|ぎろん}の{雰囲気|ふんいき}についてです。'),
  ch('q2', 'inference', 'Varför vågar många inte uttala sig i offentligheten, enligt journalisten?', ['De är rädda för elaka ord', 'De har inga åsikter', 'De har inte tid', 'De får inte för sin chef'],
     'Många vågar inte längre uttala sig i offentligheten, eftersom de är rädda för elaka ord.', '{意地悪|いじわる}な{言葉|ことば}を{恐|おそ}れているからです。'),
  ch('q3', 'detail', 'Vad startade Maja förra året?', ['En namninsamling för fler bussar', 'Ett bibliotek', 'Ett parti', 'En tidning'],
     'Förra året startade hon en namninsamling för fler bussar, och nu har hon börjat engagera sig i en förening för unga.', 'バスを{増|ふ}やすための{署名|しょめい}{活動|かつどう}です。'),
  tf('q4', 'usage', 'Medborgardialog betyder att de som bor i kommunen kan vara med och påverka.', True,
     'Alla som bor i kommunen kan delta och få inflytande över hur pengarna används.', '{市民|しみん}との{対話|たいわ}では、{住民|じゅうみん}{誰|だれ}もが{参加|さんか}して、お{金|かね}の{使|つか}い{方|かた}に{影響|えいきょう}を{与|あた}えることができます。'),
  tf('q5', 'inference', 'Journalisten tycker att bara opinionsbildare ska säga vad de tycker.', False,
     'Till sist säger journalisten att ett land behöver åsiktsmångfald, och att man inte måste vara opinionsbildare för att säga vad man tycker.', '{誰|だれ}でも{意見|いけん}を{言|い}ってよいと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om hur man deltar i den offentliga diskussionen.',
 ['Hur säger du vad du tycker i frågor som är viktiga för dig?', 'Hur är samtalsklimatet där du arbetar eller studerar?', 'Har du deltagit i ett panelsamtal, ett möte eller en medborgardialog?', 'Vilka samhällsfrågor diskuterar man mest i ditt land just nu?'])
fd(46, 'offentlig-diskussion', 'Offentlig diskussion', '{公共|こうきょう}の{議論|ぎろん}',
   'Lär dig tala om hur ett samhälle diskuterar viktiga frågor och hur vanliga människor kan komma till tals.',
   '{社会|しゃかい}が{大切|たいせつ}な{問題|もんだい}をどのように{話|はな}し{合|あ}うのか、そして{普通|ふつう}の{人々|ひとびと}がどうすれば{発言|はつげん}できるのかについて{話|はな}せるようになります。',
   'C1', reading, conv, tags=['debatt', 'samhälle', 'demokrati'])
