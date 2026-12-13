import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.insekt.1', examples=[{'sv': 'Det finns fler sorters insekter än alla andra djur tillsammans.', 'ja': '{昆虫|こんちゅう}の{種類|しゅるい}は、ほかのすべての{動物|どうぶつ}の{種類|しゅるい}を{合|あ}わせたよりも{多|おお}いです。'}])
fix('s.dagfjäril.1', examples=[{'sv': 'Det finns drygt hundra olika sorters dagfjärilar i Sverige.', 'ja': 'スウェーデンには{百|ひゃく}{種|しゅ}あまりのチョウがいます。'}])
fix('s.ögonfläck.1', examples=[{'sv': 'Fåglar blir rädda för ögonfläckarna.', 'ja': '{鳥|とり}は{目玉模様|めだまもよう}を{怖|こわ}がります。'}])
reading = ('Fjärilar i trädgården', [
 'Det är en varm dag i april. Elsa och hennes pappa Per sitter i trädgården. Plötsligt ser Elsa en gul fjäril som fladdrar förbi. – Titta, en citronfjäril! säger pappa. Den har sovit hela vintern. För många är den första citronfjärilen ett säkert tecken på att våren har kommit.',
 'Fjärilar är insekter, och de har sex ben och fyra vingar. Senare på våren kommer fler sorter. Påfågelögat är rött och har en stor ögonfläck på varje vinge. När en fågel kommer nära öppnar fjärilen vingarna. Då ser det ut som om ett stort djur tittar på fågeln, och fågeln blir rädd. Kålfjärilen är vit med svarta fläckar och lägger sina ägg på kål.',
 'Elsa tittar på en fjäril som sitter på en blomma. Den har en lång sugsnabel som den sticker ner i blomman. – Vuxna fjärilar kan inte äta som vi, säger pappa. De suger upp söt mat från blommorna i stället.',
 'På kvällen tänder de lampan utanför huset. Snart kommer flera bruna och grå nattfjärilar. Ljuset lockar dem. Dagfjärilarna flyger på dagen, och de har ofta starkare färger.',
 'Pappa berättar att det finns ungefär 2 700 sorters fjärilar i Sverige, men bara drygt hundra av dem är dagfjärilar. – Så de flesta fjärilar är nattfjärilar? frågar Elsa. – Ja, säger pappa. Elsa vill fånga en nattfjäril i en burk, men pappa säger att den ska få flyga fri.'],
 [ch('q1', 'detail', 'Vilken fjäril ser Elsa först på våren?', ['En citronfjäril', 'En kålfjäril', 'Ett påfågelöga', 'En nattfjäril'],
     '– Titta, en citronfjäril! säger pappa.', '{黄色|きいろ}いヤマキチョウです。'),
  ch('q2', 'inference', 'Varför öppnar påfågelögat vingarna när en fågel kommer nära?', ['För att fågeln ska bli rädd', 'För att flyga mot ljuset', 'För att dricka från en blomma', 'För att lägga ägg'],
     'Då ser det ut som om ett stort djur tittar på fågeln, och fågeln blir rädd.', '{目玉模様|めだまもよう}が{大|おお}きな{動物|どうぶつ}の{目|め}のように{見|み}えて、{鳥|とり}が{怖|こわ}がるからです。'),
  ch('q3', 'usage', 'Vad gör en fjäril med sin sugsnabel?', ['Den suger upp söt mat från blommor', 'Den äter blad', 'Den bygger ett bo', 'Den lägger ägg'],
     'De suger upp söt mat från blommorna i stället.', 'ストローのような{口|くち}で、{花|はな}の{甘|あま}い{蜜|みつ}を{吸|す}います。'),
  tf('q4', 'detail', 'De flesta fjärilarna i Sverige är dagfjärilar.', False,
     'Pappa berättar att det finns ungefär 2 700 sorters fjärilar i Sverige, men bara drygt hundra av dem är dagfjärilar.', 'チョウ（{昼|ひる}に{飛|と}ぶもの）は{百|ひゃく}{種|しゅ}あまりで、ほとんどはガです。'),
  tf('q5', 'inference', 'Nattfjärilarna kommer till huset på grund av ljuset.', True,
     'Ljuset lockar dem.', '{電灯|でんとう}の{光|ひかり}に{引|ひ}き{寄|よ}せられて{来|き}ます。')])
conv = ('Ni pratar om fjärilar och andra insekter.',
 ['Vilka fjärilar har du sett där du bor?', 'Tycker du om insekter, eller är du rädd för dem?',
  'Vilket är det första tecknet på våren för dig?', 'Varför tror du att nattfjärilar flyger mot lampor?'])
vd(203, 'fjarilar-i-tradgarden', 'Fjärilar i trädgården', '{庭|にわ}のチョウとガ',
   'Lär dig att känna igen vanliga fjärilar, skilja på dagfjärilar och nattfjärilar och berätta hur fjärilar äter och skyddar sig.',
   'よく{見|み}かけるチョウを{見分|みわ}け、チョウとガを{区別|くべつ}し、チョウがどのように{食|た}べ、{身|み}を{守|まも}るかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'djur', 'insekter'],
   factSources=[
    ('Insekterna är den artrikaste djurgruppen: omkring en miljon arter är beskrivna, fler än alla andra djurarter tillsammans.', 'Nationalencyklopedin, ”insekter”; Encyclopaedia Britannica, ”insect”', 'aldrig'),
    ('I Sverige finns omkring 2 700 arter av fjärilar; drygt hundra av dem är dagfjärilar och resten räknas som nattfjärilar.', 'Naturvårdsverket, ”Vilda pollinatörer”; Svensk dagfjärilsövervakning, Lunds universitet', 'aldrig'),
    ('Citronfjärilen (Gonepteryx rhamni) övervintrar som fullbildad fjäril och är ofta den första fjärilen som syns på våren.', 'SLU Artdatabanken, ”citronfjäril”; Nationalencyklopedin, ”citronfjäril”', 'aldrig'),
    ('Påfågelögat (Aglais io) har stora ögonfläckar; försök har visat att de kan skrämma bort småfåglar när fjärilen öppnar vingarna.', 'Vallin m.fl., Proceedings of the Royal Society B 2005; Nationalencyklopedin, ”påfågelöga”', 'aldrig'),
    ('Vuxna fjärilar saknar tuggande mundelar och suger näring, oftast nektar, med sin sugsnabel. Kålfjärilen lägger äggen på korsblommiga växter som kål. Många nattfjärilar dras till ljus.', 'Nationalencyklopedin, ”fjärilar”, ”kålfjäril”, ”nattfjärilar”', 'aldrig')])
