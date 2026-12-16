import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Över vattnet och genom berget', [
 'När en väg ska korsa vatten måste man tänka på båtarna. Varje bro har en segelfri höjd, alltså hur hög en båt högst får vara för att kunna åka under. Den står på sjökort och på skyltar vid bron. Ska stora fartyg kunna åka förbi, måste bron vara mycket hög, och då blir den dyr.',
 'En lösning är en klaffbro, där en eller två delar kan fällas upp. När en hög båt kommer får bilar och gående vänta några minuter medan bron är öppen. Klaffbroar är vanliga i städer med kanaler och hamnar. Där vattnet är djupt och lugnt kan man i stället bygga en pontonbro, som flyter på stora tomma lådor eller tankar. Den står inte på pelare, och den gungar lite när det blåser.',
 'Alla broar går inte över vatten. En viadukt är en lång bro som går över en dal, en väg eller en järnväg, ofta på många höga pelare. I städer används viadukter för att låta tåg och bilar köra över varandra.',
 'Ibland är det bättre att gå under än över. I Sverige går många vägar och järnvägar i bergtunnlar, tunnlar genom berg. Stora vägtunnlar har ofta två tunnelrör, ett för varje körriktning. Vid en brand kan man då gå över till det andra röret. Vid tunnelmynningen, där man kör in och ut, ändras ljuset snabbt, och ögonen behöver tid att vänja sig.',
 'En bergtunnel byggs med sprängning. Man borrar hål i berget, fyller dem med sprängämne och spränger bort några meter i taget. Efter varje sprängning gör man berget säkert. Arbetarna borrar in bergbultar, långa stålstänger som håller fast lösa stenar i tak och väggar. Sedan sprutar de sprutbetong på väggarna, så att små stenar inte lossnar. Därför är väggarna i många tunnlar grå och lite ojämna.'],
 [ch('q1', 'detail', 'Vad visar den segelfria höjden?', ['Hur hög en båt högst får vara', 'Hur lång bron är', 'Hur djupt vattnet är', 'Hur många bilar bron klarar'],
     'Varje bro har en segelfri höjd, alltså hur hög en båt högst får vara för att kunna åka under.', '{桁下高|けたしただか}は、{橋|はし}の{下|した}を{通|とお}れる{船|ふね}の{最大|さいだい}の{高|たか}さです。'),
  ch('q2', 'usage', 'Vilken bro flyter på vattnet?', ['En pontonbro', 'En klaffbro', 'En viadukt', 'En bergtunnel'],
     'Där vattnet är djupt och lugnt kan man i stället bygga en pontonbro, som flyter på stora tomma lådor eller tankar.', '{浮橋|うきはし}は、{空|から}の{大|おお}きな{箱|はこ}やタンクの{上|うえ}に{浮|う}いています。'),
  tf('q3', 'detail', 'En viadukt går alltid över vatten.', False,
     'En viadukt är en lång bro som går över en dal, en väg eller en järnväg, ofta på många höga pelare.', '{高架橋|こうかきょう}は{水|みず}の{上|うえ}ではなく、{谷|たに}や{道路|どうろ}、{線路|せんろ}の{上|うえ}にかかる{橋|はし}です。'),
  tf('q4', 'inference', 'Två tunnelrör gör det lättare att komma ut vid en brand.', True,
     'Vid en brand kan man då gå över till det andra röret.', '{火事|かじ}のときは、もう{一本|いっぽん}のトンネルに{逃|に}げることができます。'),
  ch('q5', 'inference', 'Varför sätter man bergbultar efter varje sprängning?', ['För att lösa stenar inte ska falla ner', 'För att göra väggarna släta', 'För att tunneln ska bli ljus', 'För att spränga mer berg'],
     'Arbetarna borrar in bergbultar, långa stålstänger som håller fast lösa stenar i tak och väggar.', 'ロックボルトは、{天井|てんじょう}や{壁|かべ}の{緩|ゆる}んだ{石|いし}を{固定|こてい}するためのものです。')])
conv = ('Ni pratar om broar och tunnlar ni har åkt genom eller över.',
 ['Har du väntat vid en klaffbro som var öppen? Hur länge?', 'Känner du dig lugn eller orolig när du kör genom en lång tunnel?',
  'Vilken är den längsta tunnel du har åkt genom?', 'Tycker du att det är bättre att bygga broar eller tunnlar? Varför?'])
fd(357, 'broar-viadukter-och-tunnlar', 'Broar, viadukter och tunnlar', '{橋|はし}、{高架橋|こうかきょう}、トンネル',
   'Lär dig förklara hur man låter båtar passera en bro, vad en viadukt är och hur en tunnel byggs genom berget.',
   '{船|ふね}が{橋|はし}を{通|とお}れるようにする{方法|ほうほう}、{高架橋|こうかきょう}とは{何|なに}か、そしてトンネルが{岩|いわ}の{中|なか}にどう{作|つく}られるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['bro', 'tunnel', 'byggteknik'])
