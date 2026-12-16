import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Sveriges klimat och vädrets risker', [
 'Jorden kan delas in i flera klimatzoner. Nära ekvatorn är det varmt året runt, och längst i norr och söder är det kallt. Mellan dem ligger den tempererade zonen. Ett tempererat klimat är varken mycket varmt eller mycket kallt: det är varmt på sommaren och svalt eller kallt på vintern. Det mesta av Europa, Japan och Sverige ligger i den zonen.',
 'Nära havet får man ofta ett havsklimat. Havet blir långsamt varmt och långsamt kallt, och därför blir vintern mild och sommaren sval. I norra Europa kommer västvinden ofta från Atlanten och tar med sig fuktig och mild luft. Golfströmmen gör att vattnet utanför Norge är varmare än man kan tro. Därför är många hamnar i norra Norge isfria hela vintern, fast de ligger långt norr om polcirkeln.',
 'Bergen påverkar också klimatet. När fuktig luft från väster möter fjällen, stiger den, blir kallare och släpper sitt regn på västra sidan. På östra sidan blir det en regnskugga, där det regnar mycket mindre. Det är en av orsakerna till att västra Norge är så blött, medan det är torrare i Sverige.',
 'I andra delar av världen är klimatet aridt. Där faller det mindre regn än det vatten som försvinner genom avdunstning, och det blir öknar och torra slätter.',
 'Även i ett tempererat klimat kan vädret bli farligt. En storm kan ge strömavbrott i flera dagar. Därför råder myndigheterna alla att ha hemberedskap. Man bör ha mat, ficklampa, radio och vatten hemma för minst en vecka. En vattendunk är bra att ha, eftersom vattnet kan sluta komma ur kranen om strömmen går.'],
 [ch('q1', 'detail', 'Hur är vintern i ett havsklimat?', ['Mild', 'Mycket kall', 'Torr och het', 'Lika varm som sommaren'],
     'Havet blir långsamt varmt och långsamt kallt, och därför blir vintern mild och sommaren sval.', '{海|うみ}はゆっくり{温|あたた}まり、ゆっくり{冷|ひ}えるので、{冬|ふゆ}は{穏|おだ}やかで{夏|なつ}は{涼|すず}しくなります。'),
  tf('q2', 'inference', 'Hamnar i norra Norge fryser ofta på vintern.', False,
     'Därför är många hamnar i norra Norge isfria hela vintern, fast de ligger långt norr om polcirkeln.', 'ノルウェー{北部|ほくぶ}の{多|おお}くの{港|みなと}は、{北極圏|ほっきょくけん}にあっても{冬|ふゆ}の{間|あいだ}ずっと{凍|こお}りません。'),
  ch('q3', 'usage', 'Var uppstår en regnskugga?', ['På den sida av berget som vinden inte kommer ifrån', 'Mitt i havet', 'Nära ekvatorn', 'På toppen av berget'],
     'På östra sidan blir det en regnskugga, där det regnar mycket mindre.', '{風|かぜ}が{西|にし}から{来|く}る{場合|ばあい}、{山|やま}の{東側|ひがしがわ}が{雨|あめ}の{少|すく}ない{地域|ちいき}になります。'),
  ch('q4', 'detail', 'Vad gör västvinden i norra Europa?', ['Den tar med sig fuktig och mild luft', 'Den gör vintern kallare', 'Den gör klimatet aridt', 'Den stoppar regnet'],
     'I norra Europa kommer västvinden ofta från Atlanten och tar med sig fuktig och mild luft.', '{北|きた}ヨーロッパでは、{西風|にしかぜ}が{大西洋|たいせいよう}から{湿|しめ}った{穏|おだ}やかな{空気|くうき}を{運|はこ}んできます。'),
  tf('q5', 'detail', 'Myndigheterna råder alla att ha vatten och mat hemma för minst en vecka.', True,
     'Man bör ha mat, ficklampa, radio och vatten hemma för minst en vecka.', '{食|た}べ{物|もの}、{懐中電灯|かいちゅうでんとう}、ラジオ、{水|みず}を{少|すく}なくとも1{週間分|しゅうかんぶん}、{家|いえ}に{用意|ようい}しておくべきです。')])
conv = ('Ni pratar om klimatet där ni bor och om hur man förbereder sig för dåligt väder.',
 ['Vilken klimatzon ligger din hemstad i?', 'Hur är klimatet på olika sidor av bergen i Japan?',
  'Vad har du hemma om strömmen skulle gå i flera dagar?', 'Vilket klimat skulle du helst vilja bo i? Varför?'])
fd(483, 'klimatzoner-och-hemberedskap', 'Klimatzoner och hemberedskap', '{気候帯|きこうたい}と{家庭|かてい}の{防災|ぼうさい}',
   'Lär dig förklara hur hav, vindar och berg ger olika klimat, och vad man bör ha hemma för att klara sig när vädret blir farligt.',
   '{海|うみ}や{風|かぜ}や{山|やま}によって{気候|きこう}がどう{変|か}わるか、また{天気|てんき}が{危険|きけん}になったときのために{家|いえ}に{何|なに}を{用意|ようい}しておくべきかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['klimat', 'geografi'])
