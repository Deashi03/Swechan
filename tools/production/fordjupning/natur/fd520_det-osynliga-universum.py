import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Det vi inte kan se', [
 'Mycket av det som finns i rymden syns inte med blotta ögat. På natthimlen kan en hel galax se ut som en liten ljusfläck. Därför tar astronomerna ofta en långtidsexponering. Kameran tar in ljus under flera minuter eller timmar, och då syns detaljer som annars är för svaga. På sådana bilder kan man till exempel se en mörk nebulosa, ett moln av stoft som stoppar ljuset bakom sig. En känd mörk nebulosa i Orion har formen av ett huvud på en häst.',
 'Ljuset från en stjärna eller en galax rör sig som en ljusvåg. Om källan rör sig bort från oss, blir vågorna längre och ljuset lite rödare. Om den kommer närmare, blir vågorna kortare. Det kallas blåförskjutning. Andromedagalaxen visar blåförskjutning, eftersom den är på väg mot oss.',
 'Nästan alla andra galaxer rör sig bort från oss. Det visar att universum expanderar. Om man ritar universums historia på en tidslinje, börjar den med big bang för ungefär 13,8 miljarder år sedan. Länge trodde man att expansionen borde gå allt långsammare. Men mätningar visar att den i stället går snabbare och snabbare. Det som orsakar det kallas mörk energi, och ingen vet ännu vad det är.',
 'Det finns också något som kallas mörk materia. Den varken sänder ut eller stoppar ljus, men den drar i allt runt omkring med sin tyngdkraft. Galaxerna snurrar så fort att de skulle slitas sönder om bara den synliga materian höll ihop dem.',
 'Ett sätt att se var den mörka materian finns är en gravitationslins. En mycket stor massa, till exempel en galaxhop, böjer ljuset från galaxer som ligger bakom den, ungefär som en lins av glas. Av hur mycket ljuset böjs kan forskarna räkna ut hur mycket massa det finns, även den som inte syns.'],
 [ch('q1', 'detail', 'Varför tar astronomerna en långtidsexponering?', ['För att se detaljer som annars är för svaga', 'För att göra bilden blåare', 'För att stoppa ljuset från stjärnorna', 'För att mäta hur fort galaxer rör sig'],
     'Kameran tar in ljus under flera minuter eller timmar, och då syns detaljer som annars är för svaga.', 'カメラが{何分|なんぷん}も{何時間|なんじかん}も{光|ひかり}を{取|と}り{込|こ}むので、ふだんは{弱|よわ}すぎて{見|み}えない{細部|さいぶ}が{見|み}えます。'),
  tf('q2', 'detail', 'Andromedagalaxen rör sig bort från oss.', False,
     'Andromedagalaxen visar blåförskjutning, eftersom den är på väg mot oss.', 'アンドロメダ{銀河|ぎんが}はこちらに{向|む}かっているので、{青方偏移|せいほうへんい}を{示|しめ}します。'),
  ch('q3', 'usage', 'Vad kallas det som gör att universum expanderar snabbare och snabbare?', ['Mörk energi', 'Mörk materia', 'En mörk nebulosa', 'En gravitationslins'],
     'Det som orsakar det kallas mörk energi, och ingen vet ännu vad det är.', 'それを{引|ひ}き{起|お}こしているものはダークエネルギーと{呼|よ}ばれ、まだ{正体|しょうたい}はわかっていません。'),
  tf('q4', 'inference', 'Utan mörk materia skulle galaxerna inte kunna snurra så fort som de gör.', True,
     'Galaxerna snurrar så fort att de skulle slitas sönder om bara den synliga materian höll ihop dem.', '{見|み}える{物質|ぶっしつ}だけで{支|ささ}えていたら、{銀河|ぎんが}は{速|はや}く{回|まわ}りすぎてばらばらになってしまいます。'),
  ch('q5', 'inference', 'Vad kan forskarna räkna ut med hjälp av en gravitationslins?', ['Hur mycket massa det finns, även osynlig massa', 'Hur gammalt universum är', 'Hur varm en stjärna är', 'Hur långt det är till månen'],
     'Av hur mycket ljuset böjs kan forskarna räkna ut hur mycket massa det finns, även den som inte syns.', '{光|ひかり}がどれだけ{曲|ま}がるかから、{見|み}えないものも{含|ふく}めてどれだけの{質量|しつりょう}があるかを{計算|けいさん}できます。')])
conv = ('Ni pratar om det som forskarna ännu inte förstår om universum.',
 ['Vad tror du att mörk materia och mörk energi kan vara?', 'Har du tagit en bild av natthimlen? Hur blev den?',
  'Är det viktigt att forska om saker som vi inte kan se? Varför?', 'Vilka frågor om universum tycker du är mest spännande?'])
fd(520, 'det-osynliga-universum', 'Det osynliga universum', '{目|め}に{見|み}えない{宇宙|うちゅう}',
   'Lär dig förklara hur astronomer ser det som är svagt eller osynligt i rymden, och vad mörk materia och mörk energi betyder för vår bild av universum.',
   '{天文学者|てんもんがくしゃ}が{宇宙|うちゅう}の{弱|よわ}いものや{見|み}えないものをどのように{観測|かんそく}するか、ダークマターとダークエネルギーが{宇宙|うちゅう}の{理解|りかい}にとって{何|なに}を{意味|いみ}するかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'universum'])
