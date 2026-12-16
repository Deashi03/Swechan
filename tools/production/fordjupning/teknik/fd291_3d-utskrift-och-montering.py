import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.3D-utskrift.1', usageNote={'sv': 'Ordet används både om själva arbetet med att skriva ut och om föremålet som man har skrivit ut.',
 'ja': 'この{言葉|ことば}は、{印刷|いんさつ}する{作業|さぎょう}そのものにも、{印刷|いんさつ}してできた{物|もの}にも{使|つか}います。'})
fix('s.skräddarsy.1', explanation={'sv': 'Ordet kommer från ordet för en person som syr kläder efter kundens mått. I dag används skräddarsy om allt som anpassas för en viss person: kläder, kurser, resor och lösningar på arbetet. Det är vanligt i formen skräddarsydd. Skillnaden mot anpassa är att skräddarsy betyder att man gör något nytt från början för just den personen.',
 'ja': 'この{言葉|ことば}は、お{客|きゃく}さんの{寸法|すんぽう}に{合|あ}わせて{服|ふく}を{縫|ぬ}う{人|ひと}（{仕立|した}て{屋|や}）を{表|あらわ}す{言葉|ことば}から{来|き}ています。{今|いま}は{服|ふく}だけでなく、{講座|こうざ}、{旅行|りょこう}、{仕事|しごと}の{解決策|かいけつさく}など、{特定|とくてい}の{人|ひと}に{合|あ}わせたもの{全般|ぜんぱん}に{使|つか}います。「skräddarsydd（オーダーメイドの）」の{形|かたち}でよく{使|つか}います。「anpassa（{合|あ}わせる）」との{違|ちが}いは、その{人|ひと}のためにはじめから{新|あたら}しく{作|つく}るという{点|てん}です。'})
fix('s.sätta-ihop.1', defSv='Göra en hel sak av flera delar, till exempel en möbel eller en maskin.',
 defJa='いくつかの{部分|ぶぶん}から、{家具|かぐ}や{機械|きかい}などのひとつのものを{作|つく}る。',
 examples=[
 {'sv': 'Vi satte ihop den nya sängen på en timme.', 'ja': '{新|あたら}しいベッドを1{時間|じかん}で{組|く}み{立|た}てました。'},
 {'sv': 'Barnen sätter ihop en modell av ett flygplan.', 'ja': '{子|こ}どもたちは{飛行機|ひこうき}の{模型|もけい}を{組|く}み{立|た}てています。'}])
reading = ('Att bygga upp och sätta ihop', [
 'Det finns två sätt att ge material en form. Man kan ta bort material från ett större stycke, som när man fräser eller svarvar. Eller så kan man lägga till material, lager för lager. Det kallas additiv tillverkning, och den mest kända metoden är 3D-utskrift.',
 'En 3D-skrivare bygger föremålet på en byggplatta. Skrivaren smälter en tråd av plast och lägger ut den som en tunn sträng, ett lager i taget. En 3D-utskrift av en liten figur kan ta flera timmar. Skrivaren kan inte lägga plast på tomma luften, och därför bygger den stödmaterial under delar som sticker ut. Efteråt bryter man bort stödet.',
 'Det stora värdet med 3D-utskrift är att man kan skräddarsy saker. Ett sjukhus kan till exempel skriva ut ett handtag som passar exakt för en viss patients hand. Man behöver ingen dyr form, så det lönar sig även om man bara vill ha en enda sak.',
 'De flesta produkter består ändå av många delar som måste sättas ihop. Montering är ofta det sista steget i en fabrik. I bilfabriker rör sig bilarna på ett löpande band, och vid varje plats gör en person eller en robot en liten del av arbetet.',
 'Ibland gör kunden själv monteringen. Många möbler säljs i platta paket, som är lätta att få in i bilen och billiga att transportera. Hemma får man sätta ihop möbeln efter en ritning. Den som inte vill det kan ofta betala lite mer och få möbeln färdigmonterad.'],
 [ch('q1', 'detail', 'Vad är additiv tillverkning?', ['Att lägga till material lager för lager', 'Att ta bort material från ett stort stycke', 'Att sätta ihop möbler', 'Att packa möbler i platta paket'],
     'Eller så kan man lägga till material, lager för lager.', 'あるいは、{材料|ざいりょう}を{一層|いっそう}ずつ{加|くわ}えていくこともできます。'),
  tf('q2', 'detail', 'Stödmaterialet blir en del av den färdiga figuren.', False,
     'Efteråt bryter man bort stödet.', '{後|あと}でサポート{材|ざい}を{折|お}って{取|と}り{除|のぞ}きます。'),
  ch('q3', 'usage', 'Var byggs föremålet upp i en 3D-skrivare?', ['På byggplattan', 'På det löpande bandet', 'I ett platt paket', 'I stödmaterialet'],
     'En 3D-skrivare bygger föremålet på en byggplatta.', '3Dプリンターは、ビルドプレートの{上|うえ}に{物|もの}を{作|つく}っていきます。'),
  ch('q4', 'inference', 'Varför passar 3D-utskrift för ett handtag till en viss patient?', ['Man kan skräddarsy det utan en dyr form', 'Det går snabbare än montering', 'Det kräver ett löpande band', 'Det kommer i ett platt paket'],
     'Man behöver ingen dyr form, så det lönar sig även om man bara vill ha en enda sak.', '{高|たか}い{型|かた}が{要|い}らないので、{一|ひと}つだけ{欲|ほ}しい{場合|ばあい}でも{割|わり}に{合|あ}います。'),
  tf('q5', 'inference', 'Möbler i platta paket är ofta billigare att transportera.', True,
     'Många möbler säljs i platta paket, som är lätta att få in i bilen och billiga att transportera.', '{多|おお}くの{家具|かぐ}はフラットパックで{売|う}られていて、{車|くるま}に{積|つ}みやすく、{運|はこ}ぶのも{安|やす}いです。')])
conv = ('Ni pratar om att tillverka och sätta ihop saker.',
 ['Har du satt ihop en möbel från ett platt paket? Hur gick det?', 'Vad skulle du vilja skriva ut med en 3D-skrivare?',
  'Skulle du betala mer för att få en möbel färdigmonterad?', 'Vilka saker tycker du borde skräddarsys för varje person?'])
fd(291, '3d-utskrift-och-montering', '3D-utskrift och montering', '3Dプリントと{組|く}み{立|た}て',
   'Lär dig förklara hur en 3D-skrivare bygger föremål och hur produkter sätts ihop i fabriken och hemma.',
   '3Dプリンターがどのように{物|もの}を{作|つく}るか、そして{製品|せいひん}が{工場|こうじょう}や{家|いえ}でどのように{組|く}み{立|た}てられるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'industri'])
