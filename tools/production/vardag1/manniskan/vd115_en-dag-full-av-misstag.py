import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.klanta-sig.1', examples=[{'sv': 'Han klantade sig och fick kaffe på datorn.', 'ja': '{彼|かれ}はドジを{踏|ふ}んで、パソコンにコーヒーをかけてしまいました。'}])
reading = ('En dag när allt gick snett', [
 'Allt gick snett för Aiko i tisdags. På morgonen tog hon Saras nycklar av misstag. – Hoppsan! sa hon när hon såg det. Sedan glömde hon sin dator på bussen. Hon hade klantat sig igen.',
 'På svenskkursen fick hon tillbaka sin text. Den hade fem stavfel och en stor tabbe: hon hade skrivit kock när hon menade kök. – Det är ett vanligt nybörjarfel, sa läraren. Men Aiko fick bakläxa och måste skriva texten igen.',
 'Hennes vän Kenji på kursen hade tagit miste på uppgiften och skrivit om fel sak. Det var en felbedömning att inte fråga läraren. Den sista frågan var så svår att alla gick bet på den.',
 'Hemma rättade Aiko sina uppgifter med hjälp av facit. Där fanns det fler missar. Hon provade sig fram med olika ord tills meningarna blev rätt.',
 'På kvällen var hon ledsen. Men Sara sa: – Man måste kunna förlåta sig själv. Alla gör fel. Var inte så hård mot dig själv, och skratta åt dina misstag! Aiko förstod att det är så man lär sig.'],
 [ch('q1', 'detail', 'Vad glömde Aiko på bussen?', ['Sin dator', 'Saras nycklar', 'Sin text', 'Sin väska'],
     'Sedan glömde hon sin dator på bussen.', 'アイコはバスにパソコンを{忘|わす}れました。'),
  ch('q2', 'usage', 'Aiko skrev ”kock” när hon menade ”kök”. Vad kallar texten det?', ['En tabbe', 'En felbedömning', 'Ett stavfel', 'En bakläxa'],
     'Den hade fem stavfel och en stor tabbe: hon hade skrivit kock när hon menade kök.', '「kök（{台所|だいどころ}）」のつもりで「kock（コック）」と{書|か}いたのは、{恥|は}ずかしい「tabbe（へま）」です。'),
  ch('q3', 'inference', 'Varför skrev Kenji om fel sak?', ['Han hade tagit miste på uppgiften', 'Han var sjuk', 'Han hade glömt sin dator', 'Han ville skämta'],
     'Hennes vän Kenji på kursen hade tagit miste på uppgiften och skrivit om fel sak.', 'ケンジは{課題|かだい}を{勘違|かんちが}いしていたからです。'),
  tf('q4', 'detail', 'Aiko rättade sina uppgifter med hjälp av facit.', True,
     'Hemma rättade Aiko sina uppgifter med hjälp av facit.', 'アイコは{家|いえ}で{解答|かいとう}を{見|み}ながら{答|こた}え{合|あ}わせをしました。'),
  tf('q5', 'inference', 'Sara tycker att Aiko ska vara hård mot sig själv.', False,
     'Man måste kunna förlåta sig själv.', 'サラは「{自分|じぶん}を{許|ゆる}せないといけない」と{言|い}っています。')])
conv = ('Ni pratar om att göra misstag och lära sig av dem.',
 ['Berätta om en dag när allt gick snett.', 'Vilka nybörjarfel gör man ofta när man lär sig svenska?', 'Är det lätt för dig att förlåta dig själv?', 'Vad gör du när du har gjort en tabbe inför andra?'])
vd(115, 'en-dag-full-av-misstag', 'En dag full av misstag', '{間違|まちが}いだらけの{一日|いちにち}',
   'Lär dig prata om stora och små misstag, om att rätta dem och om att ta det lugnt när något går fel.',
   '{大|おお}きな{間違|まちが}いや{小|ちい}さな{間違|まちが}い、それを{直|なお}すこと、そして{何|なに}かがうまくいかなかったときに{落|お}ち{着|つ}いて{受|う}け{止|と}めることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['lärande', 'misstag'])
