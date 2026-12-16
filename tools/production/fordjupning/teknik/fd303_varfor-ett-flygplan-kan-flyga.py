import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vingprofil.1', explanation={'sv': 'Vingprofilen ser man bara om man tittar på vingen från sidan, som om man hade skurit av den. Formen gör att luften strömmar fortare över vingen och att trycket där blir lägre än under vingen, och det skapar lyftkraft. Ett långsamt segelflygplan och ett snabbt passagerarplan har olika vingprofiler.',
 'ja': '「vingprofil」は、{翼|つばさ}を{切|き}ったと{考|かんが}えて{横|よこ}から{見|み}たときにだけ{見|み}える{形|かたち}です。この{形|かたち}のおかげで、{空気|くうき}は{翼|つばさ}の{上|うえ}を{速|はや}く{流|なが}れ、{上側|うわがわ}の{圧力|あつりょく}が{下側|したがわ}より{低|ひく}くなります。それが{揚力|ようりょく}を{生|う}みます。ゆっくり{飛|と}ぶグライダーと{速|はや}い{旅客機|りょかくき}では{翼型|よくがた}が{違|ちが}います。'})
reading = ('Varför kan ett flygplan flyga?', [
 'I en hangar vid flygplatsen står ett litet plan som ska kontrolleras. Sara är flygtekniker och har en ny praktikant, Hiro. Han undrar hur något så tungt kan hålla sig uppe i luften.',
 'Sara visar honom en ritning av vingen sedd från sidan. Vingprofilen är rund fram, tunn bak och mer böjd på ovansidan. När luften strömmar förbi går den fortare över vingen, och där uppstår ett undertryck. Trycket under vingen är högre, och skillnaden blir en lyftkraft som trycker vingen uppåt. Resten av planet är strömlinjeformat, så att luftmotståndet blir så litet som möjligt.',
 'Lyftkraften beror också på anfallsvinkeln, alltså hur mycket vingen lutar mot luften. Om piloten höjer nosen lite, ökar lyftkraften. Men det finns en gräns. Blir vinkeln för stor slutar luften att följa vingens ovansida, och planet råkar ut för en överstegring. Då försvinner nästan all lyftkraft, och piloten måste sänka nosen direkt.',
 'Sedan pekar Sara på de rörliga delarna. Längst bak, nära flygkroppen, sitter klaffarna. Vid start och landning fälls de ut, så att planet kan flyga långsamt utan att sjunka. Längre ut på vingarna sitter skevrodren. De rör sig åt olika håll på de två vingarna och får planet att luta och svänga.',
 'Till sist får Hiro hjälpa till att kontrollera att alla delar rör sig fritt. Ett fel här kan bli farligt, och därför skriver Sara upp varje kontroll i planets journal.'],
 [ch('q1', 'detail', 'Var uppstår undertrycket?', ['Ovanför vingen', 'Under vingen', 'I flygkroppen', 'Bakom klaffarna'],
     'När luften strömmar förbi går den fortare över vingen, och där uppstår ett undertryck.', '{空気|くうき}が{流|なが}れるとき、{翼|つばさ}の{上|うえ}では{速|はや}くなり、そこに{負圧|ふあつ}が{生|う}まれます。'),
  tf('q2', 'detail', 'Skevrodren går åt samma håll på båda vingarna.', False,
     'De rör sig åt olika håll på de två vingarna och får planet att luta och svänga.', '{補助翼|ほじょよく}は{左右|さゆう}の{翼|つばさ}で{反対|はんたい}の{方向|ほうこう}に{動|うご}き、{飛行機|ひこうき}を{傾|かたむ}けて{曲|ま}がらせます。'),
  ch('q3', 'usage', 'Vad kallas det när vingen plötsligt förlorar sin lyftkraft?', ['Överstegring', 'Anfallsvinkel', 'Undertryck', 'Vingprofil'],
     'Blir vinkeln för stor slutar luften att följa vingens ovansida, och planet råkar ut för en överstegring.', '{角度|かくど}が{大|おお}きくなりすぎると、{空気|くうき}が{翼|つばさ}の{上面|じょうめん}に{沿|そ}わなくなり、{飛行機|ひこうき}は{失速|しっそく}します。'),
  ch('q4', 'inference', 'Varför fäller piloten ut klaffarna vid landning?', ['Planet flyger långsamt och behöver mer lyftkraft', 'Planet ska svänga snabbare', 'Luftmotståndet ska bli mindre', 'Motorerna behöver mer luft'],
     'Vid start och landning fälls de ut, så att planet kan flyga långsamt utan att sjunka.', '{離着陸|りちゃくりく}のときにはフラップを{出|だ}して、{飛行機|ひこうき}が{高度|こうど}を{下|さ}げずにゆっくり{飛|と}べるようにします。'),
  tf('q5', 'inference', 'En lite större anfallsvinkel kan ge planet mer lyftkraft.', True,
     'Om piloten höjer nosen lite, ökar lyftkraften.', 'パイロットが{機首|きしゅ}を{少|すこ}し{上|あ}げると、{揚力|ようりょく}が{大|おお}きくなります。')])
conv = ('Ni sitter bredvid varandra på ett flygplan som snart ska landa, och du ser klaffarna glida ut.',
 ['Vet du varför vingen ändrar form just nu?', 'Är du nervös när du flyger, eller tycker du om det?',
  'Har du någon gång funderat på hur ett flygplan kan hålla sig i luften?', 'Skulle du vilja lära dig att flyga ett litet plan?'])
fd(303, 'varfor-ett-flygplan-kan-flyga', 'Varför kan ett flygplan flyga?', '{飛行機|ひこうき}はなぜ{飛|と}べるのか',
   'Lär dig förklara hur vingens form ger lyftkraft och hur piloten styr planet med vingens rörliga delar.',
   '{翼|つばさ}の{形|かたち}がどのように{揚力|ようりょく}を{生|う}むか、そしてパイロットが{翼|つばさ}の{動|うご}く{部分|ぶぶん}で{飛行機|ひこうき}をどう{操縦|そうじゅう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'transport'])
