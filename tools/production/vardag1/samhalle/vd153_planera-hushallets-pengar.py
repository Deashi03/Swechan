import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.hushållsbudget.1', examples=[{'sv': 'Vi skriver in allt vi betalar i vår hushållsbudget.', 'ja': '{私|わたし}たちは{払|はら}うものをすべて{家計|かけい}の{予算|よさん}に{書|か}き{込|こ}みます。'}])
fix('s.budgetera.1', examples=[
    {'sv': 'Vi har budgeterat 4 000 kronor för mat i månaden.', 'ja': '{私|わたし}たちは{食費|しょくひ}の{予算|よさん}を{月|つき}4,000クローナにしています。'},
    {'sv': 'Har ni budgeterat för presenterna till jul?', 'ja': 'クリスマスプレゼントの{予算|よさん}は{立|た}てましたか。'}])
fix('s.oförutsedd.1', explanation={
    'sv': 'Oförutsedd betyder att något händer utan att man har vetat om det i förväg, så att man inte har kunnat planera för det. Man talar ofta om oförutsedda utgifter, till exempel när något går sönder eller när man blir sjuk. Därför är det bra att ha lite pengar sparade.',
    'ja': '「oförutsedd」は、{前|まえ}もってわからないまま{何|なに}かが{起|お}こり、それに{備|そな}えることができなかったことを{表|あらわ}します。{何|なに}かが{壊|こわ}れたときや{病気|びょうき}になったときの「oförutsedda utgifter（{予期|よき}しない{出費|しゅっぴ}）」という{表現|ひょうげん}がよく{使|つか}われます。だから{少|すこ}し{貯金|ちょきん}があると{安心|あんしん}です。'})
fix('s.spräcka-budgeten.1', examples=[
    {'sv': 'Presenterna till jul spräckte budgeten.', 'ja': 'クリスマスプレゼントで{予算|よさん}をオーバーしました。'},
    {'sv': 'Vi får inte spräcka budgeten den här månaden.', 'ja': '{今月|こんげつ}は{予算|よさん}をオーバーしてはいけません。'}])
fix('s.dra-ner-på.1', usageNote={'sv': 'Man drar ofta ner på saker som är bra i små mängder men dåliga i stora, till exempel kaffe, socker och alkohol.',
    'ja': '{少|すこ}しならよくても、たくさんだと{体|からだ}に{悪|わる}いもの、たとえばコーヒー・{砂糖|さとう}・アルコールを「dra ner på」することがよくあります。'})
reading = ('Elsa och Ali gör en plan', [
 'Elsa och Ali har bott tillsammans i ett år. Varje månad tar pengarna slut innan lönen kommer. En söndag sätter de sig vid köksbordet för att göra en hushållsbudget. – Vi måste veta vart pengarna tar vägen, säger Elsa.',
 'Först skriver de hur mycket de får in. Sedan skriver de allt de betalar: hyran, el, mobilen och bussen. De budgeterar 5 000 kronor för mat i månaden. – Vi äter ute ganska ofta, säger Ali. Det kostar mycket.',
 'Förra månaden gick bilen sönder. Det var en oförutsedd utgift som spräckte budgeten. – Vi borde ha lite pengar sparade för sådant, säger Elsa. De bestämmer att en del av sparandet alltid ska ligga kvar på ett eget konto.',
 'Ali vill köpa en ny soffa, men Elsa vill resa till Gotland i sommar. De räknar på båda sakerna. Resan är viktigare för dem, så den blir deras sparmål. Soffan får vänta.',
 'För att spara ihop till resan ska de dra ner på restauranger och laga mer mat hemma. Ali skriver upp budgeten på kylskåpet. – Nu ser vi den varje dag, säger han.'],
 [ch('q1', 'detail', 'Varför gör Elsa och Ali en budget?', ['Pengarna tar slut innan lönen kommer', 'De ska köpa en ny bil', 'De ska flytta', 'Banken har bett dem om det'],
     'Varje månad tar pengarna slut innan lönen kommer.', '{毎月|まいつき}、{給料日|きゅうりょうび}の{前|まえ}にお{金|かね}がなくなってしまうからです。'),
  ch('q2', 'detail', 'Hur mycket budgeterar de för mat?', ['5 000 kronor i månaden', '2 000 kronor i månaden', '5 000 kronor i veckan', '10 000 kronor i månaden'],
     'De budgeterar 5 000 kronor för mat i månaden.', '{食費|しょくひ}の{予算|よさん}は{月|つき}5,000クローナです。'),
  tf('q3', 'usage', 'Elsa och Ali visste i förväg att bilen skulle gå sönder.', False,
     'Det var en oförutsedd utgift som spräckte budgeten.', '「oförutsedd」は{予想|よそう}していなかったという{意味|いみ}です。'),
  ch('q4', 'inference', 'Varför blir resan till Gotland deras sparmål?', ['Den är viktigare för dem än soffan', 'Den är billigare än soffan', 'Ali vill inte ha en soffa', 'De har redan pengar till resan'],
     'Resan är viktigare för dem, så den blir deras sparmål.', '{二人|ふたり}にとってソファより{旅行|りょこう}のほうが{大事|だいじ}だからです。'),
  ch('q5', 'usage', 'Hur ska de spara ihop till resan?', ['Äta ute mindre och laga mat hemma', 'Sälja bilen', 'Arbeta mer', 'Sluta åka buss'],
     'För att spara ihop till resan ska de dra ner på restauranger och laga mer mat hemma.', 'レストランに{行|い}く{回数|かいすう}を{減|へ}らして、{家|いえ}で{料理|りょうり}をします。')])
conv = ('Du och en vän pratar om pengar och om att spara.',
 ['Gör du en budget? Hur gör du den?', 'Vad är lätt och svårt att dra ner på?',
  'Har du ett sparmål just nu? Vad sparar du till?', 'Vad gör man när en oförutsedd utgift spräcker budgeten?'])
vd(153, 'planera-hushallets-pengar', 'Planera hushållets pengar', '{家計|かけい}のやりくりを{計画|けいかく}する',
   'Lär dig prata om hur du planerar dina pengar för månaden, vad du sparar till och vad du gör när något kostar mer än du trodde.',
   '{一|いっ}か{月|げつ}のお{金|かね}の{使|つか}い{方|かた}の{計画|けいかく}、{何|なん}のために{貯金|ちょきん}しているか、{思|おも}ったよりお{金|かね}がかかったときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'ekonomi', 'pengar'])
