import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.det-gemensamma-bästa.1', explanation={'sv': 'Det gemensamma bästa är en gammal idé från Aristoteles: ett samhälle ska försöka nå det som är bra för alla medborgare tillsammans. Ofta ställs det gemensamma bästa mot egenintresse. Man kan också säga det allmänna bästa.',
 'ja': '「det gemensamma bästa（{共通善|きょうつうぜん}）」はアリストテレスにさかのぼる{古|ふる}い{考|かんが}えで、{社会|しゃかい}は{市民|しみん}みんなにとってよいことを{目指|めざ}すべきだというものです。{自己利益|じこりえき}と{対比|たいひ}されることがよくあります。「det allmänna bästa」とも{言|い}います。'})
reading = ('Varifrån kommer våra rättigheter?', [
 'Vi talar ofta om rättigheter: rätten att säga vad man tycker, rätten till vård och rätten att rösta. Men varifrån kommer de? Är de något som staten ger oss, eller har vi dem redan innan det finns någon stat?',
 'John Locke menade att människan har medfödda rättigheter till liv, frihet och egendom. Den tanken kallas naturrätt. Enligt Locke är dessa rättigheter oförytterliga: man kan inte sälja dem eller ge bort dem. Staten finns till för att skydda dem.',
 'Efter andra världskriget, år 1948, antog FN en förklaring om mänskliga rättigheter. Den börjar med att alla människor är födda fria och lika i värde och rättigheter. Rättigheterna ska skydda varje människas värdighet. De ska vara universella och gälla alla, och människovärdet är okränkbart.',
 'Filosofer skiljer ofta mellan frihetsrättigheter och sociala rättigheter. En frihetsrättighet, som yttrandefrihet, säger vad staten inte får göra. En social rättighet, som rätten till skola, säger vad staten ska göra. Många länder garanterar båda, men sociala rättigheter kostar pengar.',
 'Rättigheter skyddar den enskilda människan, och om jag har rätt att tala, har andra en skyldighet att inte stoppa mig. Men ett samhälle måste också tänka på det gemensamma bästa, alltså det som är bra för alla. I politiken talar många om samhällsnytta, men ibland handlar det egentligen om ett särintresse, det som en viss grupp vill ha. John Stuart Mill varnade dessutom för konformitet: om alla måste tänka likadant, är friheten i fara även utan en hård stat. Och ännu har inte alla människor i världen samma rättigheter.',
 ], [
  ch('q1', 'detail', 'Vilka rättigheter menade Locke att människan har från födseln?', ['Liv, frihet och egendom', 'Skola, vård och bostad', 'Rätten att rösta', 'Rätten till arbete'],
     'John Locke menade att människan har medfödda rättigheter till liv, frihet och egendom.', '{生命|せいめい}、{自由|じゆう}、{財産|ざいさん}への{権利|けんり}です。', correct=1),
  ch('q2', 'detail', 'När antog FN sin förklaring om mänskliga rättigheter?', ['1948', '1789', '1859', '1919'],
     'Efter andra världskriget, år 1948, antog FN en förklaring om mänskliga rättigheter.', '1948{年|ねん}です。', correct=3),
  ch('q3', 'usage', 'Vad säger en social rättighet enligt texten?', ['Vad staten ska göra', 'Vad staten inte får göra', 'Vad medborgarna inte får göra', 'Vad domstolen ska göra'],
     'En social rättighet, som rätten till skola, säger vad staten ska göra.', '{国家|こっか}がすべきことを{定|さだ}めています。', correct=1),
  tf('q4', 'inference', 'Enligt texten kan något som kallas samhällsnytta ibland vara bra bara för en viss grupp.', True,
     'I politiken talar många om samhällsnytta, men ibland handlar det egentligen om ett särintresse, det som en viss grupp vill ha.', '{政治|せいじ}では{多|おお}くの{人|ひと}が{社会|しゃかい}の{利益|りえき}を{口|くち}にしますが、{実際|じっさい}にはある{集団|しゅうだん}だけの{利益|りえき}であることもあります。'),
  tf('q5', 'detail', 'Alla människor i världen har i dag samma rättigheter i praktiken.', False,
     'Och ännu har inte alla människor i världen samma rättigheter.', 'まだ{世界|せかい}のすべての{人|ひと}が{同|おな}じ{権利|けんり}を{持|も}っているわけではありません。'),
 ])
conv = ('Ni diskuterar vilka rättigheter som är viktigast och varifrån de kommer.',
 ['Vilken rättighet är viktigast för dig?', 'Är sociala rättigheter lika viktiga som frihetsrättigheter?', 'Vilka skyldigheter har man som medborgare?', 'Finns det rättigheter som borde gälla alla människor i hela världen?'])
fd(100, 'rattigheter-och-det-gemensamma-basta', 'Rättigheter och det gemensamma bästa', '{権利|けんり}と{共通善|きょうつうぜん}',
   'Lär dig varifrån idén om mänskliga rättigheter kommer, hur man skiljer mellan olika sorters rättigheter och hur den enskildas rätt ska vägas mot det som är bra för alla.',
   '{人権|じんけん}という{考|かんが}えがどこから{来|き}たのか、さまざまな{権利|けんり}をどう{区別|くべつ}するのか、そして{個人|こじん}の{権利|けんり}とみんなにとってよいことをどう{比|くら}べて{考|かんが}えるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'politisk filosofi', 'rättigheter'])
