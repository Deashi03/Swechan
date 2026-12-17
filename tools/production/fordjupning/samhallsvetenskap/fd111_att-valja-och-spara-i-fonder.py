import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Olika sorters fonder', [
 'Aktier, obligationer och fondandelar kallas med ett gemensamt ord för värdepapper. För många svenskar är fonder det vanligaste sättet att äga värdepapper. När man sparar i en fond köper man fondandelar, och värdet på varje fondandel beror på värdet av allt som fonden äger.',
 'Det finns flera sorters fonder. En aktiefond köper aktier i många olika företag. Den kan gå upp mycket under bra år men också ner mycket under dåliga år. En räntefond köper obligationer och andra räntepapper. Risken är mindre, men pengarna växer oftast långsammare. En blandfond äger både aktier och räntepapper.',
 'Ett index visar hur det går för en hel grupp aktier, till exempel de största företagen i ett land. En indexfond köper helt enkelt alla aktier som finns i ett index. Eftersom ingen behöver välja aktier är förvaltningsavgiften låg.',
 'Förvaltningsavgiften är det som det kostar varje år att ha pengar i en fond. Den kan verka liten, men en skillnad på en procent per år kan bli mycket pengar efter tjugo eller trettio år. Därför är det klokt att jämföra avgifterna innan man väljer fond.',
 'Det är mycket vanligt att fondspara i Sverige, och många gör det genom att månadsspara. Då drar banken samma summa varje månad, ofta efter löningen. Man köper ibland när kursen är hög och ibland när den är låg, och man behöver inte fundera på när det är bäst att köpa.'],
 [ch('q1', 'detail', 'Vad köper en räntefond?', ['Obligationer och andra räntepapper', 'Bara aktier', 'Både aktier och hus', 'Fondandelar i andra fonder'],
     'En räntefond köper obligationer och andra räntepapper.', '{債券投資信託|さいけんとうししんたく}は{債券|さいけん}などの{金利商品|きんりしょうひん}を{買|か}います。'),
  ch('q2', 'usage', 'Vilket ord passar? Hon sätter in 300 kronor i en fond varje månad. Hon …', ['månadssparar', 'lånar upp', 'delar ut', 'betalar tillbaka'],
     'Det är mycket vanligt att fondspara i Sverige, och många gör det genom att månadsspara.', '{毎月|まいつき}{同|おな}じ{金額|きんがく}を{貯|た}めることを「månadsspara」と{言|い}います。'),
  tf('q3', 'inference', 'En indexfond har ofta låg avgift, eftersom ingen behöver välja aktier.', True,
     'Eftersom ingen behöver välja aktier är förvaltningsavgiften låg.', '{株|かぶ}を{選|えら}ぶ{必要|ひつよう}がないので、{信託報酬|しんたくほうしゅう}が{低|ひく}くなります。'),
  tf('q4', 'detail', 'En aktiefond går alltid upp.', False,
     'Den kan gå upp mycket under bra år men också ner mycket under dåliga år.', '{株式投資信託|かぶしきとうししんたく}は、よい{年|とし}には{大|おお}きく{上|あ}がりますが、{悪|わる}い{年|とし}には{大|おお}きく{下|さ}がることもあります。'),
  ch('q5', 'inference', 'Varför är det klokt att jämföra avgifterna innan man väljer fond?', ['En liten skillnad kan bli mycket pengar efter många år', 'Alla fonder har samma avgift', 'Avgiften betalas bara en gång', 'Banken bestämmer avgiften själv'],
     'Den kan verka liten, men en skillnad på en procent per år kan bli mycket pengar efter tjugo eller trettio år.', '{年|ねん}1パーセントの{差|さ}でも、20{年|ねん}、30{年|ねん}たつと{大|おお}きな{金額|きんがく}になるからです。')])
conv = ('Ni pratar om fonder och om hur man sparar på lång sikt.',
 ['Fondsparar du, eller skulle du vilja göra det?', 'Vilken sorts fond skulle du välja: en aktiefond, en räntefond eller en blandfond? Varför?',
  'Varför tror du att indexfonder har blivit så populära?', 'Hur sparar unga människor i Japan, tror du?'])
fd(111, 'att-valja-och-spara-i-fonder', 'Att välja och spara i fonder', 'ファンドの{選|えら}び{方|かた}と{積|つ}み{立|た}て',
   'Lär dig förklara skillnaden mellan olika sorters fonder, varför avgiften spelar stor roll och hur man kan spara lite varje månad.',
   'さまざまな{種類|しゅるい}のファンドの{違|ちが}い、なぜ{手数料|てすうりょう}が{大切|たいせつ}なのか、そして{毎月|まいつき}{少|すこ}しずつ{積|つ}み{立|た}てる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'bank'])
