import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Första dagen på kontoret', [
 'Det är Kenjis första dag på ett kontor i Göteborg. – God morgon! säger han när han kommer in. – Hejsan! svarar en kvinna vid dörren. En ung kille vid fönstret säger bara: – Tjena!',
 'Chefen Maria kommer fram och skakar hand med honom. Kenji vill först buga, men han kommer ihåg att man inte gör så i Sverige. – Hur mår du? frågar Maria. – Bara bra, tack. Själv då? svarar Kenji.',
 'Maria presenterar Kenji för gruppen. Sedan får han presentera sig. – Jag heter Kenji Sato och jag kommer från Osaka. – Trevligt att träffas! säger alla. – Detsamma! svarar Kenji och ler.',
 'En kollega frågar hur man ska säga hans namn. Kenji säger det långsamt två gånger. Kollegan heter Anna. Hon har bott i Japan ett år, så hon bugar lite och säger ”god morgon” på japanska.',
 'På eftermiddagen kommer killen från fönstret och frågar: – Hur är läget? På kvällen skriver Kenji ner alla nya hälsningsfraser i sin bok. Han tycker att det finns många sätt att säga hej på svenska.'],
 [ch('q1', 'detail', 'Vad säger den unga killen vid fönstret på morgonen?', ['Tjena', 'God morgon', 'Detsamma', 'Själv då'],
     'En ung kille vid fönstret säger bara: – Tjena!', '{窓|まど}のそばの{若|わか}い{男|おとこ}の{人|ひと}は「tjena（よう）」とだけ{言|い}います。'),
  tf('q2', 'detail', 'Kenji bugar för Maria.', False,
     'Kenji vill först buga, men han kommer ihåg att man inte gör så i Sverige.', 'ケンジは{最初|さいしょ}おじぎをしようとしますが、スウェーデンではそうしないことを{思|おも}い{出|だ}します。'),
  ch('q3', 'usage', 'Varför säger Kenji ”Själv då?” till Maria?', ['Han vill ställa samma fråga tillbaka', 'Han förstod inte frågan', 'Han vill säga hej då', 'Han vill veta hennes namn'],
     '– Bara bra, tack. Själv då? svarar Kenji.', '「Själv då?（そちらは？）」で、{同|おな}じ{質問|しつもん}をマリアに{返|かえ}しています。'),
  ch('q4', 'inference', 'Varför bugar Anna lite för Kenji?', ['Hon har bott i Japan', 'Hon är chef', 'Hon har ont i ryggen', 'Hon är trött'],
     'Hon har bott i Japan ett år, så hon bugar lite och säger ”god morgon” på japanska.', 'アンナは{日本|にほん}に1{年|ねん}{住|す}んでいたので、{少|すこ}しおじぎをして{日本語|にほんご}で「おはよう」と{言|い}います。'),
  tf('q5', 'inference', 'Kenji vill lära sig mer om hur svenskar hälsar.', True,
     'På kvällen skriver Kenji ner alla nya hälsningsfraser i sin bok.', '{夜|よる}、ケンジは{新|あたら}しい{挨拶|あいさつ}の{言葉|ことば}をすべてノートに{書|か}き{留|と}めます。')])
conv = ('Ni träffas för första gången och presenterar er för varandra.',
 ['Hur hälsar man i ditt land?', 'Skakar du hand, bugar du eller kramas du?', 'Vem säger du tjena till, och vem säger du god morgon till?',
  'Vilka svenska hälsningsfraser tycker du om?'])
vd(3, 'halsa-och-presentera-sig', 'Hälsa och presentera sig', '{挨拶|あいさつ}と{自己紹介|じこしょうかい}',
   'Lär dig hälsa på olika sätt, fråga hur någon mår och presentera dig när du träffar nya människor.',
   'いろいろなあいさつのしかた、{相手|あいて}の{調子|ちょうし}のたずね{方|かた}、{初|はじ}めて{会|あ}う{人|ひと}への{自己紹介|じこしょうかい}ができるようになります。',
   'A2', reading, conv, tags=['samtal', 'kommunikation', 'hälsa'])
