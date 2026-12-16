import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Texter på skinn och spår i jorden', [
 'Under järnåldern var det få som kunde skriva, och de skrev mest korta texter på stenar. Skriftliga källor om Sverige blir vanligare först under medeltiden, när kyrkan kom till landet. Munkarna kunde läsa och skriva, och de skrev oftast på latin.',
 'En handskrift skrev man på pergament, som är gjort av skinn från kalvar eller får. Man skrev med en fjäderpenna och bläck. Pergament var dyrt, så för korta texter som inte skulle sparas använde man en vaxtavla.',
 'På 1200- och 1300-talet började man nedteckna de gamla landskapslagarna, som tidigare bara fanns i människors minne. En urkund är något annat: ett officiellt brev där till exempel en kung bestämmer vem som äger en gård. Många byar nämns för första gången i en urkund.',
 'Många texter finns bara kvar som avskrifter, och ibland har den som skrev av gjort fel. Bläcket kan också ha blivit så svagt att det är svårt att se. Då måste forskaren tyda texten bokstav för bokstav.',
 'För de långa tider då ingen skrev måste forskarna i stället använda föremål. En syl visar att man gjorde hål i läder för att sy det. En bennål kan ha varit avsedd för att sy, eller för att hålla ihop kläderna. På hällristningar från bronsåldern finns bilder av fotsulor. Vad de betydde vet ingen säkert, eftersom det inte finns några skriftliga källor från den tiden.',
 ], [
  ch('q1', 'detail', 'På vilket språk skrev munkarna oftast?', ['Latin', 'Svenska', 'Grekiska', 'Engelska'],
     'Munkarna kunde läsa och skriva, och de skrev oftast på latin.', '{修道士|しゅうどうし}たちはたいていラテン{語|ご}で{書|か}きました。'),
  ch('q2', 'inference', 'Varför använde man en vaxtavla för korta texter?', ['Pergament var dyrt', 'Fjäderpennor fanns inte', 'Bläck var förbjudet', 'Vaxtavlor höll längre'],
     'Pergament var dyrt, så för korta texter som inte skulle sparas använde man en vaxtavla.', '{羊皮紙|ようひし}は{高価|こうか}だったので、{保存|ほぞん}しない{短|みじか}い{文|ぶん}には{蝋板|ろうばん}を{使|つか}いました。'),
  ch('q3', 'usage', 'Vad är en urkund?', ['Ett officiellt brev', 'En bok med sagor', 'En penna av fjäder', 'En nål av ben'],
     'En urkund är något annat: ett officiellt brev där till exempel en kung bestämmer vem som äger en gård.', '{古文書|こもんじょ}とは、たとえば{王|おう}が{農場|のうじょう}の{持|も}ち{主|ぬし}を{決|き}める{公式|こうしき}な{手紙|てがみ}のことです。'),
  tf('q4', 'inference', 'Två avskrifter av samma text kan se olika ut.', True,
     'Många texter finns bara kvar som avskrifter, och ibland har den som skrev av gjort fel.', '{多|おお}くの{文書|ぶんしょ}は{写|うつ}しとしてしか{残|のこ}っておらず、{書|か}き{写|うつ}した{人|ひと}が{間違|まちが}えたこともありました。'),
  tf('q5', 'detail', 'Forskarna vet säkert vad bilderna av fotsulor betydde.', False,
     'Vad de betydde vet ingen säkert, eftersom det inte finns några skriftliga källor från den tiden.', 'その{時代|じだい}の{文字|もじ}{史料|しりょう}がないので、{意味|いみ}ははっきりわかっていません。'),
 ])
conv = ('Ni pratar om hur vi kan veta något om tiden förr.',
 ['Vad kan en gammal text berätta som ett föremål inte kan?', 'Vad kan ett föremål berätta som en text inte kan?', 'Har du sett en gammal handskrift eller en urkund på ett museum?', 'Vilka texter från vår tid tror du att forskare läser om tusen år?'])
fd(356, 'skriftliga-kallor-och-foremal', 'Skriftliga källor och föremål', '{文字|もじ}{史料|しりょう}と{出土品|しゅつどひん}',
   'Lär dig vad man skrev på och med under medeltiden och hur forskare läser gamla texter. Du kan också förklara hur föremål kan berätta om tider då ingen skrev.',
   '{中世|ちゅうせい}に{何|なに}に{何|なに}で{書|か}いていたのか、{研究者|けんきゅうしゃ}が{古|ふる}い{文書|ぶんしょ}をどのように{読|よ}むのかを{学|まな}びます。また、{誰|だれ}も{文字|もじ}を{書|か}かなかった{時代|じだい}について、{物|もの}がどのように{語|かた}ってくれるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'källor'])
