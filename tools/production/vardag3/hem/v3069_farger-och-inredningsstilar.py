import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Vilken stil?', [
 'Aiko och Erik ska göra om inredningen hemma. De har olika smak.',
 'Erik gillar skandinavisk inredningsstil: vita väggar, ljust trä och enfärgade möbler i grått och vitt. Aiko tycker också om det, men hon vill ha lite mer färg.',
 '– Många i Japan har det minimalistiskt hemma, säger hon. Men jag tycker om färg. Hon vill tapetsera sovrummet med en mönstrad tapet med blommor.',
 'Till köket vill Erik ha en lantlig stil med gamla möbler i trä. På en loppis hittar de ett gammalt köksbord. Men det är vingligt, så Erik måste laga ett ben först.',
 'Till vardagsrummet köper de ett nytt matbord. Det är utdragbart, så att åtta personer får plats när de har gäster.',
 'Till slut blir det en blandning av stilar. – Det viktigaste är att det känns som vårt hem, säger Erik.'],
 [ch('q1', 'detail', 'Vilken inredningsstil gillar Erik?', ['Skandinavisk', 'Japansk', 'Lantlig överallt', 'Minimalistisk'],
     'Erik gillar skandinavisk inredningsstil: vita väggar, ljust trä och enfärgade möbler i grått och vitt.', 'エリックは{北欧|ほくおう}のインテリアスタイルが{好|す}きです。'),
  ch('q2', 'detail', 'Hur vill Aiko göra i sovrummet?', ['Tapetsera med en mönstrad tapet', 'Måla det vitt', 'Ha det minimalistiskt', 'Ställa matbordet där'],
     'Hon vill tapetsera sovrummet med en mönstrad tapet med blommor.', 'アイコは{寝室|しんしつ}に{花柄|はながら}の{壁紙|かべがみ}を{貼|は}りたいと{思|おも}っています。'),
  tf('q3', 'detail', 'Köksbordet från loppisen står stadigt.', False,
     'Men det är vingligt, så Erik måste laga ett ben först.', 'のみの{市|いち}で{買|か}ったテーブルはぐらぐらするので、エリックが{脚|あし}を{直|なお}します。'),
  ch('q4', 'usage', 'Varför är det bra att matbordet är utdragbart?', ['Man kan göra det längre när det kommer gäster.', 'Det har bara en färg.', 'Det är gammalt och lantligt.', 'Det står inte stadigt.'],
     'Det är utdragbart, så att åtta personer får plats när de har gäster.', '{伸長式|しんちょうしき}のテーブルは、お{客|きゃく}さんが{来|く}たときに{長|なが}くできます。'),
  tf('q5', 'inference', 'Aiko och Erik väljer bara en stil i hela hemmet.', False,
     'Till slut blir det en blandning av stilar.', '{結局|けっきょく}、いろいろなスタイルを{組|く}み{合|あ}わせることになりました。')])
conv = ('Ni pratar om färger och inredning: vilken stil du gillar, skandinavisk och japansk inredning, och vilka färger du har hemma.',
 ['Vilken inredningsstil gillar du?', 'Varför tror du att skandinavisk stil är populär i Japan?', 'Vilka färger har du på väggarna hemma?', 'Tycker du om mönstrade eller enfärgade saker?'])
v3(69, 'farger-och-inredningsstilar', 'Färger och inredningsstilar', '{色|いろ}とインテリアスタイル',
   'Lär dig beskriva färger, mönster, möbler och olika sätt att inreda, och säga vilken stil du tycker om.',
   '{色|いろ}や{柄|がら}、{家具|かぐ}、いろいろなインテリアの{形|かたち}を{説明|せつめい}し、どんなスタイルが{好|す}きかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['hemmet'])
