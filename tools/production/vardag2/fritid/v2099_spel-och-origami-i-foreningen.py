import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.kursavgift.1', examples=[{'sv': 'Kursavgiften är 1 200 kronor, och då ingår allt material.', 'ja': '{受講料|じゅこうりょう}は1200クローナで、{材料費|ざいりょうひ}もすべて{含|ふく}まれています。'}])
fix('s.överlista.1', defSv='Vinna över någon genom att tänka bättre och lura honom eller henne.',
    defJa='{相手|あいて}よりうまく{考|かんが}えてだまし、{勝|か}つこと。',
    explanation={'sv': 'Att överlista någon är att vinna med huvudet, inte med styrka eller tur. Man får den andra att tro en sak och gör sedan något annat. Ordet används om spel, om sagor där ett litet djur lurar ett stort, och om den som lurar polisen. Vinna betyder bara att man vinner, hur som helst. Överlista betyder att man vinner för att man har lurat den andra.',
                 'ja': '「överlista」は、{力|ちから}や{運|うん}ではなく{頭|あたま}を{使|つか}って{勝|か}つことです。{相手|あいて}にあることを{信|しん}じさせておいて、{別|べつ}のことをします。ゲームや、{小|ちい}さな{動物|どうぶつ}が{大|おお}きな{動物|どうぶつ}をだます{昔話|むかしばなし}、{警察|けいさつ}をだます{人|ひと}などについて{使|つか}います。「vinna」はただ{勝|か}つことですが、「överlista」は{相手|あいて}をだまして{勝|か}つことです。'})
fix('s.bluffa.1', usageNote={'sv': 'Det är vanligt i kortspel, där de andra inte kan se dina kort.',
    'ja': 'ほかの{人|ひと}に{自分|じぶん}のカードが{見|み}えないトランプのゲームでよく{使|つか}います。'})
fix('s.avvakta.1', explanation={'sv': 'Den som avvaktar väljer att inte göra något ännu. I ett spel kan det vara klokt att avvakta och låta motspelaren visa sin plan först. Ordet är ganska formellt och vanligt i nyheter och på arbetsplatser: man avvaktar ett beslut eller ett svar. Vänta är det vanliga, neutrala ordet. Avvakta betyder att man har valt att vänta, för att veta mer innan man gör något.',
    'ja': '「avvakta」する{人|ひと}は、まだ{何|なに}もしないことを{選|えら}んでいます。ゲームでは、{様子|ようす}を{見|み}て、{相手|あいて}に{先|さき}に{作戦|さくせん}を{見|み}せさせるのが{賢|かしこ}いこともあります。この{言葉|ことば}はややかたく、ニュースや{職場|しょくば}でよく{使|つか}われます。「決定や返事を待つ」のように{使|つか}います。「vänta」はふつうの{言葉|ことば}です。「avvakta」は、もっと{知|し}ってから{動|うご}くために、{自分|じぶん}で{待|ま}つことを{選|えら}んだという{意味|いみ}です。'.replace('「決定や返事を待つ」', '「{決定|けってい}や{返事|へんじ}を{待|ま}つ」')})
fix('s.schackmatt.1', defSv='I ett spel på en bräda med svarta och vita rutor: kungen är i fara och kan inte räddas. Då är spelet slut.',
    defJa='{白|しろ}と{黒|くろ}のマスの{盤|ばん}で{遊|あそ}ぶゲームで、キングが{危|あぶ}なくて、もう{助|たす}からない{状態|じょうたい}。そこでゲームが{終|お}わる。')
fix('s.schackmatt.2', examples=[{'sv': 'Efter flytten var jag helt schackmatt.', 'ja': '{引|ひ}っ{越|こ}しのあと、{私|わたし}はくたくたでした。'},
                                {'sv': 'Han var schackmatt efter den långa resan.', 'ja': '{長|なが}い{旅|たび}のあと、{彼|かれ}はくたくたでした。'}])
fix('s.schack.1', usageNote={'sv': 'Man säger också ”Schack!” när den andra spelarens kung är i fara. Det japanska spelet shogi liknar schack.',
    'ja': '{相手|あいて}のキングが{危|あぶ}ないときにも「Schack!（チェック！）」と{言|い}います。{日本|にほん}の{将棋|しょうぎ}はチェスに{似|に}ています。'})

reading = ('Torsdag i föreningen', [
 'Varje torsdag träffas föreningen ”Spel och papper” i en lokal i centrum. Man kan spela eller göra något med händerna. Kursavgiften för hela hösten är låg, och då ingår papper, kaffe och kakor.',
 'I ena hörnet spelar Erik och Kenji schack. Erik tänker länge på varje drag. Kenji avvaktar. Han flyttar sina pjäser lugnt och väntar på ett misstag. Sedan låter han Erik ta en häst – men det var en fälla. – Schackmatt, säger Kenji. – Du överlistade mig, säger Erik och skrattar.',
 'Vid nästa bord spelar Sara och Johan kort. Sara ler och lägger ett kort med baksidan upp. – Hon bluffar, viskar Johan. Han har rätt, och Sara får tre minuspoäng. Johan skriver ner det i poängblocket.',
 'Längst bak sitter Naoko med en grupp nybörjare. Hon visar origami, den japanska konsten att vika papper. – Vik papperet på mitten, och sedan en gång till, säger hon. Efter en halvtimme har alla en liten fågel framför sig.',
 'När kvällen är slut är Erik helt schackmatt. – Nästa vecka gör jag origami i stället, säger han. Det är lugnare.',
 ], [
  ch('q1', 'detail', 'Vad ingår i kursavgiften?', ['Papper, kaffe och kakor', 'Ett schackspel', 'En resa', 'Ingenting'],
     'Kursavgiften för hela hösten är låg, och då ingår papper, kaffe och kakor.', '{受講料|じゅこうりょう}には{紙|かみ}、コーヒー、お{菓子|かし}が{含|ふく}まれています。'),
  ch('q2', 'detail', 'Varför förlorar Erik i schack?', ['Han går i en fälla', 'Han bluffar', 'Kenji har bättre kort', 'Han tänker för länge'],
     'Sedan låter han Erik ta en häst – men det var en fälla.', 'エリックはケンジのわなにかかって、チェスに{負|ま}けます。'),
  ch('q3', 'usage', 'Vad betyder det att Sara bluffar?', ['Hon låtsas att hon har bättre kort än hon har', 'Hon har de bästa korten', 'Hon har slutat spela', 'Hon räknar poängen'],
     '– Hon bluffar, viskar Johan.', 'サラは、{実際|じっさい}よりいいカードを{持|も}っているふりをしています。'),
  tf('q4', 'detail', 'Naoko visar hur man viker en fågel av papper.', True,
     'Efter en halvtimme har alla en liten fågel framför sig.', 'ナオコは{紙|かみ}で{鳥|とり}を{折|お}る{方法|ほうほう}を{教|おし}えます。'),
  tf('q5', 'inference', 'Erik är pigg när kvällen är slut.', False,
     'När kvällen är slut är Erik helt schackmatt.', '{夜|よる}の{終|お}わりには、エリックはすっかり{疲|つか}れています。'),
 ])
conv = ('Ni pratar om föreningar, spel och saker som man gör med händerna.',
 ['Spelar du schack, shogi eller något annat strategispel?', 'Har du provat origami? Vad kan du vika?', 'Brukar du bluffa när du spelar kort?', 'Vilken förening skulle du vilja vara med i?'])
v2(99, 'spel-och-origami-i-foreningen', 'Spel och origami i föreningen', 'サークルでゲームと{折|お}り{紙|がみ}',
   'Lär dig berätta om en kväll i en förening där man spelar och viker papper, och förstå vad man betalar för.',
   'ゲームをしたり{折|お}り{紙|がみ}をしたりするサークルの{夜|よる}について{話|はな}し、{何|なに}にお{金|かね}を{払|はら}うのかがわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel', 'förening'])
