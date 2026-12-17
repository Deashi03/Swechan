import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.knep.1', explanation={'sv': 'Ett knep är ofta något litet och enkelt som gör en svår sak lättare. Man kan ha ett knep för att komma ihåg namn eller för att lära sig nya ord snabbt.',
                             'ja': '「knep」は、{難|むずか}しいことを{楽|らく}にする、{小|ちい}さくて{簡単|かんたん}なやり{方|かた}のことが{多|おお}いです。{名前|なまえ}を{覚|おぼ}えるこつや、{新|あたら}しい{単語|たんご}を{早|はや}く{覚|おぼ}えるこつなどがあります。'})
fix('s.association.2', examples=[{'sv': 'Hon är med i en association för lärare i hela världen.',
                                   'ja': '{彼女|かのじょ}は{世界中|せかいじゅう}の{教師|きょうし}のための{協会|きょうかい}に{入|はい}っています。'}])
# rim är ett ljudmönster, ingen process: definitionen börjar inte längre med ”När” (K10 räknade det som processord)
fix('s.rim.1', defSv='Samma ljud i slutet av två ord, till exempel i sol och stol.')
fix('s.minnesregel.1', synonyms=[{'senseId': 's.erinran.1', 'relation': 'related'}], usageNote={
 'sv': 'En minnesregel är ett knep för att komma ihåg något bestämt, till exempel en ordning eller en regel. Ett knep kan vara vilket bra sätt som helst att göra något lättare.',
 'ja': 'minnesregel は、{順番|じゅんばん}や{決|き}まりなど、{決|き}まったことを{覚|おぼ}えるための{工夫|くふう}です。knep は、{何|なに}かを{楽|らく}にするためのどんなよい{方法|ほうほう}でもかまいません。'})
reading = ('Att minnas med rim och bilder', [
 'Allt som vi lär oss hamnar inte i långtidsminnet. Det mesta glömmer vi efter en kort tid. Men det finns många knep som gör det lättare att minnas. De flesta bygger på samma idé: man ska koppla ihop det nya med något som man redan kan.',
 'Ett vanligt knep är en minnesregel. Man tar begynnelsebokstaven i varje ord som man ska komma ihåg och gör en ny mening av dem. Meningen kan vara konstig, men det gör inget. En konstig mening är ofta lättare att minnas än en vanlig.',
 'Barn lär sig ofta saker med en ramsa, till exempel veckodagarna. En ramsa har rytm, och ofta finns det också rim i den. När två rader slutar med samma ljud, som sol och stol, vet man nästan vad som kommer sedan. Därför kan många vuxna fortfarande ramsor från skolan.',
 'Ett annat knep är att associera. Man tänker på något som man redan känner till när man ser det nya ordet. En stark association kan vara en lukt, en färg eller ett minne. Ju starkare associationen är, desto lättare är det att hitta ordet igen.',
 'Många minns bäst med bilder. Då kan man visualisera det som man ska lära sig. Ali vill komma ihåg tio ord till ett prov. Han går vägen hem i tankarna och lägger ett ord på varje ställe: vid dörren, på bordet, under lampan. På provet går han samma väg igen och hittar orden ett efter ett.'],
 [ch('q1', 'detail', 'Vad gör man med begynnelsebokstäverna i en minnesregel?', ['Man gör en ny mening av dem', 'Man skriver dem med stor bokstav', 'Man säger dem högt många gånger', 'Man tar bort dem'],
     'Man tar begynnelsebokstaven i varje ord som man ska komma ihåg och gör en ny mening av dem.', '{覚|おぼ}えたい{言葉|ことば}の{頭文字|かしらもじ}を{取|と}って、{新|あたら}しい{文|ぶん}を{作|つく}ります。'),
  tf('q2', 'detail', 'En ramsa har ofta både rytm och rim.', True,
     'En ramsa har rytm, och ofta finns det också rim i den.', '{唱|とな}え{言葉|ことば}にはリズムがあり、{韻|いん}もよくあります。'),
  ch('q3', 'usage', 'Vilka två ord är ett rim?', ['Sol och stol', 'Sol och dag', 'Stol och bord', 'Bok och bord'],
     'När två rader slutar med samma ljud, som sol och stol, vet man nästan vad som kommer sedan.', 'sol と stol は{同|おな}じ{音|おと}で{終|お}わるので、{韻|いん}を{踏|ふ}んでいます。'),
  tf('q4', 'inference', 'Ali lägger orden på ställen som han redan känner väl.', True,
     'Han går vägen hem i tankarna och lägger ett ord på varje ställe: vid dörren, på bordet, under lampan.', 'アリは{家|いえ}までのよく{知|し}っている{道|みち}を{思|おも}い{描|えが}き、そこに{単語|たんご}を{置|お}いていきます。'),
  ch('q5', 'inference', 'Varför kan en konstig mening vara bra som minnesregel?', ['Den är lättare att minnas', 'Den är kortare', 'Den har fler ord', 'Den är lättare att skriva'],
     'En konstig mening är ofta lättare att minnas än en vanlig.', '{変|へん}な{文|ぶん}のほうが、ふつうの{文|ぶん}より{覚|おぼ}えやすいことが{多|おお}いからです。')])
conv = ('Ni pratar om knep som hjälper er att komma ihåg saker.',
 ['Vilka ramsor eller sånger lärde du dig som barn för att komma ihåg något?', 'Har du en egen minnesregel? Hur fungerar den?',
  'Vilka svenska ord associerar du med något japanskt ord?', 'Brukar du visualisera saker när du ska lära dig något? Ge ett exempel.'])
gk(126, 'rim-ramsor-och-inre-bilder', 'Rim, ramsor och inre bilder', '{韻|いん}、{唱|とな}え{言葉|ことば}、{頭|あたま}の{中|なか}のイメージ',
   'Lär dig beskriva olika knep som hjälper minnet och förklara varför de gör det lättare att komma ihåg nya ord.',
   '{記憶|きおく}を{助|たす}けるいろいろなこつを{説明|せつめい}し、なぜそれで{新|あたら}しい{言葉|ことば}が{覚|おぼ}えやすくなるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['utbildning', 'studieteknik', 'minne'])
