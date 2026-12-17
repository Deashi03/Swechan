import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.i-färskt-minne.1', usageNote={'sv': 'I färskt minne beskriver hur tydligt man minns något, ofta för att det hände för inte så länge sedan.', 'ja': '「i färskt minne」は、{何|なに}かをどれだけはっきり{覚|おぼ}えているかを{表|あらわ}します。たいていは、それがあまり{昔|むかし}のことではないからです。'}, synonyms=[{'senseId': 's.återuppleva.1', 'relation': 'near'}])
fix('s.stressymptom.1', explanation={'sv': 'Exempel på stressymtom är huvudvärk, ont i magen, att hjärtat slår fort och att man sover dåligt. Stressen kan också märkas i tankarna, till exempel att man glömmer saker. Om symtomen inte går över kan man kontakta vårdcentralen.', 'ja': 'ストレスの{症状|しょうじょう}には、{頭痛|ずつう}、{腹痛|ふくつう}、{心臓|しんぞう}がどきどきすること、よく{眠|ねむ}れないことなどがあります。{物忘|ものわす}れのように、{考|かんが}えに{出|で}ることもあります。{症状|しょうじょう}がなかなか{治|なお}らないときは、{地域|ちいき}の{診療所|しんりょうじょ}に{相談|そうだん}できます。'})
reading = ('Söndag hos mormor', [
 'Emil har mycket i huvudet den här hösten. Han har ett nytt jobb, och han sover dåligt. Han glömmer möten och tappar bort nycklar. – Det är vanliga stressymtom, säger hans läkare. Du behöver vila och göra något annat än att jobba.',
 'På söndagen hälsar Emil på sin mormor, som är över åttio år. Hon glömmer ibland vad hon åt till lunch, men gamla saker minns hon bra. Ibland måste hon erinra sig saker med hjälp av små lappar.',
 'De tittar i hennes gamla dagbok. Den kan väcka minnen. Mormor börjar tänka tillbaka på sin ungdom. Hon minns sin bröllopsdag som om den var i går. – Det var en oförglömlig dag, säger hon.',
 'Ett barndomsminne har hon bara en otydlig bild av: en sommar vid en sjö. Men midsommaren när hon var tjugo har hon i färskt minne. – Det var en minnesvärd fest, säger hon och skrattar.',
 'När de pratar känns det för mormor som om hon är ung igen. Och Emil märker att han inte tänker på jobbet en enda gång. När han åker hem tänker han bara på mormors berättelser.'],
 [ch('q1', 'detail', 'Vad säger läkaren om Emils problem?', ['Det är vanliga stressymtom', 'Han är allvarligt sjuk', 'Han behöver nya glasögon', 'Han äter för lite'],
     '– Det är vanliga stressymtom, säger hans läkare.', '{医者|いしゃ}は、よくあるストレスの{症状|しょうじょう}だと{言|い}います。'),
  tf('q2', 'detail', 'Mormor glömmer aldrig något.', False,
     'Hon glömmer ibland vad hon åt till lunch, men gamla saker minns hon bra.', 'おばあさんはときどき{昼|ひる}ごはんに{何|なに}を{食|た}べたかを{忘|わす}れます。'),
  ch('q3', 'usage', 'Vad gör dagboken med mormor?', ['Den får henne att minnas gamla saker', 'Den gör henne trött', 'Den gör henne arg', 'Den hjälper henne att sova'],
     'Den kan väcka minnen.', '「väcka minnen」は「{思|おも}い{出|で}を{呼|よ}び{起|お}こす」という{意味|いみ}です。{日記|にっき}を{読|よ}むと{昔|むかし}のことを{思|おも}い{出|だ}します。'),
  ch('q4', 'detail', 'Vad minns mormor som om det var i går?', ['Sin bröllopsdag', 'Sin första skoldag', 'En resa till Japan', 'Lunchen'],
     'Hon minns sin bröllopsdag som om den var i går.', 'おばあさんは{結婚式|けっこんしき}の{日|ひ}を、きのうのことのように{覚|おぼ}えています。'),
  tf('q5', 'inference', 'Besöket hos mormor hjälper Emil att slappna av.', True,
     'Och Emil märker att han inte tänker på jobbet en enda gång.', 'エミルは{一度|いちど}も{仕事|しごと}のことを{考|かんが}えなかったので、リラックスできました。')])
conv = ('Ni pratar om minnen och om stress.',
 ['Vilket är ditt första barndomsminne?', 'Skriver du dagbok, eller har du gjort det?', 'Vilken dag i ditt liv är oförglömlig?',
  'Vad gör du när du har mycket i huvudet?'])
v3(88, 'minnen-och-erinran', 'Minnen och mycket i huvudet', '{思|おも}い{出|で}と{頭|あたま}がいっぱいのとき',
   'Lär dig prata om tydliga och otydliga minnen, om vad som får dig att minnas, och om hur stress kan göra att man glömmer.',
   'はっきりした{思|おも}い{出|で}やぼんやりした{思|おも}い{出|で}、{思|おも}い{出|だ}すきっかけ、そしてストレスで{物忘|ものわす}れすることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['minne', 'stress'])
