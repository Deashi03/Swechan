import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.konkurs.1', explanation={
    'sv': 'Konkurs är när ett företag eller en person inte kan betala det som de är skyldiga, och inte heller kommer att kunna det. Då kan en domstol besluta om konkurs. En person som domstolen väljer säljer det som finns kvar och delar pengarna mellan dem som ska ha betalt. De som arbetade i företaget kan få sin lön från staten.',
    'ja': '「konkurs」は、{会社|かいしゃ}や{個人|こじん}が{払|はら}うべきお{金|かね}を{払|はら}えず、これからも{払|はら}えない{状態|じょうたい}のことです。そのとき、{裁判所|さいばんしょ}が{破産|はさん}を{決定|けってい}することができます。{裁判所|さいばんしょ}が{選|えら}んだ{人|ひと}が{残|のこ}っているものを{売|う}り、お{金|かね}を{受|う}け{取|と}るべき{人|ひと}たちに{分|わ}けます。その{会社|かいしゃ}で{働|はたら}いていた{人|ひと}は、{国|くに}から{給料|きゅうりょう}を{受|う}け{取|と}ることができます。'})

reading = ('Hur ska folk hitta Majas smycken?', [
 'Maja gör smycken och säljer dem på nätet. Hennes smycken är fina, men få känner till dem. Förra året sålde hon så lite att hon var rädd att gå i konkurs. – Du måste lägga mer tid och pengar på marknadsföring, säger hennes vän Markus, som arbetar med reklam.',
 'Först gör de en logotyp, så att varumärket blir lätt att känna igen. Sedan börjar Maja marknadsföra smyckena på sociala medier. Hon visar nya bilder varje dag och svarar på frågor.',
 'För att nå ut till äldre kunder annonserar hon också. Hon sätter in en annons i en lokal tidning. En lördag delar hon ut flygblad utanför en stor butik i stan.',
 'I november gör de en reklamkampanj. Under en vecka får alla nya kunder 20 procent rabatt. Erbjudandet syns överallt på nätet, och Maja säljer mer än någonsin.',
 'På våren träffar Maja några butiker som vill sälja hennes smycken. Flera kunder skriver positiva recensioner på nätet. Nu går det bättre, och Maja behöver inte längre vara rädd för konkurs. – Ett gott rykte är den bästa reklamen, säger Markus.'],
 [ch('q1', 'detail', 'Vad gör Maja och Markus först?', ['En logotyp', 'En reklamkampanj', 'En annons', 'Flygblad'],
     'Först gör de en logotyp, så att varumärket blir lätt att känna igen.', 'まずロゴを{作|つく}って、ブランドを{覚|おぼ}えてもらいやすくします。'),
  ch('q2', 'inference', 'Varför sätter Maja in en annons i en lokal tidning?', ['För att nå ut till äldre kunder', 'För att det är gratis', 'För att Markus arbetar där', 'För att hon inte har en dator'],
     'För att nå ut till äldre kunder annonserar hon också.', '{年配|ねんぱい}のお{客|きゃく}さんに{届|とど}くようにするためです。'),
  ch('q3', 'detail', 'Vad får nya kunder under reklamkampanjen?', ['20 procent rabatt', 'Ett gratis smycke', 'En present', 'Gratis kaffe'],
     'Under en vecka får alla nya kunder 20 procent rabatt.', '20パーセントの{割引|わりびき}です。'),
  ch('q4', 'usage', 'Vad betyder det att gå i konkurs?', ['Att ett företag inte kan betala och måste sluta', 'Att ett företag växer snabbt', 'Att ett företag flyttar', 'Att ett företag gör reklam'],
     'Förra året sålde hon så lite att hon var rädd att gå i konkurs.', '「gå i konkurs」は、{会社|かいしゃ}が{支払|しはら}いができなくなってやめなければならないこと、つまり{倒産|とうさん}することです。'),
  tf('q5', 'inference', 'Markus tycker att det som kunderna säger om Maja är viktigare än annonser.', True,
     'Ett gott rykte är den bästa reklamen, säger Markus.', 'マルクスは、よい{評判|ひょうばん}が{一番|いちばん}の{広告|こうこく}だと{考|かんが}えています。')])
conv = ('Ni pratar om reklam och om hur ett litet företag kan bli känt.',
 ['Vilken reklam kommer du ihåg? Varför tror du att du minns den?', 'Följer du något företag på sociala medier?',
  'Vilken logotyp känner alla igen, tror du?', 'Litar du mer på en annons eller på vad andra kunder skriver?'])
gk(123, 'marknadsforing', 'Marknadsföring', 'マーケティング',
   'Lär dig hur ett litet företag gör sig känt med varumärke, annonser och sociala medier, och varför det kan vara avgörande för att klara sig.',
   '{小|ちい}さな{会社|かいしゃ}がブランド、{広告|こうこく}、SNSを{使|つか}ってどのように{知|し}られるようになるのか、そしてそれがなぜ{会社|かいしゃ}が{生|い}き{残|のこ}るために{大切|たいせつ}なのかを{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande', 'reklam'],
   factSources=[('Det är tingsrätten som beslutar om konkurs, och anställda kan få lön genom den statliga lönegarantin.', 'Konkurslagen (1987:672) och lönegarantilagen (1992:497) (riksdagen.se)', 'årligen')])
