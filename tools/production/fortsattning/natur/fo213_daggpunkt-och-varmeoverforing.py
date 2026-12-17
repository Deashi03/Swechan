import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.daggpunkt.1', defSv='Den temperatur där luften blir mättad när den blir kallare, så att det bildas små droppar av vatten.',
 defJa='{空気|くうき}が{冷|ひ}えて{飽和|ほうわ}し、{小|ちい}さな{水滴|すいてき}ができる{温度|おんど}。',
 examples=[
 {'sv': 'I kväll sjunker temperaturen under daggpunkten.', 'ja': '{今夜|こんや}は{気温|きおん}が{露点|ろてん}より{下|さ}がります。'},
 {'sv': 'När temperaturen når daggpunkten, blir gräset vått.', 'ja': '{気温|きおん}が{露点|ろてん}に{達|たっ}すると、{草|くさ}がぬれます。'}],
 explanation={'sv': 'Daggpunkten är den temperatur där luften blir mättad om den blir kallare. Om det är 20 grader i luften och daggpunkten är 12 grader, måste luften bli åtta grader kallare innan det bildas dimma eller små droppar på gräset. Ju högre daggpunkten är, desto mer vattenånga finns det i luften. En hög daggpunkt på sommaren gör att det känns tungt och fuktigt.',
  'ja': '「daggpunkt」は、{空気|くうき}が{冷|ひ}えたときに{飽和|ほうわ}する{温度|おんど}です。{気温|きおん}が20{度|ど}で{露点|ろてん}が12{度|ど}なら、{空気|くうき}が8{度|ど}{冷|ひ}えると、{霧|きり}や{草|くさ}の{上|うえ}の{小|ちい}さな{水滴|すいてき}ができます。{露点|ろてん}が{高|たか}いほど、{空気|くうき}の{中|なか}の{水蒸気|すいじょうき}は{多|おお}くなります。{夏|なつ}に{露点|ろてん}が{高|たか}いと、{蒸|む}し{暑|あつ}く{感|かん}じます。'})
fix('s.avfuktare.1', defSv='En maskin som tar bort vatten från luften i ett rum, så att luften blir torrare.',
 defJa='{部屋|へや}の{空気|くうき}から{水分|すいぶん}を{取|と}りのぞいて、{空気|くうき}を{乾燥|かんそう}させる{機械|きかい}。')
reading = ('Varm och kall luft', [
 'Luften inomhus innehåller vattenånga, till exempel från duschen och från matlagningen. Hur mycket vattenånga luften kan hålla beror på temperaturen: varm luft kan hålla mer än kall luft. Man mäter luftfuktigheten med en hygrometer.',
 'Om fuktig luft svalnar, blir den till slut mättad. Den temperaturen kallas daggpunkten. Under daggpunkten kondenserar vattenångan till små droppar. Det är därför det ligger dagg på gräset efter en kall natt, och därför blir glasögonen vita av imma när man kommer in från kylan.',
 'I en källare är luften ofta kall och fuktig. Där kan man ställa en avfuktare, en maskin som tar bort vatten från luften. Annars kan väggar och saker bli skadade.',
 'Värme flyttar sig alltid från det varma till det kalla. Det kallas värmeöverföring, och det finns tre sätt. Vid ledning går värmen genom ett ämne, till exempel när en sked av metall blir varm i en kopp te. Vid konvektion flyttas värmen av luft eller vatten som rör sig: varm luft stiger, och kall luft sjunker. Det tredje sättet är när värmen kommer som ljus, till exempel från solen.',
 'Solen är jordens viktigaste värmekälla. I ett hus vill man inte att värmen ska försvinna ut på vintern. Därför isolerar man väggar och tak, så att värmen stannar inne. Ett varmt plagg av ull eller dun isolerar på samma sätt mot kylan.'],
 [ch('q1', 'detail', 'Vad mäter man luftfuktigheten med?', ['En hygrometer', 'En barometer', 'En avfuktare', 'En värmekälla'],
     'Man mäter luftfuktigheten med en hygrometer.', '{湿度|しつど}は{湿度計|しつどけい}で{測|はか}ります。'),
  ch('q2', 'usage', 'Vad är daggpunkten?', ['Den temperatur där luften blir mättad', 'Den varmaste temperaturen på en dag', 'Den temperatur där vatten kokar', 'Den temperatur där is smälter'],
     'Om fuktig luft svalnar, blir den till slut mättad.', '{湿|しめ}った{空気|くうき}が{冷|ひ}えて{飽和|ほうわ}する{温度|おんど}を{露点|ろてん}と{言|い}います。'),
  tf('q3', 'detail', 'Värme flyttar sig av sig själv från det kalla till det varma.', False,
     'Värme flyttar sig alltid från det varma till det kalla.', '{熱|ねつ}はいつも{温|あたた}かいほうから{冷|つめ}たいほうへ{移|うつ}ります。'),
  ch('q4', 'inference', 'Varför är det ofta varmast uppe vid taket i ett rum?', ['Varm luft stiger genom konvektion', 'Taket är en värmekälla', 'Väggarna är isolerade', 'Det finns dagg på golvet'],
     'Vid konvektion flyttas värmen av luft eller vatten som rör sig: varm luft stiger, och kall luft sjunker.', '{対流|たいりゅう}で{暖|あたた}かい{空気|くうき}が{上|うえ}に{上|あ}がるからです。'),
  tf('q5', 'detail', 'Man isolerar väggar så att värmen stannar inne.', True,
     'Därför isolerar man väggar och tak, så att värmen stannar inne.', '{熱|ねつ}が{外|そと}に{逃|に}げないように、{壁|かべ}や{屋根|やね}を{断熱|だんねつ}します。')])
conv = ('Ni pratar om värme och fukt hemma under olika årstider.',
 ['Hur håller ni värmen i huset eller lägenheten på vintern?', 'Har dina glasögon eller fönster fått imma? När?',
  'Är luften fuktigare i Japan eller i Sverige, tycker du?', 'Vilka kläder isolerar bäst mot kylan, enligt dig?'])
fo(213, 'daggpunkt-och-varmeoverforing', 'Daggpunkt och värmeöverföring', '{露点|ろてん}と{熱|ねつ}の{移動|いどう}',
   'Lär dig förklara varför det blir droppar på kalla ytor och hur värme flyttar sig mellan varma och kalla saker.',
   'なぜ{冷|つめ}たい{表面|ひょうめん}に{水滴|すいてき}がつくのか、そして{熱|ねつ}が{温|あたた}かいものと{冷|つめ}たいものの{間|あいだ}をどう{移動|いどう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'meteorologi', 'värme'])
