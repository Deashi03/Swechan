import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Silver från andra sidan havet', [
 'Under slutet av järnåldern kom mycket silver till Norden från den arabiska världen. På Gotland har man hittat mer än 700 silverskatter från den tiden. En silverskatt kan innehålla tusentals silvermynt, men också smycken och bitar av silver.',
 'Då var mynten inte ett betalningsmedel på samma sätt som i dag. Man betalade med silver efter vikt. Därför bar handelsmännen med sig en liten våg och viktlod av metall. De vägde silvret, och ibland skar de bitar av smycken och mynt.',
 'Silvret användes också till smycken. Skickliga hantverkare gjorde fina mönster av mycket tunna trådar, så kallat filigran. Andra smycken var av brons men förgyllda, så att de såg ut att vara av guld.',
 'Omkring år 995 började man prägla mynt i Sverige. Landets första myntverk låg i en liten stad norr om Stockholm. Men det dröjde länge innan svenska mynt var i omlopp i hela landet.',
 'Varför grävde människor ner sitt silver? Kanske ville de gömma det för fiender, eller så var det en gåva till gudarna. Många kom aldrig tillbaka för att hämta skatten. Därför finns det så många myntfynd i dag. Mynten har ofta en bild eller en text som visar var de präglades, och därför kan forskarna säga ungefär hur gamla fynden är.',
 ], [
  ch('q1', 'detail', 'Hur betalade man med silver under slutet av järnåldern?', ['Efter vikt', 'Bara med svenska mynt', 'Med sedlar', 'Genom att byta mot smycken'],
     'Man betalade med silver efter vikt.', '{銀|ぎん}は{重|おも}さで{支払|しはら}いに{使|つか}われました。'),
  tf('q2', 'usage', 'Ett förgyllt smycke är helt av guld.', False,
     'Andra smycken var av brons men förgyllda, så att de såg ut att vara av guld.', '{金|きん}めっきのアクセサリーは{青銅|せいどう}でできていて、{金|きん}のように{見|み}えるだけでした。'),
  ch('q3', 'detail', 'Var låg Sveriges första myntverk?', ['Norr om Stockholm', 'På Gotland', 'I den arabiska världen', 'Söder om Stockholm'],
     'Landets första myntverk låg i en liten stad norr om Stockholm.', 'スウェーデン{最初|さいしょ}の{造幣所|ぞうへいじょ}は、ストックホルムの{北|きた}にある{小|ちい}さな{町|まち}にありました。'),
  ch('q4', 'inference', 'Varför finns det så många myntfynd i dag?', ['Många hämtade aldrig sin skatt', 'Mynten var för tunga att bära', 'Myntverket kastade gamla mynt', 'Forskarna har gjort nya mynt'],
     'Många kom aldrig tillbaka för att hämta skatten.', '{財宝|ざいほう}を{埋|う}めた{多|おお}くの{人|ひと}が、それを{取|と}りに{戻|もど}りませんでした。そのため、{今|いま}たくさんの{硬貨|こうか}が{見|み}つかります。'),
  tf('q5', 'inference', 'Svenska mynt var i omlopp i hela landet strax efter år 995.', False,
     'Men det dröjde länge innan svenska mynt var i omlopp i hela landet.', 'スウェーデンの{硬貨|こうか}が{国中|くにじゅう}で{流通|りゅうつう}するまでには、{長|なが}い{時間|じかん}がかかりました。'),
 ])
conv = ('Ni pratar om pengar, silver och skatter förr i tiden.',
 ['Varför tror du att man vägde silvret i stället för att räkna mynten?', 'Vad skulle du göra om du hittade en silverskatt?', 'Vilka betalningsmedel använder du mest i dag?', 'Finns det kända skattfynd i Japan? Vad vet du om dem?'])
fd(335, 'mynt-silverskatter-och-smycken', 'Mynt, silverskatter och smycken', '{硬貨|こうか}、{銀|ぎん}の{財宝|ざいほう}とアクセサリー',
   'Lär dig hur människor i Norden betalade med silver i slutet av järnåldern och hur man började göra egna mynt. Du kan också förklara varför forskare har så stor nytta av gamla skatter i jorden.',
   '{鉄器時代|てっきじだい}の{終|お}わりに{北欧|ほくおう}の{人々|ひとびと}が{銀|ぎん}でどのように{支払|しはら}い、どのように{自分|じぶん}たちの{硬貨|こうか}を{造|つく}り{始|はじ}めたかを{学|まな}びます。また、{土|つち}の{中|なか}の{古|ふる}い{財宝|ざいほう}が{研究者|けんきゅうしゃ}にとってなぜ{役|やく}に{立|た}つのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'järnåldern', 'mynt'])
