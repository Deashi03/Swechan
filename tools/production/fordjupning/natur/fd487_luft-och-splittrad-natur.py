import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Smutsig luft och natur i bitar', [
 'Människor påverkar miljön på många sätt. Två av de största problemen är att vi förorenar luften och att vi delar naturen i små bitar. Båda problemen går att se i och runt städerna.',
 'Luftkvaliteten i svenska städer har blivit bättre de senaste femtio åren, men den är fortfarande inte bra överallt. Den största föroreningen kommer från trafiken. Bilarnas avgaser innehåller farliga gaser och små partiklar. Den som låter bilen köra på tomgång släpper ut avgaser i onödan, och i många städer är det förbjudet att stå på tomgång i mer än en minut.',
 'På våren kommer ett annat problem: vägdamm. Under vintern nöter dubbdäcken på asfalten, och när gatorna torkar, virvlar dammet upp. De små partiklarna går djupt ner i lungorna. På vintern kan också vedeldning ge dålig luft i områden med många villor, särskilt när det är kallt och vindstilla.',
 'Naturen runt städerna har blivit fragmenterad. Vägar, järnvägar, åkrar och hus delar skogarna och ängarna i små öar. Ett djur som lever i en liten skog kan ha svårt att hitta mat och en partner. Därför försöker man bygga spridningskorridorer, alltså band av natur som binder ihop områdena. Det kan vara en rad med träd eller en bro av gräs över en motorväg.',
 'Ibland kan man också återinföra arter som har försvunnit. Bävern var helt borta från Sverige, men den återinfördes på 1920-talet med djur från Norge. Nu finns det över hundratusen bävrar. Bävern dämmer upp bäckar med grenar och skapar nya våtmarker där många andra arter kan leva.'],
 [ch('q1', 'detail', 'Var kommer den största föroreningen i städerna ifrån?', ['Från trafiken', 'Från vedeldning', 'Från fabrikerna', 'Från bävrarna'],
     'Den största föroreningen kommer från trafiken.', '{最大|さいだい}の{汚染|おせん}は{交通|こうつう}から{来|き}ます。'),
  tf('q2', 'detail', 'Vägdamm är ett problem på våren.', True,
     'På våren kommer ett annat problem: vägdamm.', '{春|はる}には{道路|どうろ}の{粉塵|ふんじん}という{別|べつ}の{問題|もんだい}があります。'),
  ch('q3', 'usage', 'Vad är en spridningskorridor?', ['Ett band av natur som binder ihop områden', 'En väg genom skogen', 'En gata utan bilar', 'En damm som bävern bygger'],
     'Därför försöker man bygga spridningskorridorer, alltså band av natur som binder ihop områdena.', 'そこで、{自然|しぜん}の{地域|ちいき}どうしをつなぐ{帯|おび}のような{自然|しぜん}、つまり{生態|せいたい}{回廊|かいろう}をつくろうとしています。'),
  ch('q4', 'inference', 'Varför är det svårt för djur att leva i en fragmenterad natur?', ['De har svårt att hitta mat och en partner', 'Luften är för ren', 'Det finns för många bävrar', 'Det är för mycket vatten'],
     'Ett djur som lever i en liten skog kan ha svårt att hitta mat och en partner.', '{小|ちい}さな{森|もり}にすむ{動物|どうぶつ}は、えさや{相手|あいて}を{見|み}つけるのが{難|むずか}しくなります。'),
  tf('q5', 'detail', 'Bävern har alltid funnits kvar i Sverige.', False,
     'Bävern var helt borta från Sverige, men den återinfördes på 1920-talet med djur från Norge.', 'ビーバーはスウェーデンから{完全|かんぜん}にいなくなりましたが、1920{年代|ねんだい}にノルウェーの{個体|こたい}で{再導入|さいどうにゅう}されました。')])
conv = ('Ni pratar om luften i staden och om naturen runt den.',
 ['Hur är luftkvaliteten där du bor?', 'Tycker du att det borde vara förbjudet att köra på tomgång överallt?',
  'Har du sett en bro för djur över en motorväg?', 'Vilken art skulle du vilja återinföra i Japan eller i Sverige?'])
fd(487, 'luft-och-splittrad-natur', 'Luftföroreningar och splittrad natur', '{大気汚染|たいきおせん}と{分断|ぶんだん}された{自然|しぜん}',
   'Lär dig förklara vad som gör luften i städerna sämre, varför djur får svårt när naturen delas i bitar och hur man kan hjälpa dem.',
   '{都市|とし}の{空気|くうき}が{悪|わる}くなる{原因|げんいん}と、{自然|しぜん}が{分断|ぶんだん}されると{動物|どうぶつ}がなぜ{困|こま}るのか、そしてどう{助|たす}けられるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['miljö', 'naturvård'])
