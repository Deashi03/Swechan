import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.läderartad.1', explanation={
    'sv': 'Läderartad betyder att något är lite mjukt men starkt, som läder. Många kräldjur lägger ägg med ett läderartat skal. Skalet går inte sönder som ett hönsägg, utan det kan böjas lite. Det skyddar så att ungen inte torkar, men släpper in luft.',
    'ja': '「läderartad」は、{革|かわ}のように{少|すこ}しやわらかいけれど{丈夫|じょうぶ}だという{意味|いみ}です。{多|おお}くの{爬虫類|はちゅうるい}は、{革|かわ}のような{殻|から}の{卵|たまご}を{産|う}みます。その{殻|から}はニワトリの{卵|たまご}のように{割|わ}れず、{少|すこ}し{曲|ま}がります。{中|なか}の{子|こ}どもが{乾|かわ}かないように{守|まも}りながら、{空気|くうき}は{通|とお}します。'})
reading = ('Ägg, skinn och svansar', [
 'Fatima och hennes bror Ali har ett skolarbete om kräldjur och groddjur. De börjar vid dammen bakom skolan. Det är april, och i vattnet ligger stora klumpar av grodrom.',
 'Läraren Anna förklarar. – Honan lägger rom i vattnet, och hanen släpper ut sina spermier över den. Det kallas yttre befruktning. Rommen har inget skal, så den måste ligga i vatten.',
 '– Kräldjur har inre befruktning, säger Anna. Honan lägger oftast ägg med ett läderartat skal på land. Snoken lägger gärna sina ägg i en varm kompost. Men huggormen och skogsödlan är levandefödande. Honorna har ungarna i kroppen och solar sig för att hålla dem varma.',
 'I juni går klassen till en glänta i skogen. På en solvarm sten ligger en snok. När Ali kommer för nära väser den och glider snabbt bort. Bredvid stenen hittar Fatima ett tunt, gammalt skinn. – Ormen har ömsat skinn, säger Anna. Det gör den flera gånger om året.',
 'Sedan försöker Ali fånga en skogsödla. Den tappar svansen och springer in under en sten. – Svansen växer ut igen, men den blir inte lika lång, säger Anna. Vid lunch blir det mycket varmt, och ödlorna söker skugga under buskarna. – Kräldjur kan inte göra egen värme, så de flyttar mellan sol och skugga, förklarar Anna.'],
 [ch('q1', 'detail', 'Var lägger grodorna sin rom?', ['I vattnet', 'I komposten', 'På en sten', 'Under buskarna'],
     'Honan lägger rom i vattnet, och hanen släpper ut sina spermier över den.', 'メスは{水|みず}の{中|なか}に{卵|たまご}を{産|う}み、オスがその{上|うえ}に{精子|せいし}を{出|だ}します。'),
  ch('q2', 'usage', 'Varför säger Anna att ormen har ömsat skinn?', ['Fatima hittar ett gammalt skinn', 'Ormen väser', 'Ormen ligger på en sten', 'Ormen har lagt ägg'],
     'Bredvid stenen hittar Fatima ett tunt, gammalt skinn.', 'ファティマが{石|いし}のそばで{薄|うす}い{古|ふる}い{皮|かわ}を{見|み}つけたからです。'),
  ch('q3', 'detail', 'Vad gör snoken när Ali kommer för nära?', ['Den väser och glider bort', 'Den tappar svansen', 'Den lägger ägg', 'Den ömsar skinn'],
     'När Ali kommer för nära väser den och glider snabbt bort.', 'アリが{近|ちか}づきすぎると、ヘビはシューッと{音|おと}を{立|た}てて、すばやく{逃|に}げます。'),
  tf('q4', 'detail', 'Kräldjurens ägg har inget skal och måste ligga i vatten.', False,
     'Honan lägger oftast ägg med ett läderartat skal på land.', '{爬虫類|はちゅうるい}のメスはたいてい、{革|かわ}のような{殻|から}のある{卵|たまご}を{陸|りく}に{産|う}みます。'),
  tf('q5', 'inference', 'Ödlorna går in under buskarna för att det blir för varmt i solen.', True,
     'Vid lunch blir det mycket varmt, och ödlorna söker skugga under buskarna.', '{昼|ひる}ごろとても{暑|あつ}くなるので、トカゲは{茂|しげ}みの{下|した}の{日陰|ひかげ}に{入|はい}ります。')])
conv = ('Ni pratar om kräldjur och groddjur i Sverige och i Japan.',
 ['Har du sett en orm eller en ödla i naturen? Vad hände?', 'Vad tycker du är mest intressant med hur kräldjur och groddjur får ungar?',
  'Var söker du skugga när det är riktigt varmt?', 'Vilka kräldjur finns i Japan men inte i Sverige?'])
v4(81, 'kraldjur-och-groddjur', 'Kräldjur och groddjur', '{爬虫類|はちゅうるい}と{両生類|りょうせいるい}',
   'Lär dig berätta hur groddjur och kräldjur får ungar och hur ormar och ödlor beter sig i sol, skugga och fara.',
   '{両生類|りょうせいるい}と{爬虫類|はちゅうるい}がどのように{子|こ}どもを{産|う}むか、またヘビやトカゲが{日|ひ}なた、{日陰|ひかげ}、{危険|きけん}なときにどうふるまうかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['natur', 'djur', 'kräldjur', 'groddjur'],
   factSources=[('Hos de flesta grodor och paddor sker befruktningen utanför kroppen när honan lägger rommen i vattnet; rommen saknar skal och måste ligga i vatten.', 'Nationalencyklopedin (groddjur)', 'aldrig'),
                ('Kräldjur har inre befruktning. De flesta lägger ägg med ett läderartat skal, men vissa föder levande ungar.', 'Nationalencyklopedin (kräldjur)', 'aldrig'),
                ('Snoken lägger gärna sina ägg i komposter; huggorm och skogsödla föder levande ungar. Ormar ömsar skinn flera gånger per år, och ödlor kan tappa svansen, som växer ut igen men blir kortare.', 'Naturhistoriska riksmuseet (kräldjur och groddjur); Artdatabanken, SLU', 'aldrig')])
