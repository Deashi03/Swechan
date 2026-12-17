import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.plasmid.1', explanation={
 'sv': 'En plasmid är en liten ring av arvsmassa som ligger fritt i bakteriecellen, vid sidan av bakteriens stora ring av arvsmassa. Plasmider innehåller bara några få gener. Bakterier kan ge plasmider till varandra, och på så sätt kan till exempel förmågan att tåla läkemedel spridas mellan bakterier.',
 'ja': 'プラスミドは、{細菌|さいきん}の{大|おお}きな{輪|わ}の{形|かたち}の{遺伝情報|いでんじょうほう}とは{別|べつ}に、{細胞|さいぼう}の{中|なか}に{浮|う}かんでいる{小|ちい}さな{輪|わ}の{遺伝情報|いでんじょうほう}です。{遺伝子|いでんし}は{少|すこ}ししか{入|はい}っていません。{細菌|さいきん}はプラスミドを{互|たが}いに{渡|わた}すことができるので、たとえば{薬|くすり}に{強|つよ}い{性質|せいしつ}が{細菌|さいきん}から{細菌|さいきん}へ{広|ひろ}がることがあります。'})
fix('s.spiralformig.1', examples=[
 {'sv': 'Vissa bakterier är spiralformiga och rör sig som en skruv.', 'ja': 'らせん{状|じょう}で、ねじのように{動|うご}く{細菌|さいきん}もいます。'},
 {'sv': 'Huset har en spiralformig trappa upp till tornet.', 'ja': 'その{家|いえ}には、{塔|とう}へ{上|のぼ}るらせん{状|じょう}の{階段|かいだん}があります。'}],
 explanation={'sv': 'Spiralformig betyder att något är vridet runt i flera varv, som en skruv. Spiralformiga bakterier kan röra sig genom att snurra runt och skruva sig fram. Vissa spiralformiga bakterier kan göra människor sjuka.',
  'ja': '「spiralformig」は、ねじのようにぐるぐるとねじれているという{意味|いみ}です。らせん{状|じょう}の{細菌|さいきん}は、ねじのように{体|からだ}を{回|まわ}しながら{進|すす}むことができます。らせん{状|じょう}の{細菌|さいきん}の{中|なか}には、{人|ひと}を{病気|びょうき}にするものもいます。'})
reading = ('Små celler med stor betydelse', [
 'Bakterier är levande celler som är så små att man bara kan se dem i mikroskop. En vanlig bakterie är ungefär en tusendels millimeter lång. Ändå finns de nästan överallt: i jorden, i vattnet, på huden och i magen.',
 'Forskare beskriver ofta bakterier efter deras form. Det finns tre vanliga former. Klotformiga bakterier är runda som en boll och sitter ofta ihop i kedjor eller klasar. Stavformiga bakterier liknar korta, raka pinnar. Spiralformiga bakterier är vridna som en skruv.',
 'En bakterie har ingen cellkärna. Arvsmassan ligger i stället fritt i cellen, i en stor ring. Många bakterier har också en eller flera plasmider, som är små ringar av arvsmassa. Bakterier kan ge plasmider till varandra och på så sätt få nya egenskaper. Vissa bakterier har en flagell, en lång och tunn tråd som de snurrar för att simma fram.',
 'När en bakterie har vuxit tillräckligt, kan den dela sig på mitten och bli två. Om det finns mat och värme, kan det ske så ofta som var tjugonde minut. I ett laboratorium odlar man bakterier i en petriskål med näring. Efter ett dygn syns små prickar. Varje prick är en bakteriekoloni med miljontals bakterier, som alla kommer från en enda cell.',
 'Bakterier kan också göra skada där man inte väntar sig det. I en grotta i Frankrike finns berömda grottmålningar som är omkring 17 000 år gamla. När många besökare kom in i grottan, ändrades luften. Först växte alger på väggarna, och senare kom också mögel och bakterier. Därför är grottan nu stängd för allmänheten.'],
 [ch('q1', 'detail', 'Vilken form har stavformiga bakterier?', ['De liknar korta, raka pinnar', 'De är runda som en boll', 'De är vridna som en skruv', 'De ser ut som långa trådar'],
     'Stavformiga bakterier liknar korta, raka pinnar.', '{棒状|ぼうじょう}の{細菌|さいきん}は、{短|みじか}くまっすぐな{棒|ぼう}に{似|に}ています。'),
  tf('q2', 'detail', 'Arvsmassan i en bakterie ligger i en cellkärna.', False,
     'En bakterie har ingen cellkärna.', '{細菌|さいきん}には{細胞核|さいぼうかく}がありません。{遺伝情報|いでんじょうほう}は{細胞|さいぼう}の{中|なか}に{浮|う}かんでいます。'),
  ch('q3', 'usage', 'Vad använder en bakterie sin flagell till?', ['Att simma fram', 'Att dela sig', 'Att ta emot plasmider', 'Att äta näring'],
     'Vissa bakterier har en flagell, en lång och tunn tråd som de snurrar för att simma fram.', '{鞭毛|べんもう}を{回|まわ}して{泳|およ}いで{進|すす}みます。'),
  tf('q4', 'inference', 'Alla bakterier i en bakteriekoloni kommer från samma bakterie.', True,
     'Varje prick är en bakteriekoloni med miljontals bakterier, som alla kommer från en enda cell.', 'コロニーの{細菌|さいきん}はすべて、1{個|こ}の{細胞|さいぼう}から{増|ふ}えたものです。'),
  ch('q5', 'inference', 'Varför är grottan i Frankrike stängd för allmänheten?', ['Alger, mögel och bakterier började växa på väggarna', 'Grottmålningarna var för gamla', 'Grottan var för liten', 'Besökarna tog med sig målningar'],
     'Först växte alger på väggarna, och senare kom också mögel och bakterier.', '{多|おお}くの{見学者|けんがくしゃ}が{入|はい}って{空気|くうき}が{変|か}わり、{壁|かべ}に{藻|も}が、のちにかびや{細菌|さいきん}が{生|は}えたからです。')])
conv = ('Ni pratar om bakterier i vardagen och i laboratoriet.',
 ['Har du någon gång tittat på bakterier i ett mikroskop? Vad såg du?', 'Vilken mat i Japan och i Sverige görs med hjälp av bakterier?',
  'Tycker du att det är rätt att stänga en grotta med gamla målningar för besökare? Varför?', 'Hur skyddar du dig mot farliga bakterier i köket?'])
fd(237, 'bakteriers-uppbyggnad', 'Bakteriers uppbyggnad', '{細菌|さいきん}のつくり',
   'Lär dig beskriva hur en bakterie är byggd och vilka former den kan ha, och förklara hur bakterier förökar sig och odlas i ett laboratorium.',
   '{細菌|さいきん}がどのようなつくりで、どんな{形|かたち}をしているかを{説明|せつめい}し、{細菌|さいきん}がどう{増|ふ}え、{実験室|じっけんしつ}でどう{培養|ばいよう}されるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'bakterier'])
