import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.lokalbefolkning.1', explanation={
    'sv': 'Lokalbefolkningen är de som bor på en viss plats, till exempel i en by eller en stad. När en gerilla slåss mot soldater är lokalbefolkningen viktig: om folket hjälper gerillan med mat och platser att gömma sig på blir den svår att slå. Därför försöker båda sidor få folket på sin sida.',
    'ja': '「lokalbefolkning」は、{村|むら}や{町|まち}など、ある{場所|ばしょ}に{住|す}む{人々|ひとびと}です。ゲリラが{兵士|へいし}と{戦|たたか}うとき、{住民|じゅうみん}は{重要|じゅうよう}で、{住民|じゅうみん}が{食料|しょくりょう}や{隠|かく}れ{場所|ばしょ}を{与|あた}えれば、ゲリラを{倒|たお}すのは{難|むずか}しくなります。だから{両方|りょうほう}の{側|がわ}が{住民|じゅうみん}を{味方|みかた}につけようとします。'})
fix('s.ursäkta-att-jag-stör.1', defSv='Något artigt som man säger när man vill prata med någon som är upptagen eller som man inte känner.',
    defJa='{忙|いそが}しそうな{人|ひと}や{知|し}らない{人|ひと}に{話|はな}しかけるときに{言|い}う、{丁寧|ていねい}な{言葉|ことば}。')
fix('s.tipsa.1', examples=[{'sv': 'Kvinnan i kassan tipsade oss om en liten strand.', 'ja': 'レジの{女性|じょせい}が、{小|ちい}さな{浜辺|はまべ}のことを{教|おし}えてくれました。'}])
fix('s.smultronställe.1', explanation={
    'sv': 'Ett smultronställe kan vara en liten strand, en park eller en bänk med fin utsikt, alltså en plats som man håller av och gärna går tillbaka till. Ofta vill man inte berätta om den för alla, eftersom den då kanske blir full av folk. Ordet kommer från platser i skogen där det växer små söta vilda jordgubbar, som man helst inte avslöjar för andra.',
    'ja': '「smultronställe」は、{小|ちい}さな{浜辺|はまべ}や{公園|こうえん}、{景色|けしき}のいいベンチなど、{大好|だいす}きで{何度|なんど}も{行|い}きたくなる{場所|ばしょ}です。{人|ひと}でいっぱいになるかもしれないので、みんなには{教|おし}えたくないことがよくあります。もともとは、{森|もり}の{中|なか}で{小|ちい}さくて{甘|あま}い{野|の}イチゴ（smultron）が{生|は}えている{場所|ばしょ}のことで、{人|ひと}にはあまり{教|おし}えないものでした。'})
fix('s.smultronställe.2', defSv='En plats i naturen där det växer små vilda jordgubbar.')

reading = ('Fråga dem som bor där', [
 'Kenji och hans vän Saki reste runt i södra Sverige. En eftermiddag kom de till en liten stad vid kusten. De var hungriga, men de hade aldrig varit där förut.',
 'Kenji gick fram till en äldre man som satt på en bänk. – Ursäkta att jag stör, sa han. Vet du någon bra restaurang i närheten? Mannen log och sa att han kände till flera. – Restaurangen vid torget är en turistfälla. Jag rekommenderar det lilla fiskstället nere vid hamnen. Den rekommendationen hade de inte hittat på nätet.',
 'Mannen gav dem en vägbeskrivning, men han pratade snabbt och Saki förstod inte allt. Hon bad honom säga det en gång till. Då använde han kroppsspråk också och visade med armarna: först rakt fram, sedan till vänster vid kyrkan.',
 'Maten var mycket god. Servitrisen frågade var de kom ifrån, och sedan tipsade hon dem om en liten strand bakom skogen. – Det är mitt smultronställe, sa hon. Dit går nästan bara lokalbefolkningen.',
 'Nästa morgon gick de ut för att fråga om vägen till stranden, och snart hittade de dit. Där fanns bara några familjer från staden. Vattnet var kallt, och en kvinna sa att de inte skulle simma för länge. – Man kan få nedkylning fort, även på sommaren.',
 '– De bästa tipsen får man av människor som bor på platsen, sa Saki. Kenji höll med. Det var lättare än han hade trott att prata med någon som han inte kände, och med alla goda råd kände de sig trygga i den nya staden.',
 ], [
  ch('q1', 'detail', 'Vad sa mannen om restaurangen vid torget?', ['Att den är en turistfälla', 'Att den är hans smultronställe', 'Att den är billig och god', 'Att den är stängd'],
     '– Restaurangen vid torget är en turistfälla.', '{広場|ひろば}のレストランは{観光客|かんこうきゃく}{向|む}けの{割高|わりだか}な{店|みせ}だと{言|い}いました。'),
  ch('q2', 'inference', 'Varför bad Saki mannen att säga det en gång till?', ['Hon hade inte förstått allt', 'Hon hörde dåligt', 'Hon ville skriva ner namnet', 'Hon ville öva svenska'],
     'Mannen gav dem en vägbeskrivning, men han pratade snabbt och Saki förstod inte allt.', '{男|おとこ}の{人|ひと}が{速|はや}く{話|はな}したので、サキは{全部|ぜんぶ}はわからなかったからです。'),
  tf('q3', 'detail', 'Kvinnan på stranden sa att man kan bli för kall i vattnet även på sommaren.', True,
     '– Man kan få nedkylning fort, även på sommaren.', '{夏|なつ}でも、すぐに{体|からだ}が{冷|ひ}えすぎることがあると{言|い}いました。'),
  ch('q4', 'usage', 'Vad menar servitrisen med att stranden är hennes smultronställe?', ['Att hon tycker särskilt mycket om platsen', 'Att det växer mycket bär där', 'Att hon arbetar där', 'Att stranden är dyr'],
     '– Det är mitt smultronställe, sa hon.', '{特|とく}に{気|き}に{入|い}っている{場所|ばしょ}だという{意味|いみ}です。'),
  tf('q5', 'inference', 'Det var mycket turister på stranden.', False,
     'Där fanns bara några familjer från staden.', '{町|まち}の{家族|かぞく}が{何組|なんくみ}かいただけでした。'),
 ])
conv = ('Ni pratar om att fråga människor som bor på en plats om vägen och om tips.',
 ['Brukar du fråga lokalbefolkningen när du reser, eller använder du hellre mobilen?', 'Hur börjar du ett samtal med en främling på ett artigt sätt?', 'Har du något smultronställe som du kan tipsa om?', 'Hur känner man igen en turistfälla?'])
v2(132, 'lokalbefolkningens-tips', 'Fråga lokalbefolkningen', '{地元|じもと}の{人|ひと}に{尋|たず}ねる',
   'Lär dig börja ett samtal artigt med någon som bor på platsen, fråga om vägen och be om tips när du reser.',
   '{旅先|たびさき}で{地元|じもと}の{人|ひと}に{丁寧|ていねい}に{話|はな}しかけ、{道|みち}を{尋|たず}ねたり、おすすめを{聞|き}いたりできるようになります。',
   'B1', reading, conv, tags=['resor', 'kultur', 'samtal'])
