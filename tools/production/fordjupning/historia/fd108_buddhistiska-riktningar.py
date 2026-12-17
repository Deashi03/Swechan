import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Buddhismens många vägar', [
 'Efter Buddhas död spreds hans lära över stora delar av Asien. Under resan förändrades buddhismen, och i dag finns det flera riktningar. De tror på samma grundtankar men lever och ber på olika sätt.',
 'Den äldsta riktningen är theravadabuddhismen, som är vanlig i Sri Lanka, Thailand och Myanmar. Där har klostren en mycket viktig plats. Många pojkar bor som novis i ett kloster under en tid. Varje morgon går munkarna ut och får allmosor av människor på gatan. Det finns också nunnor, men de är färre.',
 'Mahayanabuddhismen spreds norrut till Kina och vidare till Korea och Japan. Här är medkänsla särskilt viktig. Många ber till en bodhisattva, som enligt traditionen väntar med sin egen befrielse för att kunna hjälpa andra. Munkarna läser sutror högt varje dag.',
 'Zenbuddhismen kom från Kina till Japan på 1100- och 1200-talen. I zen sitter man länge i tyst meditation. Läraren kan ge eleven en koan, en fråga utan vanligt svar, till exempel: Hur låter det när en hand klappar?',
 'Tibetansk buddhism har många färgglada ritualer, och klostren var länge mycket viktiga i Tibet. Men i alla riktningar finns samma grundtanke: allt är förgängligt, och därför ska man inte hålla fast vid saker för hårt. En vanlig symbol är lotusblomman. Den växer upp ur smutsigt vatten men blir ändå ren och vacker, så som en människa kan nå upplysning mitt i ett svårt liv.',
 ], [
  ch('q1', 'detail', 'Var är theravadabuddhismen vanlig?', ['I Sri Lanka, Thailand och Myanmar', 'I Kina, Korea och Japan', 'I Tibet och Mongoliet', 'I Europa'],
     'Den äldsta riktningen är theravadabuddhismen, som är vanlig i Sri Lanka, Thailand och Myanmar.', 'スリランカ、タイ、ミャンマーです。', correct=1),
  ch('q2', 'usage', 'Vad får munkarna varje morgon?', ['Allmosor av människor på gatan', 'Lön från staten', 'Böcker från skolan', 'Brev från Japan'],
     'Varje morgon går munkarna ut och får allmosor av människor på gatan.', '{道|みち}で{人々|ひとびと}からお{布施|ふせ}を{受|う}けます。', correct=0),
  ch('q3', 'detail', 'Vad gör en bodhisattva enligt mahayanabuddhismen?', ['Väntar med sin egen befrielse för att hjälpa andra', 'Bestämmer över alla kloster', 'Skriver nya sutror', 'Bygger nya kloster'],
     'Många ber till en bodhisattva, som enligt traditionen väntar med sin egen befrielse för att kunna hjälpa andra.', '{他|ほか}の{人|ひと}を{助|たす}けるために、{自分|じぶん}の{解脱|げだつ}を{待|ま}ちます。', correct=2),
  tf('q4', 'detail', 'Zenbuddhismen kom till Japan från Kina.', True,
     'Zenbuddhismen kom från Kina till Japan på 1100- och 1200-talen.', '{禅|ぜん}は{中国|ちゅうごく}から{伝|つた}わりました。'),
  tf('q5', 'inference', 'Alla buddhister i världen ber på exakt samma sätt.', False,
     'De tror på samma grundtankar men lever och ber på olika sätt.', '{同|おな}じ{基本|きほん}の{考|かんが}えをもちながら、{祈|いの}り{方|かた}は{違|ちが}います。'),
 ])
conv = ('Ni jämför olika riktningar inom buddhismen.',
 ['Vilken riktning inom buddhismen har du hört mest om?', 'Skulle du vilja bo några veckor i ett kloster? Varför eller varför inte?', 'Vad tror du om att ge allmosor till munkar?', 'Vad tänker du på när du ser en lotusblomma?'])
fd(108, 'buddhistiska-riktningar', 'Buddhistiska riktningar', '{仏教|ぶっきょう}の{諸宗派|しょしゅうは}',
   'Lär dig hur buddhismen spreds över Asien och förändrades, och vad som skiljer theravada, mahayana, zen och tibetansk buddhism åt.',
   '{仏教|ぶっきょう}がアジア{各地|かくち}にどのように{広|ひろ}まり、{変化|へんか}していったか、そして{上座部仏教|じょうざぶぶっきょう}、{大乗仏教|だいじょうぶっきょう}、{禅|ぜん}、チベット{仏教|ぶっきょう}の{違|ちが}いについて{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'religion', 'buddhism'])
