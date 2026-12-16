import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från bronssvärd till katapult', [
 'Människor har tillverkat vapen i många tusen år. På stenåldern gjorde man spjutspetsar av flinta eller ben. På bronsåldern, som i Norden började omkring 1700 före vår tideräkning, lärde man sig att gjuta vapen av metall. En spjutspets av brons hade ett hål i botten, så att man kunde sätta den på ett skaft av trä.',
 'Av brons gjorde man också dolkar och svärd. Den långa, platta delen av ett svärd kallas klinga, och den vassa kanten kallas egg. Ett svärd kunde ha egg på en sida eller på båda. Med ett svärd kunde en krigare hugga på längre avstånd än med en kort dolk. Om man använde vapnet mycket blev eggen slö, och då måste den slipas igen.',
 'Under medeltiden handlade många krig om borgar. Angriparna kunde storma en borg: många soldater sprang fram samtidigt och försökte klättra upp på murarna. Försvararna sköt pilar och kastade stenar på dem. Angriparna byggde också katapulter av trä, som kastade stora stenar mot murarna.',
 'En borg med tjocka murar kunde se ointaglig ut. Men det fanns ett vapen som var svårare att stå emot än alla andra: svält. Om ingen mat kom in, måste försvararna till slut ge upp, hur starka murarna än var.',
 'Vapnen har förändrats mycket sedan bronsåldern. Men frågan är densamma: hur skyddar man sig, och hur länge kan man hålla ut?',
 ], [
  ch('q1', 'detail', 'Varför hade en spjutspets av brons ett hål i botten?', ['För att man skulle kunna sätta den på ett skaft', 'För att den skulle bli lättare', 'För att man skulle kunna hänga den på väggen', 'För att den skulle bli vassare'],
     'En spjutspets av brons hade ett hål i botten, så att man kunde sätta den på ett skaft av trä.', '{青銅|せいどう}の{穂先|ほさき}は{底|そこ}に{穴|あな}があり、{木|き}の{柄|え}に{取|と}り{付|つ}けることができました。'),
  ch('q2', 'usage', 'Vad kallas den vassa kanten på ett svärd?', ['Egg', 'Klinga', 'Dolk', 'Skaft'],
     'Den långa, platta delen av ett svärd kallas klinga, och den vassa kanten kallas egg.', '{剣|けん}の{長|なが}くて{平|たい}らな{部分|ぶぶん}は「klinga」、{鋭|するど}い{縁|ふち}は「egg」と{呼|よ}ばれます。'),
  tf('q3', 'detail', 'Katapulterna var gjorda av sten.', False,
     'Angriparna byggde också katapulter av trä, som kastade stora stenar mot murarna.', '{攻|せ}める{側|がわ}は{木|き}で{投石機|とうせきき}を{作|つく}り、{大|おお}きな{石|いし}を{城壁|じょうへき}に{向|む}けて{投|な}げました。'),
  ch('q4', 'inference', 'Vad menar texten med att svält var ett vapen?', ['Utan mat måste försvararna till slut ge upp', 'Soldaterna kastade mat på fienden', 'Angriparna åt upp försvararnas mat', 'Svält gjorde murarna svagare'],
     'Om ingen mat kom in, måste försvararna till slut ge upp, hur starka murarna än var.', '{食料|しょくりょう}が{入|はい}ってこなければ、{城壁|じょうへき}がどんなに{強|つよ}くても、{守|まも}る{側|がわ}は{最後|さいご}には{降参|こうさん}するしかありませんでした。'),
  tf('q5', 'inference', 'Ett svärd var bättre än en dolk om man ville slåss på avstånd.', True,
     'Med ett svärd kunde en krigare hugga på längre avstånd än med en kort dolk.', '{剣|けん}なら、{短|みじか}い{短剣|たんけん}よりも{離|はな}れたところから{斬|き}りつけることができました。'),
 ])
conv = ('Ni pratar om vapen, borgar och krig i historien på ett lugnt och sakligt sätt.',
 ['Har du sett gamla vapen på ett museum? Vad minns du av dem?', 'Varför tror du att metall var så viktigt för människor förr?',
  'Vad vet du om japanska svärd och hur de tillverkades?', 'Vad tror du var svårast för försvararna i en borg?'])
fd(120, 'vapen-stormning-och-svalt', 'Vapen, stormning och svält', '{武器|ぶき}、{突撃|とつげき}、そして{飢|う}え',
   'Lär dig beskriva hur gamla vapen var byggda och användes, och förklara hur man försökte ta en borg med kraft eller genom att vänta ut försvararna.',
   '{昔|むかし}の{武器|ぶき}がどのように{作|つく}られ、{使|つか}われたかを{説明|せつめい}し、{力|ちから}ずくで、あるいは{守|まも}る{側|がわ}が{弱|よわ}るのを{待|ま}って、どのように{城|しろ}を{奪|うば}おうとしたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'vapen', 'medeltiden'])
