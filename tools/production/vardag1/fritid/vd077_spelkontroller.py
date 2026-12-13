import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('En kontroll till', [
 'Kenji har köpt en gammal konsol på nätet. Den fungerar bra, men det följde bara med en handkontroll. På fredag kommer hans kollega Johan för att spela, så Kenji köper en spelkontroll till.',
 'Den gamla handkontrollen har sladd, men den nya har ingen. Först måste konsolen hitta den nya kontrollen. Kenji trycker på en liten knapp på konsolen och väntar tills en lampa lyser grönt.',
 'Johan har inte spelat på länge. – Vilken knapp ska jag trycka på för att hoppa? frågar han. Kenji visar: – Du går med vänster spak och tittar runt med höger. Ha tummarna på spakarna hela tiden. I menyn använder du styrkorset. Med en axelknapp byter du vapen, och med den andra springer du.',
 'När Johans figur ramlar ner i ett hål skakar handkontrollen i händerna på honom. – Oj, det känns ju på riktigt! skrattar han.',
 'Kenji berättar att han också har en bärbar konsol som han spelar på i tåget. – Och min bror har en rörelsekontroll. Då styr man med hela kroppen. – Det får bli nästa gång, säger Johan. Nu vill jag vinna över dig i det här spelet först.'],
 [ch('q1', 'inference', 'Varför köper Kenji en spelkontroll till?', ['Så att de kan spela två', 'Den gamla är trasig', 'Johan har bett honom', 'Konsolen fungerar inte'],
     'På fredag kommer hans kollega Johan för att spela, så Kenji köper en spelkontroll till.', '{金曜日|きんようび}に{同僚|どうりょう}のヨハンが{遊|あそ}びに{来|く}るので、{二人|ふたり}で{遊|あそ}べるようにコントローラーをもう{一|ひと}つ{買|か}います。'),
  ch('q2', 'detail', 'Vad använder man för att gå i spelet?', ['Vänster spak', 'Höger spak', 'Styrkorset', 'En axelknapp'],
     'Du går med vänster spak och tittar runt med höger.', '{左|ひだり}のスティックで{歩|ある}き、{右|みぎ}のスティックで{周|まわ}りを{見|み}ます。'),
  ch('q3', 'detail', 'Vad gör man med en av axelknapparna?', ['Byter vapen', 'Hoppar', 'Går framåt', 'Tittar runt'],
     'Med en axelknapp byter du vapen, och med den andra springer du.', '{一方|いっぽう}のショルダーボタンで{武器|ぶき}を{替|か}え、もう{一方|いっぽう}で{走|はし}ります。'),
  tf('q4', 'detail', 'Den nya kontrollen har ingen sladd.', True,
     'Den gamla handkontrollen har sladd, men den nya har ingen.', '{古|ふる}いコントローラーにはコードがありますが、{新|あたら}しいほうにはありません。'),
  ch('q5', 'usage', 'Vad gör man med en rörelsekontroll?', ['Styr spelet med kroppen', 'Byter vapen', 'Spelar på tåget', 'Pausar spelet'],
     'Då styr man med hela kroppen.', 'モーションコントローラーでは、{体|からだ}{全体|ぜんたい}を{動|うご}かしてゲームを{操作|そうさ}します。')])
conv = ('Ni ska spela ett datorspel tillsammans. En av er förklarar för den andra hur man styr.',
 ['Vilka knappar använder du mest när du spelar?', 'Spelar du hellre med handkontroll eller med mus och tangenter?',
  'Har du provat att styra ett spel med hela kroppen? Hur kändes det?', 'Vad gör du när ett spel är svårt att styra?'])
vd(77, 'spelkontroller', 'Spelkontroller', 'ゲームのコントローラー',
   'Du lär dig att förklara hur man styr ett datorspel: vad delarna på en handkontroll heter, hur du säger åt någon vilken knapp hen ska trycka på och vad som skiljer en konsol under tv:n från en bärbar.',
   'ゲームの{操作|そうさ}のしかたを{説明|せつめい}できるようになります。コントローラーの{各部分|かくぶぶん}の{名前|なまえ}、どのボタンを{押|お}すかを{人|ひと}に{伝|つた}える{言|い}い{方|かた}、テレビにつなぐゲーム{機|き}と{携帯用|けいたいよう}ゲーム{機|き}の{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['spel', 'datorspel', 'fritid'])
