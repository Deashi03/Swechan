import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ringarna runt staden', [
 'När en stor armé skulle belägra en stad räckte det inte att ställa upp soldaterna runt murarna. På natten kunde fiskare och bönder smuggla in mat till staden. Därför byggde angriparna ofta en hel befästning runt staden, så att ingen kunde ta sig in eller ut.',
 'Först grävde soldaterna en djup vallgrav. Jorden från graven använde de till en hög jordvall. På vallen satte de ofta en palissad av pålar. De grävde också löpgravar, där de kunde gå nära muren utan att synas.',
 'Denna inre ring, som vände mot staden, kallas kontravallation. Den gjorde det svårt för dem i staden att göra utfall. Men angriparna hade också en fiende i ryggen: en annan armé kunde komma utifrån för att rädda staden.',
 'Därför byggde man ibland en andra ring längre ut, en cirkumvallation, som vände utåt. Nu hade armén ett kringvärn åt alla håll. Den kunde förskansa sig mellan sina två försvarslinjer och slåss åt båda hållen. På viktiga punkter byggde de små skansar.',
 'En känd ledare från Rom byggde en gång sådana två ringar runt en stad. Hans vallar gick runt hela staden. Den som var inne kunde inte komma ut, och den som kom utifrån kunde inte komma in. Det var ett mycket stort arbete, men det hjälpte honom att vinna kriget.',
 ], [
  ch('q1', 'detail', 'Vad gjorde soldaterna med jorden från den djupa graven?', ['De byggde en hög jordvall', 'De körde bort den', 'De sålde den', 'De fyllde igen graven'],
     'Jorden från graven använde de till en hög jordvall.', '{溝|みぞ}から{出|で}た{土|つち}で{高|たか}い{土塁|どるい}を{作|つく}りました。'),
  ch('q2', 'usage', 'Vad är en kontravallation?', ['Den inre ringen som vänder mot staden', 'En port i muren', 'Ett torn på muren', 'En bro över graven'],
     'Denna inre ring, som vände mot staden, kallas kontravallation.', '{町|まち}のほうを{向|む}いた{内側|うちがわ}の{輪|わ}のことです。'),
  ch('q3', 'inference', 'Varför byggde man ibland en cirkumvallation som vände utåt?', ['För att stoppa en armé som kom för att rädda staden', 'För att få mer plats', 'För att visa sin makt', 'För att fiska i graven'],
     'Men angriparna hade också en fiende i ryggen: en annan armé kunde komma utifrån för att rädda staden.', '{町|まち}を{助|たす}けるために、{別|べつ}の{軍|ぐん}が{外|そと}から{来|く}るかもしれなかったからです。'),
  tf('q4', 'inference', 'En ring runt staden gjorde det svårare att smuggla in mat.', True,
     'Därför byggde angriparna ofta en hel befästning runt staden, så att ingen kunde ta sig in eller ut.', '{攻|せ}める{側|がわ}は、{誰|だれ}も{出入|でい}りできないように、{町|まち}の{周|まわ}りに{防御施設|ぼうぎょしせつ}を{作|つく}りました。'),
  tf('q5', 'detail', 'Att bygga två ringar runt en stad var ett litet och enkelt arbete.', False,
     'Det var ett mycket stort arbete, men det hjälpte honom att vinna kriget.', 'それはとても{大|おお}きな{仕事|しごと}でしたが、{戦争|せんそう}に{勝|か}つ{助|たす}けになりました。'),
 ])
conv = ('Ni pratar om hur mycket arbete det var att belägra en stad.',
 ['Varför tror du att det var viktigt att skydda sig åt båda hållen?', 'Vad behövde soldaterna för att gräva och bygga alla vallar?', 'Är det bättre att anfalla snabbt eller att bygga lugnt och vänta? Varför?', 'Finns det gamla vallar eller skansar kvar nära dig? Har du sett någon?'])
fd(353, 'kontravallationslinjer-och-kringvarn', 'Kontravallationslinjer och kringvärn', '{対城線|たいじょうせん}と{環状防御|かんじょうぼうぎょ}',
   'Lär dig hur angriparna byggde vallar, gravar och skansar runt en stad, både mot staden och mot hjälp som kom utifrån.',
   '{攻|せ}める{側|がわ}が、{町|まち}に{向|む}けても{外|そと}からの{援軍|えんぐん}に{向|む}けても、{町|まち}の{周|まわ}りに{土塁|どるい}や{溝|みぞ}、{砦|とりで}をどのように{作|つく}ったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'krig', 'belägring'])
