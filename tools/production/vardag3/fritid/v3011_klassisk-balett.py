import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ballerina.1', usageNote={'sv': 'I vardagen säger man ballerina om alla kvinnor som dansar balett. Inom baletten betyder det en dansare som dansar de största rollerna. Ballerinaskor är också platta damskor.',
    'ja': 'ふだんはバレエを{踊|おど}る{女性|じょせい}をすべて「ballerina」と{呼|よ}びますが、バレエ{界|かい}では{主役|しゅやく}を{踊|おど}るダンサーを{指|さ}します。「ballerinaskor」は、かかとのない{平|たい}らな{婦人靴|ふじんぐつ}のことでもあります。'})
fix('s.balettstång.1', defSv='En stång på väggen i ett rum för dans, som dansarna håller i när de värmer upp.')

reading = ('Vuxenbalett på tisdagar', [
 'Naoko är fyrtiotvå år och har alltid älskat dans. Som barn i Osaka ville hon gå på balettskola, men det fanns inte tid eller pengar. Nu bor hon i Stockholm, och i höstas såg hon en affisch om vuxenbalett på studieförbundet.',
 'Den första tisdagen var hon nervös. I rummet fanns en stor spegel och en lång balettstång längs väggen. Läraren, en före detta ballerina, sa: ”Ingen här ska bli proffs. Vi dansar för att det är roligt.”',
 'Lektionen börjar alltid vid stången. Först ställer de sig i första position med hälarna ihop och tårna utåt. Sedan gör de pliéer: de böjer knäna långsamt och håller ryggen rak. ”Tänk på ryggen och halsen!” säger läraren.',
 'Mitt i rummet övar de små språng och en enkel piruett. Naoko snurrar för fort och tappar balansen, men alla skrattar och försöker igen. Hon märker att hon blir lite mjukare i kroppen för varje vecka. Balett kräver disciplin, men det är också ett sätt att glömma jobbet.',
 'I december gick hela gruppen och såg en klassisk julbalett i Stockholm. Ballerinorna i vita tutuer dansade på tåspetsskor, så lätt och vackert att det såg enkelt ut. ”Nu vet jag hur svårt det är”, viskade Naoko. Kungliga Baletten i Stockholm började redan 1773 och är en av de äldsta i världen.',
 ], [
  ch('q1', 'detail', 'Var hittade Naoko kursen i vuxenbalett?', ['På en affisch på studieförbundet', 'På en teater', 'I en tidning i Osaka', 'Genom en kollega på jobbet'],
     '… i höstas såg hon en affisch om vuxenbalett på studieförbundet.', '{学習|がくしゅう}サークルのポスターで{見|み}つけました。'),
  ch('q2', 'detail', 'Hur står man i första position?', ['Med hälarna ihop och tårna utåt', 'På ett ben med armarna uppåt', 'Med knäna böjda och ryggen framåt', 'På tårna med fötterna isär'],
     'Först ställer de sig i första position med hälarna ihop och tårna utåt.', 'かかとをつけて、つま{先|さき}を{外|そと}に{向|む}けて{立|た}ちます。'),
  ch('q3', 'usage', 'Vad gör man när man gör en plié?', ['Man böjer knäna långsamt med rak rygg', 'Man snurrar runt på ett ben', 'Man står på tårna', 'Man hoppar högt'],
     'Sedan gör de pliéer: de böjer knäna långsamt och håller ryggen rak.', 'プリエでは、{背中|せなか}をまっすぐにしたまま、ゆっくり{膝|ひざ}を{曲|ま}げます。'),
  tf('q4', 'detail', 'Naoko klarar piruetten perfekt första gången.', False,
     'Naoko snurrar för fort och tappar balansen …', '{回|まわ}るのが{速|はや}すぎて、バランスを{崩|くず}しました。'),
  tf('q5', 'inference', 'Efter kursen förstår Naoko bättre hur mycket arbete det ligger bakom en balett.', True,
     '”Nu vet jag hur svårt det är”, viskade Naoko.', '{自分|じぶん}で{習|なら}ったので、どれほど{難|むずか}しいかがわかりました。'),
 ])
conv = ('Ni pratar om balett och om att börja dansa som vuxen.',
 ['Har du sett en balett? Vilken, och var?', 'Skulle du vilja prova balett? Varför eller varför inte?', 'Vad tror du är svårast i balett: hållningen, piruetterna eller disciplinen?', 'Finns det en dans i Japan som kräver lika mycket övning?'])
v3(11, 'klassisk-balett', 'Klassisk balett', 'クラシックバレエ',
   'Lär dig tala om klassisk balett: vad dansarna har på sig, vad som händer på en lektion vid stången och hur balettens grundsteg går till.',
   'クラシックバレエについて、ダンサーが{身|み}につけるもの、バーでのレッスンの{様子|ようす}、バレエの{基本|きほん}のステップを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['dans', 'kultur', 'fritid'],
   factSources=[{'text': 'Baletten vid Kungliga Operan i Stockholm grundades 1773.', 'source': 'Kungliga Operan, operan.se (Kungliga Balettens historia); Nationalencyklopedin', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
