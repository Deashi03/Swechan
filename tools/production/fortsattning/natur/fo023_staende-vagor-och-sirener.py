import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.stående-våg.1', explanation={
 'sv': 'En stående våg bildas när två likadana vågor går åt var sitt håll och möts, till exempel när en våg studsar fram och tillbaka på en sträng. Vissa punkter står helt still, och mellan dem svänger strängen mycket. Bara vissa frekvenser ger en stående våg, och det är därför en sträng har bestämda tonhöjder.',
 'ja': '{定常波|ていじょうは}は、{同|おな}じ{二|ふた}つの{波|なみ}が{反対|はんたい}の{向|む}きに{進|すす}んで{重|かさ}なるとき、たとえば{弦|げん}の{上|うえ}で{波|なみ}が{行|い}ったり{来|き}たり{反射|はんしゃ}するときにできます。いくつかの{点|てん}はまったく{動|うご}かず、その{間|あいだ}で{弦|げん}が{大|おお}きく{振動|しんどう}します。{定常波|ていじょうは}ができるのは{決|き}まった{振動数|しんどうすう}だけなので、{弦|げん}には{決|き}まった{音|おと}があるのです。'})
fix('s.nod.2', explanation={
 'sv': 'I en stående våg finns det punkter som aldrig rör sig. De kallas noder. På en sträng som sitter fast i båda ändarna är ändarna alltid noder. Mitt emellan två noder svänger strängen som mest. I matematik betyder nod något annat: en punkt i en graf.',
 'ja': '{定常波|ていじょうは}には、まったく{動|うご}かない{点|てん}があります。これを「nod（{節|ふし}）」と{言|い}います。{両端|りょうはし}が{固定|こてい}された{弦|げん}では、{両端|りょうはし}はいつも{節|ふし}です。{二|ふた}つの{節|ふし}のちょうど{間|あいだ}で、{弦|げん}はいちばん{大|おお}きく{振動|しんどう}します。{数学|すうがく}では「nod」は{別|べつ}の{意味|いみ}で、グラフの{頂点|ちょうてん}のことです。'})
fix('s.nod.1', examples=[{'sv': 'Varje stad på kartan är en nod.', 'ja': '{地図|ちず}の{上|うえ}の{町|まち}はそれぞれ{頂点|ちょうてん}です。'},
  {'sv': 'Grafen har sex noder och åtta kanter.', 'ja': 'そのグラフには{頂点|ちょうてん}が{六|むっ}つ、{辺|へん}が{八|や}つあります。'}])
fix('s.rasa.1',
 defSv='Om en vägg, ett hus eller en bit berg: falla ihop eller falla ner.',
 examples=[{'sv': 'Delar av väggen har rasat.', 'ja': '{壁|かべ}の{一部|いちぶ}が{崩|くず}れ{落|お}ちています。'},
  {'sv': 'Efter regnet rasade en del av vägen.', 'ja': '{雨|あめ}の{後|あと}、{道|みち}の{一部|いちぶ}が{崩|くず}れ{落|お}ちました。'}],
 explanation={
 'sv': 'Att rasa betyder att något stort plötsligt faller ihop eller faller ner, till exempel en vägg, ett tak, en bro eller sten från ett berg. Det som har rasat ligger sedan i en hög på marken. Ordet används också om priser som går ner mycket snabbt.',
 'ja': '「rasa」は、{壁|かべ}、{屋根|やね}、{橋|はし}、{山|やま}の{岩|いわ}など{大|おお}きなものが{急|きゅう}に{崩|くず}れたり{落|お}ちたりすることです。{崩|くず}れたものは{地面|じめん}に{山|やま}になって{残|のこ}ります。{値段|ねだん}が{急|きゅう}に{大|おお}きく{下|さ}がるときにも{使|つか}います。'})
reading = ('Vågor som står still och toner som ändras', [
 'När man stämmer ett piano drar man åt eller släpper på strängarna tills varje ton låter rätt. När en sträng börjar svänga, studsar vågen fram och tillbaka mellan strängens ändar. Då bildas en stående våg. Den ser ut att stå still, men den svänger upp och ner på samma ställen.',
 'I en stående våg finns det punkter som inte rör sig alls. De kallas noder. Mitt emellan två noder finns en buk, där strängen svänger som mest. Man kan se det tydligt om man skakar ett långt rep i rätt takt.',
 'Allt som kan svänga har en egenfrekvens. Om man sjunger exakt samma ton som ett tunt vinglas, kan glaset börja svänga av sig själv. Om tonen är mycket stark kan glaset till och med gå sönder. Det är resonans.',
 'Även stora saker kan svänga. År 1940 fick vinden en ny hängbro i USA att svänga mer och mer. Till slut rasade bron ner i vattnet. Sedan dess testar man nya broar noga.',
 'Ljud kan också ändra ton. När ett utryckningsfordon, till exempel en ambulans, kommer mot oss, trycks ljudvågorna från sirenen ihop, och tonen blir högre. När bilen har åkt förbi blir vågorna längre, och tonen blir plötsligt lägre.'],
 [ch('q1', 'detail', 'Vad kallas punkterna i en stående våg som inte rör sig alls?', ['Noder', 'Bukar', 'Strängar', 'Toner'],
     'De kallas noder.', '{定常波|ていじょうは}の{中|なか}でまったく{動|うご}かない{点|てん}は「nod（{節|ふし}）」です。'),
  tf('q2', 'detail', 'Vid en buk svänger strängen som mest.', True,
     'Mitt emellan två noder finns en buk, där strängen svänger som mest.', '{腹|はら}は、{弦|げん}がいちばん{大|おお}きく{振動|しんどう}する{点|てん}です。'),
  ch('q3', 'inference', 'Varför kan ett vinglas gå sönder när någon sjunger?', ['Tonen är samma som glasets egenfrekvens', 'Glaset blir för varmt', 'Tonen är för låg', 'Glaset är för tjockt'],
     'Om man sjunger exakt samma ton som ett tunt vinglas, kan glaset börja svänga av sig själv.', '{声|こえ}がグラスの{固有振動数|こゆうしんどうすう}と{同|おな}じなので、{共振|きょうしん}が{起|お}こり、グラスが{大|おお}きく{揺|ゆ}れるからです。'),
  ch('q4', 'usage', 'Vad hände med hängbron till slut?', ['Den rasade', 'Den stämdes', 'Den blev en nod', 'Den slutade svänga'],
     'Till slut rasade bron ner i vattnet.', '{吊|つ}り{橋|ばし}は{最後|さいご}に{崩|くず}れ{落|お}ちました（rasade）。'),
  tf('q5', 'inference', 'Sirenen låter högre i tonen när ambulansen åker bort från oss.', False,
     'När bilen har åkt förbi blir vågorna längre, och tonen blir plötsligt lägre.', '{遠|とお}ざかるときは{波|なみ}が{長|なが}くなり、{音|おと}は{低|ひく}くなります。')])
conv = ('Ni pratar om vågor och ljud som ni har sett och hört.',
 ['Har du hört att en siren ändrar ton när bilen åker förbi?', 'Har du sett ett piano stämmas, eller stämt ett instrument själv?',
  'Finns det kända hängbroar i Japan som du har gått eller åkt över?', 'Tror du att man verkligen kan sjunga sönder ett vinglas? Varför?'])
fo(23, 'staende-vagor-och-sirener', 'Stående vågor och sirener', '{定常波|ていじょうは}とサイレン',
   'Lär dig förklara hur en stående våg ser ut, varför saker kan svänga sönder och varför en siren ändrar ton när bilen åker förbi.',
   '{定常波|ていじょうは}がどんな{形|かたち}をしているか、なぜものが{揺|ゆ}れて{壊|こわ}れることがあるのか、そしてなぜ{車|くるま}が{通|とお}り{過|す}ぎるとサイレンの{音|おと}が{変|か}わるのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'fysik', 'vågor'])
