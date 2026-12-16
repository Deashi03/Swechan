import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Varför och hur belägrade man en borg?', [
 'Under medeltiden var det vanligare med belägringar än med stora strider på öppen mark. En angripare som ville erövra ett land måste först ta dess borgar och städer med murar. Så länge försvararna satt kvar bakom murarna kunde de göra motstånd.',
 'Varför var en borg så viktig? Ofta låg den på en strategisk plats: vid ett vadställe, vid en hamn eller där flera handelsvägar möttes. Den som hade borgen kunde bestämma vem som fick resa förbi. I borgen fanns dessutom ofta en skattkammare med silver och pengar från hela området.',
 'Målet var inte alltid att förstöra fienden. Ofta ville angriparen att försvararna skulle underkasta sig och lova att lyda den nya herren. Då fick han herravälde över området utan att förlora för många soldater.',
 'Att storma en mur var farligt. Därför försökte angriparen ofta avskära borgen från omvärlden. Soldaterna ställde sig runt murarna, och fartyg låg utanför hamnen. En sådan blockad stoppade all tillförsel av mat, vatten och vapen.',
 'Inne i borgen började man genast ransonera maten. Varje person fick bara lite bröd om dagen, så att det skulle räcka länge. Angriparen å sin sida hoppades kunna svälta ut försvararna. Men det tog tid. Många belägringar blev utdragna och pågick i flera månader, och ibland tog maten slut för angriparen först.',
 ], [
  ch('q1', 'detail', 'Vad var vanligare under medeltiden än stora strider på öppen mark?', ['Belägringar', 'Sjöstrider', 'Marknader', 'Ridturer'],
     'Under medeltiden var det vanligare med belägringar än med stora strider på öppen mark.', '{中世|ちゅうせい}には、{野戦|やせん}よりも{包囲戦|ほういせん}のほうが{多|おお}かったのです。'),
  ch('q2', 'inference', 'Varför var det viktigt att ha en borg vid ett vadställe?', ['Man kunde bestämma vem som fick resa förbi', 'Där var vattnet varmast', 'Där fanns inga soldater', 'Där bodde kungen alltid'],
     'Den som hade borgen kunde bestämma vem som fick resa förbi.', '{城|しろ}を{持|も}つ{者|もの}は、{誰|だれ}が{通|とお}れるかを{決|き}めることができました。'),
  tf('q3', 'inference', 'En angripare ville ibland vinna utan att förlora många soldater.', True,
     'Då fick han herravälde över området utan att förlora för många soldater.', '{相手|あいて}が{服従|ふくじゅう}すれば、{兵士|へいし}をあまり{失|うしな}わずにその{地域|ちいき}を{支配|しはい}できました。'),
  ch('q4', 'usage', 'Vad gjorde en blockad?', ['Den stoppade all tillförsel till borgen', 'Den byggde nya murar', 'Den gav försvararna mer mat', 'Den öppnade hamnen'],
     'En sådan blockad stoppade all tillförsel av mat, vatten och vapen.', 'そのような{封鎖|ふうさ}によって、{食料|しょくりょう}や{水|みず}、{武器|ぶき}の{補給|ほきゅう}がすべて{止|と}まりました。'),
  tf('q5', 'detail', 'Det gick alltid snabbt att svälta ut en borg.', False,
     'Många belägringar blev utdragna och pågick i flera månader, och ibland tog maten slut för angriparen först.', '{多|おお}くの{包囲戦|ほういせん}は{長引|ながび}いて{何|なん}か{月|げつ}も{続|つづ}き、{攻|せ}める{側|がわ}の{食料|しょくりょう}が{先|さき}になくなることもありました。'),
 ])
conv = ('Ni pratar om varför och hur man belägrade borgar och städer förr.',
 ['Varför tror du att borgar ofta byggdes vid floder och hamnar?', 'Hur skulle det vara att bo i en borg där maten ransonerades?', 'Finns det en gammal borg eller ett gammalt slott nära där du bor? Varför byggdes det där?', 'Vilket är bättre för en angripare: att storma eller att vänta? Varför?'])
fd(338, 'belagringens-mal-och-medel', 'Belägringens mål och medel', '{包囲戦|ほういせん}の{目的|もくてき}と{方法|ほうほう}',
   'Lär dig varför vissa borgar och städer var så viktiga i krig under medeltiden och hur en angripare kunde vinna utan att storma murarna. Du kan också beskriva hur livet blev inne i en borg som var instängd.',
   '{中世|ちゅうせい}の{戦争|せんそう}で、ある{城|しろ}や{町|まち}がなぜそれほど{重要|じゅうよう}だったのか、{攻|せ}める{側|がわ}が{城壁|じょうへき}を{攻|せ}め{落|お}とさずにどのように{勝|か}てたのかを{学|まな}びます。また、{閉|と}じ{込|こ}められた{城|しろ}の{中|なか}の{生活|せいかつ}がどうなったかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'krig'])
