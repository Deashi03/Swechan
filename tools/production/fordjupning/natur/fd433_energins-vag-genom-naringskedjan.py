import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tertiärkonsument.1', examples=[
 {'sv': 'Gäddan är en tertiärkonsument i sjön.', 'ja': 'カワカマスは{湖|みずうみ}の{三次消費者|さんじしょうひしゃ}です。'},
 {'sv': 'En rovfågel som äter en blåmes som har ätit insekter är en tertiärkonsument.', 'ja': '{昆虫|こんちゅう}を{食|た}べたアオガラを{食|た}べる{猛禽|もうきん}は、{三次消費者|さんじしょうひしゃ}です。'}])
reading = ('Från solljus till rovfågel', [
 'Nästan all energi i naturen kommer från solen. Växterna fångar ljusenergi med sina gröna blad och gör om den till kemisk energi i socker. Det kallas fotosyntes. För att kunna göra socker behöver bladet också koldioxid. Den kommer in genom klyvöppningarna, mycket små öppningar som mest sitter på bladens undersida.',
 'Skogen binder koldioxid när träden växer. Kolet från luften blir en del av blad, stammar och rötter. Därför säger man att skogar kan minska klimatförändringarna.',
 'Djur och människor får sin energi från maten. Energirik mat, som nötter och ost, ger kroppen mycket energi. Kroppen förbränner energin i cellerna med hjälp av syre, och då bildas koldioxid och vatten. Om man springer mycket fort hinner kroppen inte få fram tillräckligt med syre. Då arbetar musklerna anaerobt en kort stund, alltså utan syre, och det bildas mjölksyra.',
 'Energin går vidare genom näringskedjan. I en svensk sjö äter små djur alger, mörten äter de små djuren, och gäddan äter mörten. Gäddan är då en tertiärkonsument, den tredje konsumenten i kedjan. Högst upp kan en fiskgjuse dyka ner och fånga gäddan med klorna.',
 'På varje nivå används det mesta av energin till att leva, röra sig och hålla värmen. Bara ungefär en tiondel går vidare till nästa nivå. Man brukar visa det med en energipyramid, som är bred längst ner och smal högst upp. Därför finns det massor av alger i sjön men bara några få fiskgjusar.'],
 [ch('q1', 'detail', 'Var kommer koldioxiden in i bladet?', ['Genom klyvöppningarna', 'Genom rötterna', 'Genom stammen', 'Genom blommorna'],
     'Den kommer in genom klyvöppningarna, mycket små öppningar som mest sitter på bladens undersida.', '{二酸化炭素|にさんかたんそ}は{気孔|きこう}から{葉|は}に{入|はい}ります。'),
  tf('q2', 'detail', 'När man springer mycket fort kan musklerna arbeta utan syre en kort stund.', True,
     'Då arbetar musklerna anaerobt en kort stund, alltså utan syre, och det bildas mjölksyra.', 'とても{速|はや}く{走|はし}ると、{筋肉|きんにく}はしばらく{酸素|さんそ}なしで{働|はたら}き、{乳酸|にゅうさん}ができます。'),
  ch('q3', 'usage', 'Vilken plats har gäddan i näringskedjan i texten?', ['Tertiärkonsument', 'Producent', 'Primärkonsument', 'Nedbrytare'],
     'Gäddan är då en tertiärkonsument, den tredje konsumenten i kedjan.', 'カワカマスは{食物連鎖|しょくもつれんさ}の{三番目|さんばんめ}の{消費者|しょうひしゃ}、つまり{三次消費者|さんじしょうひしゃ}です。'),
  ch('q4', 'detail', 'Hur stor del av energin går vidare till nästa nivå?', ['Ungefär en tiondel', 'Ungefär hälften', 'Nästan allt', 'Ingenting'],
     'Bara ungefär en tiondel går vidare till nästa nivå.', '{次|つぎ}の{段階|だんかい}に{伝|つた}わるエネルギーは、{約|やく}10{分|ぶん}の1だけです。'),
  tf('q5', 'inference', 'Det finns fler fiskgjusar än alger i en sjö.', False,
     'Därför finns det massor av alger i sjön men bara några få fiskgjusar.', 'エネルギーが{上|うえ}の{段階|だんかい}ほど{少|すく}なくなるので、ミサゴは{藻|も}よりずっと{少|すく}ないです。')])
conv = ('Ni pratar om energi i naturen och i kroppen.',
 ['Vilken energirik mat äter du när du behöver mycket energi?', 'Har du sett en fiskgjuse eller en annan rovfågel fånga fisk?',
  'Vilka djur finns högst upp i näringskedjan i Japans hav och sjöar?', 'Tycker du att man ska plantera mer skog för att binda koldioxid? Varför?'])
fd(433, 'energins-vag-genom-naringskedjan', 'Energins väg genom näringskedjan', '{食物連鎖|しょくもつれんさ}をめぐるエネルギー',
   'Lär dig förklara hur energin från solen fångas av växter, används av kroppen och går vidare från nivå till nivå i en näringskedja.',
   '{太陽|たいよう}のエネルギーが{植物|しょくぶつ}にとらえられ、{体|からだ}で{使|つか}われ、{食物連鎖|しょくもつれんさ}の{段階|だんかい}から{段階|だんかい}へと{伝|つた}わっていくしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
