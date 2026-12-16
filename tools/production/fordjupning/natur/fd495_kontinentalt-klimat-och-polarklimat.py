import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kalla klimat i norr och söder', [
 'Långt från havet blir klimatet kontinentalt. Marken blir snabbt varm på sommaren och snabbt kall på vintern, eftersom det inte finns något hav som jämnar ut temperaturen. Därför är sommaren varm men kort och vintern sträng. Skillnaden mellan sommar och vinter kan vara över sextio grader.',
 'Den kallaste platsen på norra halvklotet, köldpolen, ligger i östra Sibirien. Där har man mätt nästan minus sjuttio grader. Sveriges köldrekord är minus 52,6 grader och mättes i Lappland 1966. Världens köldrekord, nästan minus nittio grader, mättes på Antarktis.',
 'I det kontinentala klimatet i norr växer tajgan, världens största skog. Den går som ett brett band genom Sibirien, Skandinavien och Kanada. De flesta träd är barrträd, eftersom växtsäsongen är kort och barren kan sitta kvar hela vintern. Längre söderut, där sommaren är längre, växer också lövfällande träd som tappar sina löv på hösten.',
 'Längst i norr och söder ligger polarområdena. Där är det polarklimat: inte ens den varmaste månaden har en medeltemperatur över tio grader. Det växer inga träd, och på Antarktis ligger nästan all mark under tjock is. Djur som lever där, som isbjörnen i Arktis, har anpassat sig till den polara kylan.',
 'På vintern fryser stora delar av havet runt Nordpolen och Sydpolen, och det bildas havsis. Under de senaste trettio åren har det blivit mycket mindre havsis i Arktis på sommaren, eftersom klimatet där blir varmare snabbare än på resten av jorden.'],
 [ch('q1', 'inference', 'Varför blir vintern sträng i ett kontinentalt klimat?', ['Det finns inget hav som jämnar ut temperaturen', 'Det regnar mycket', 'Solen syns aldrig', 'Det ligger nära ekvatorn'],
     'Marken blir snabbt varm på sommaren och snabbt kall på vintern, eftersom det inte finns något hav som jämnar ut temperaturen.', '{気温|きおん}をならす{海|うみ}がないので、{陸地|りくち}は{夏|なつ}にすぐ{暖|あたた}まり、{冬|ふゆ}にすぐ{冷|ひ}えます。'),
  ch('q2', 'detail', 'Var ligger köldpolen på norra halvklotet?', ['I östra Sibirien', 'I Lappland', 'På Antarktis', 'I Kanada'],
     'Den kallaste platsen på norra halvklotet, köldpolen, ligger i östra Sibirien.', '{北半球|きたはんきゅう}でもっとも{寒|さむ}い{場所|ばしょ}、{寒極|かんきょく}は{東|ひがし}シベリアにあります。'),
  ch('q3', 'usage', 'Varför är de flesta träden i tajgan barrträd?', ['Växtsäsongen är kort', 'Det finns mycket havsis', 'Det är för varmt', 'Det regnar för lite'],
     'De flesta träd är barrträd, eftersom växtsäsongen är kort och barren kan sitta kvar hela vintern.', '{生育期間|せいいくきかん}が{短|みじか}く、{針葉|しんよう}は{冬|ふゆ}の{間|あいだ}も{枝|えだ}についていられるからです。'),
  tf('q4', 'detail', 'I ett polarklimat är medeltemperaturen under tio grader även i den varmaste månaden.', True,
     'Där är det polarklimat: inte ens den varmaste månaden har en medeltemperatur över tio grader.', '{寒帯気候|かんたいきこう}では、もっとも{暖|あたた}かい{月|つき}でも{平均気温|へいきんきおん}が10{度|ど}を{超|こ}えません。'),
  tf('q5', 'detail', 'Det har blivit mer havsis i Arktis på sommaren.', False,
     'Under de senaste trettio åren har det blivit mycket mindre havsis i Arktis på sommaren, eftersom klimatet där blir varmare snabbare än på resten av jorden.', 'この30{年|ねん}で、{夏|なつ}の{北極|ほっきょく}の{海氷|かいひょう}はずっと{少|すく}なくなりました。')])
conv = ('Ni pratar om kyla, vinter och klimatet långt i norr.',
 ['Vilken är den kallaste temperatur du har upplevt?', 'Skulle du vilja bo i ett land med stränga vintrar?',
  'Vilka delar av Japan har det kallaste klimatet?', 'Vad tror du händer med djuren i Arktis när havsisen blir mindre?'])
fd(495, 'kontinentalt-klimat-och-polarklimat', 'Kontinentalt klimat och polarklimat', '{大陸性気候|たいりくせいきこう}と{寒帯気候|かんたいきこう}',
   'Lär dig förklara varför klimatet blir extremt långt från havet och nära polerna, och hur växter och djur klarar sig där.',
   '{海|うみ}から{遠|とお}い{場所|ばしょ}や{極|きょく}に{近|ちか}い{場所|ばしょ}で{気候|きこう}が{厳|きび}しくなる{理由|りゆう}と、そこで{植物|しょくぶつ}や{動物|どうぶつ}がどう{生|い}きているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['klimat', 'geografi'])
