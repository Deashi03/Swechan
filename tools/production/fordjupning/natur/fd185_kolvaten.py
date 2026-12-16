import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.naturgas.1', explanation={'sv': 'Naturgas har bildats av växter och djur för mycket länge sedan, precis som kol och olja. Den består mest av metan. När naturgas brinner blir det koldioxid, men mindre än när man bränner kol. Därför kallas den ibland ett bättre bränsle, fast den ändå ökar växthuseffekten.',
 'ja': '{天然|てんねん}ガスは、{石炭|せきたん}や{石油|せきゆ}と{同|おな}じように、{大昔|おおむかし}の{植物|しょくぶつ}や{動物|どうぶつ}からできました。おもにメタンでできています。{燃|も}やすと{二酸化炭素|にさんかたんそ}が{出|で}ますが、{石炭|せきたん}よりは{少|すく}なくなります。そのため、ましな{燃料|ねんりょう}と{言|い}われることもありますが、それでも{温室効果|おんしつこうか}を{強|つよ}めます。'})
reading = ('Kol och väte', [
 'Ett kolväte är ett ämne vars molekyler bara består av kol och väte. Kol kan binda till fyra andra atomer, och kolatomer kan också binda till varandra. Därför kan de bilda en kolkedja, där atomerna sitter efter varandra som länkar. Det finns mycket många olika kolväten, eftersom kedjorna kan vara korta eller långa.',
 'Längden på kolkedjan bestämmer hur ämnet är vid vanlig temperatur. Metan har bara en kolatom och är en gas. Butan har fyra kolatomer och är också en gas, men under tryck blir det flytande. Butan finns, tillsammans med andra små kolväten, i gasol till grillen. Längre kedjor ger vätskor, och mycket långa kedjor ger fasta ämnen.',
 'De flesta kolväten vi använder kommer från olja och naturgas. De har bildats av små växter och djur som levde i havet för många miljoner år sedan. När de dog sjönk de till botten och hamnade under sand och lera, ungefär som snäckskal som långsamt blir till sten. Under högt tryck och värme blev de till slut olja och gas.',
 'Olja från marken är en blandning av många kolväten. På ett oljeraffinaderi värmer man oljan i höga torn och delar upp den. De korta kolkedjorna blir gas först, och de långa sist. Högst upp i tornet får man gasol, längre ner bensin, sedan fotogen och diesel. Längst ner blir det en tjock, svart rest, och den blandar man med sten till asfalt.',
 'Nästan alla kolväten kan brinna, och därför använder vi dem som bränsle. Men när de brinner bildas koldioxid, som ökar växthuseffekten. Därför försöker många länder i dag använda mindre olja och naturgas.'],
 [ch('q1', 'detail', 'Vad består ett kolväte av?', ['Bara kol och väte', 'Kol, väte och syre', 'Olja och sten', 'Bara kol'],
     'Ett kolväte är ett ämne vars molekyler bara består av kol och väte.', '{炭化水素|たんかすいそ}の{分子|ぶんし}は{炭素|たんそ}と{水素|すいそ}だけでできています。'),
  tf('q2', 'detail', 'Butan är en vätska vid vanlig temperatur.', False,
     'Butan har fyra kolatomer och är också en gas, men under tryck blir det flytande.', 'ブタンはふつうの{温度|おんど}では{気体|きたい}ですが、{圧力|あつりょく}をかけると{液体|えきたい}になります。'),
  ch('q3', 'detail', 'Vad gör man av resten längst ner i tornet?', ['Asfalt', 'Gasol', 'Bensin', 'Fotogen'],
     'Längst ner blir det en tjock, svart rest, och den blandar man med sten till asfalt.', 'いちばん{下|した}に{残|のこ}る{黒|くろ}いものは、{石|いし}とまぜてアスファルトにします。'),
  ch('q4', 'inference', 'Vilket ämne har längst kolkedjor?', ['Asfalt', 'Gasol', 'Butan', 'Metan'],
     'Längre kedjor ger vätskor, och mycket långa kedjor ger fasta ämnen.', 'とても{長|なが}い{炭素鎖|たんそさ}は{固体|こたい}になります。アスファルトはその{例|れい}です。'),
  tf('q5', 'usage', 'Man kan säga att olja och naturgas är kolväten som används som bränsle.', True,
     'Nästan alla kolväten kan brinna, och därför använder vi dem som bränsle.', 'ほとんどの{炭化水素|たんかすいそ}は{燃|も}えるので、{燃料|ねんりょう}として{使|つか}われます。')])
conv = ('Ni pratar om olja, gas och bränslen i vardagen.',
 ['Vilka saker hemma är gjorda av olja?', 'Grillar du med gasol, kol eller el? Varför?',
  'Hur värmer man upp hus i Japan och i Sverige?', 'Tror du att vi kan sluta använda olja och naturgas? När?'])
fd(185, 'kolvaten', 'Kolväten', '{炭化水素|たんかすいそ}',
   'Lär dig förklara vad ett kolväte är, hur längden på kolkedjan påverkar ämnet och hur olja delas upp i olika produkter.',
   '{炭化水素|たんかすいそ}とは{何|なに}か、{炭素鎖|たんそさ}の{長|なが}さが{物質|ぶっしつ}にどう{影響|えいきょう}するか、そして{石油|せきゆ}がどのように{製品|せいひん}に{分|わ}けられるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'organisk kemi'])
