import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vem styr trafiken i luften?', [
 'Varje dag flyger tusentals plan över Europa. För att de inte ska komma för nära varandra måste flygtrafiken styras, ungefär som trafiken på marken styrs med vägar och ljus. Det är flygledarnas jobb. De ger piloterna lov att starta och landa och säger vilken höjd och kurs planen ska hålla.',
 'Luften över ett land kallas landets luftrum. Landet bestämmer över sitt luftrum, precis som det bestämmer över sin mark. Luftrummet är delat i områden, och i varje område är det en grupp flygledare som har ansvaret. När ett plan flyger från ett område till ett annat lämnas det över till nästa grupp.',
 'Nära flygplatsen sitter flygledarna i kontrolltornet. Därifrån ser de ut över banorna. Före start och landning anropar piloten tornet via radio, och flygledaren svarar. Under anflygningen, när planet sjunker mot banan, får piloten de sista instruktionerna. Är det tjock dimma eller snö på banan kan flygledaren omdirigera planet till en annan flygplats.',
 'För att se planen använder flygledarna radar. Men radarn visar bara att det finns något i luften. Det är transpondern i planet som svarar och berättar vilket plan det är och på vilken höjd det flyger. Varje plan får en egen kod med fyra siffror. Förr hittade piloterna vägen med hjälp av radiofyrar, sändare på marken som skickar ut radiosignaler. I dag används satelliter mest, men radiofyrarna finns kvar som extra hjälp.',
 'Allt detta är en del av flygsäkerheten, alltså allt som görs för att det inte ska bli olyckor. Det handlar om hur planen byggs och lagas, hur piloterna tränar och hur flygledarna arbetar. Tack vare det arbetet är olyckor med flygplan i dag mycket ovanliga.'],
 [ch('q1', 'detail', 'Var sitter flygledarna nära flygplatsen?', ['I kontrolltornet', 'I planet', 'Vid radiofyren', 'I terminalen'],
     'Nära flygplatsen sitter flygledarna i kontrolltornet.', '{空港|くうこう}の{近|ちか}くでは、{管制官|かんせいかん}は{管制塔|かんせいとう}にいます。'),
  ch('q2', 'usage', 'Vad gör en pilot som anropar tornet?', ['Tar kontakt via radio', 'Landar planet', 'Byter kod på transpondern', 'Ändrar kurs'],
     'Före start och landning anropar piloten tornet via radio, och flygledaren svarar.', '「anropa」とは、{無線|むせん}で{呼|よ}びかけて{連絡|れんらく}を{取|と}ることです。'),
  tf('q3', 'detail', 'Radarn visar själv vilket plan det är och på vilken höjd det flyger.', False,
     'Det är transpondern i planet som svarar och berättar vilket plan det är och på vilken höjd det flyger.', 'どの{飛行機|ひこうき}か、どの{高度|こうど}かを{伝|つた}えるのは、レーダーではなくトランスポンダーです。'),
  ch('q4', 'inference', 'Varför kan flygledaren omdirigera ett plan?', ['Det är dåligt väder vid flygplatsen', 'Planet har för många passagerare', 'Piloten vill flyga längre', 'Transpondern har en ny kod'],
     'Är det tjock dimma eller snö på banan kan flygledaren omdirigera planet till en annan flygplats.', '{霧|きり}や{雪|ゆき}で{着陸|ちゃくりく}できないと、{別|べつ}の{空港|くうこう}へ{行|い}き{先|さき}が{変|か}えられることがあります。'),
  tf('q5', 'inference', 'Radiofyrar används inte alls längre.', False,
     'I dag används satelliter mest, men radiofyrarna finns kvar som extra hjälp.', '{今|いま}はおもに{衛星|えいせい}が{使|つか}われますが、{無線標識|むせんひょうしき}も{予備|よび}として{残|のこ}っています。')])
conv = ('Ni pratar om att flyga och om säkerheten i luften.',
 ['Känner du dig trygg när du flyger? Varför eller varför inte?', 'Skulle du vilja arbeta som flygledare? Vad tror du är svårast?',
  'Har ditt plan någon gång fått landa på en annan flygplats än du hade tänkt?', 'Varför tror du att flyget har blivit så mycket säkrare?'])
fd(330, 'flygsakerhet', 'Flygsäkerhet', '{航空安全|こうくうあんぜん}',
   'Lär dig förklara hur flygtrafiken styrs, hur piloter och flygledare talar med varandra och vad som gör flyget säkert.',
   '{航空交通|こうくうこうつう}がどのように{管理|かんり}されているか、パイロットと{管制官|かんせいかん}がどう{連絡|れんらく}を{取|と}り{合|あ}うか、そして{何|なに}が{飛行機|ひこうき}の{旅|たび}を{安全|あんぜん}にしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['flyg', 'säkerhet'])
