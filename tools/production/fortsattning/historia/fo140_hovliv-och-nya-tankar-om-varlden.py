import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.astronom.1', defSv='En forskare som studerar stjärnor, planeter och annat som finns på himlen.')
fix('s.världsbild.1', defSv='Hur man tror att världen, jorden och himlen ser ut och fungerar.',
    examples=[{'sv': 'Upptäckten förändrade människornas världsbild.', 'ja': 'その{発見|はっけん}は{人々|ひとびと}の{世界観|せかいかん}を{変|か}えました。'},
    {'sv': 'Kopernikus menade att den gamla världsbilden var fel.', 'ja': 'コペルニクスは、{古|ふる}い{宇宙観|うちゅうかん}はまちがっていると{考|かんが}えました。'}],
    explanation={'sv': 'Under medeltiden hade man en världsbild där jorden låg stilla i mitten och solen, månen och stjärnorna gick runt den. Under 1500- och 1600-talet ersattes den av en ny världsbild där jorden går runt solen. Ordet kan också betyda en persons syn på livet och samhället.',
    'ja': '{中世|ちゅうせい}には、{地球|ちきゅう}が{中心|ちゅうしん}に{止|と}まっていて、{太陽|たいよう}や{月|つき}、{星|ほし}がそのまわりを{回|まわ}っているという{世界観|せかいかん}がありました。16{世紀|せいき}から17{世紀|せいき}にかけて、それは{地球|ちきゅう}が{太陽|たいよう}のまわりを{回|まわ}るという{新|あたら}しい{世界観|せかいかん}に{変|か}わりました。また、{人生|じんせい}や{社会|しゃかい}についての{個人|こじん}の{見方|みかた}という{意味|いみ}でも{使|つか}います。'})
fix('s.omloppsbana.1', defSv='Den väg som en planet eller en måne följer när den går runt en stjärna eller en planet.',
    explanation={'sv': 'En omloppsbana är vägen som en himlakropp följer runt en annan. Jorden behöver ett år för att gå ett varv i sin omloppsbana runt solen. Johannes Kepler visade på 1600-talet att planeternas omloppsbanor inte är helt runda, utan lite längre åt ett håll.',
    'ja': '「omloppsbana」は、ある{天体|てんたい}がほかの{天体|てんたい}のまわりを{回|まわ}る{道|みち}です。{地球|ちきゅう}は{太陽|たいよう}のまわりの{軌道|きどう}を1{年|ねん}かけて1{周|しゅう}します。17{世紀|せいき}にヨハネス・ケプラーは、{惑星|わくせい}の{軌道|きどう}は{完全|かんぜん}な{円|えん}ではなく、{少|すこ}し{引|ひ}き{伸|の}ばされた{円|えん}の{形|かたち}をしていることを{示|しめ}しました。'})

reading = ('Drottningen, stjärnorna och karavanerna', [
 'Drottning Kristina regerade i Sverige på 1640-talet och början av 1650-talet. Vid hennes hov hölls det fester och baler. Kristina hade också en gunstling, en ung adelsman som fick slott och mark av henne. Vid hoven i Europa började män under 1600-talet bära långa peruker.',
 'Kristina var mycket intresserad av vetenskap. Filosofen Descartes från Frankrike kom till hennes hov år 1649. Det var en tid när världsbilden förändrades. Förr trodde man att jorden låg stilla i mitten och att solen gick runt den. Nu visade astronomer att jorden och de andra planeterna går runt solen.',
 'Den nya bilden av solsystemet var banbrytande. Johannes Kepler visade att planeternas omloppsbanor inte är helt runda. Senare kunde Isaac Newton förklara varför planeterna rör sig som de gör.',
 'Mycket av den kunskap som forskarna i Europa byggde på kom från andra delar av världen. Forskare i städer som Bagdad och Kairo hade studerat stjärnorna i hundratals år. Deras böcker och idéer spreds längs handelsvägarna, tillsammans med kryddor, tyger och guld.',
 'Genom Sahara gick karavaner med hundratals kameler. De förde salt och guld mellan Nordafrika och länderna söder om Sahara. I städer som Timbuktu fanns det stora bibliotek med böcker om bland annat matematik och stjärnor.',
 ], [
 ch('q1', 'detail', 'Vad fick Kristinas gunstling av henne?', ['Slott och mark', 'Peruker', 'En karavan', 'Böcker från Timbuktu'],
    'Kristina hade också en gunstling, en ung adelsman som fick slott och mark av henne.',
    'クリスティーナ{女王|じょおう}のお{気|き}に{入|い}りだった{若|わか}い{貴族|きぞく}は、{女王|じょおう}から{城|しろ}や{土地|とち}をもらいました。'),
 ch('q2', 'usage', 'Vad betyder det att den nya bilden av solsystemet var banbrytande?', ['Den var helt ny och visade vägen för andra', 'Den var gammal och välkänd', 'Den var fel', 'Den var bara till för kungar'],
    'Den nya bilden av solsystemet var banbrytande.',
    '「banbrytande」は、まったく{新|あたら}しく、ほかの{人|ひと}たちが{続|つづ}く{道|みち}を{開|ひら}くという{意味|いみ}です。'),
 tf('q3', 'detail', 'Kepler visade att planeternas omloppsbanor är helt runda.', False,
    'Johannes Kepler visade att planeternas omloppsbanor inte är helt runda.',
    'ケプラーは、{惑星|わくせい}の{軌道|きどう}が{完全|かんぜん}な{円|えん}ではないことを{示|しめ}しました。'),
 ch('q4', 'inference', 'Hur kom kunskap från städer som Bagdad till Europa?', ['Längs handelsvägarna', 'Genom baler vid hovet', 'Med Descartes från Frankrike', 'Genom peruker'],
    'Deras böcker och idéer spreds längs handelsvägarna, tillsammans med kryddor, tyger och guld.',
    'バグダッドやカイロの{本|ほん}や{考|かんが}えは、{香辛料|こうしんりょう}や{布|ぬの}と{一緒|いっしょ}に{交易路|こうえきろ}を{通|とお}って{広|ひろ}がりました。'),
 tf('q5', 'inference', 'Karavanerna förde inte bara varor utan också kunskap genom Sahara.', True,
    'I städer som Timbuktu fanns det stora bibliotek med böcker om bland annat matematik och stjärnor.',
    '{隊商|たいしょう}の{道|みち}にあるトンブクトゥには{大|おお}きな{図書館|としょかん}があったので、{知識|ちしき}も{運|はこ}ばれていたと{考|かんが}えられます。'),
 ])
conv = ('Ni pratar om hur nya kunskaper förändrar hur människor ser på världen.',
 ['Vilken upptäckt i vår tid tycker du är banbrytande?', 'Hur tror du att det kändes att få höra att jorden går runt solen?',
  'Hur sprids kunskap mellan länder i dag, jämfört med förr?', 'Varför tror du att kungar och drottningar ville ha forskare vid sitt hov?'])
fo(140, 'hovliv-och-nya-tankar-om-varlden', 'Hovliv och nya tankar om världen', '{宮廷|きゅうてい}の{暮|く}らしと{新|あたら}しい{世界観|せかいかん}',
   'Lär dig berätta om livet vid drottning Kristinas hov och förklara hur den nya bilden av solsystemet växte fram med kunskap från många delar av världen.',
   'クリスティーナ{女王|じょおう}の{宮廷|きゅうてい}の{暮|く}らしについて{話|はな}し、{世界|せかい}の{多|おお}くの{地域|ちいき}の{知識|ちしき}をもとに、{太陽系|たいようけい}の{新|あたら}しい{見方|みかた}がどのように{生|う}まれたかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'tidigmodern tid', 'vetenskap'],
   factSources=[('Kristina var regerande drottning 1644–1654; Magnus Gabriel De la Gardie var hennes gunstling och fick stora förläningar. Descartes kom till Stockholm 1649 och dog där 1650.', 'Nationalencyklopedin, artiklarna Kristina, Magnus Gabriel De la Gardie och René Descartes', 'aldrig'),
    ('Kepler visade att planetbanorna är ellipser (1609); Newton förklarade planeternas rörelser med gravitationslagen (1687).', 'Nationalencyklopedin, artiklarna Johannes Kepler och Isaac Newton', 'aldrig'),
    ('Karavaner över Sahara handlade med salt och guld; Timbuktu hade stora samlingar av handskrifter om bland annat matematik och astronomi.', 'Nationalencyklopedin, artikeln Timbuktu; UNESCO', 'aldrig')])
