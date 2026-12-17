import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Rika riken i Afrika', [
 'Söder om Egypten ligger Nubien, som i dag är södra Egypten och norra Sudan. Här är floddalen smal, och landet runt omkring är öken. Redan för mer än 4 000 år sedan växte riket Kush fram här. Dess rikedom kom från handel: från Nubien gick guld, elfenben, ebenholts och skinn från vilda djur norrut till Egypten.',
 'Senare blev Meroe huvudstad i Kush. Där fanns mycket järn och trä, och Meroe blev känt för sin järnframställning. I Kush hade kvinnor ofta stor makt. Kungens mamma eller en drottning kunde ha titeln kandake, och flera kandaker styrde själva. Kungar och drottningar begravdes i kungagravar av sten med branta sidor och en spets.',
 'Långt västerut, söder om Sahara, växte andra riken fram under medeltiden. Det mest kända är Mali. Söder om riket fanns rika guldfyndigheter, och guld och salt var de viktigaste handelsvarorna. Handelsmän reste i stora grupper med kameler genom öknen, och guldet från Mali kom ända till Europa och Mellanöstern.',
 'Många människor i Mali blev muslimer, och i städerna byggde man moskéer. Där det finns lite sten och trä byggde man av lera. Den mest kända lermoskén står i Djenné, och varje år lägger invånarna ett nytt lager lera på den. Timbuktu blev en känd lärdomsstad, med skolor och stora samlingar av böcker.',
 'Mycket av det vi vet om Malis historia kommer inte från böcker, utan från grioter. En griot är en berättare och musiker som kan släktens och rikets historia utantill. Grioterna berättar fortfarande om rikets första kung vid bröllop och andra fester.',
 ], [
  ch('q1', 'detail', 'Vad gick från Nubien norrut till Egypten?', ['Guld, elfenben och ebenholts', 'Salt och kameler', 'Böcker och lera', 'Järn och vin'],
     'Dess rikedom kom från handel: från Nubien gick guld, elfenben, ebenholts och skinn från vilda djur norrut till Egypten.', 'クシュの{富|とみ}は{交易|こうえき}から{生|う}まれました。ヌビアからは{金|きん}、{象牙|ぞうげ}、{黒檀|こくたん}、{野生動物|やせいどうぶつ}の{毛皮|けがわ}が{北|きた}のエジプトへ{運|はこ}ばれました。'),
  ch('q2', 'usage', 'Vad var en kandake?', ['En drottning eller kungens mamma i Kush', 'En berättare i Mali', 'En grav med spets', 'En moské av lera'],
     'Kungens mamma eller en drottning kunde ha titeln kandake, och flera kandaker styrde själva.', '{王|おう}の{母|はは}や{女王|じょおう}はカンダケという{称号|しょうごう}をもつことがあり、{何人|なんにん}ものカンダケが{自|みずか}ら{国|くに}を{治|おさ}めました。'),
  tf('q3', 'detail', 'Guld och salt var de viktigaste handelsvarorna i Mali.', True,
     'Söder om riket fanns rika guldfyndigheter, och guld och salt var de viktigaste handelsvarorna.', '{王国|おうこく}の{南|みなみ}には{豊|ゆた}かな{金|きん}の{産地|さんち}があり、{金|きん}と{塩|しお}がいちばん{大切|たいせつ}な{交易品|こうえきひん}でした。'),
  ch('q4', 'inference', 'Varför byggde man moskéer av lera i Mali?', ['Det fanns lite sten och trä', 'Lera var dyrare än sten', 'Lera höll längre än sten', 'Kungen ville det'],
     'Där det finns lite sten och trä byggde man av lera.', '{石|いし}や{木|き}が{少|すく}ないところでは、{泥|どろ}で{建|た}てました。'),
  tf('q5', 'inference', 'Allt vi vet om Malis historia kommer från gamla böcker.', False,
     'Mycket av det vi vet om Malis historia kommer inte från böcker, utan från grioter.', 'マリの{歴史|れきし}について{分|わ}かっていることの{多|おお}くは、{本|ほん}からではなく、グリオから{伝|つた}わっています。'),
 ])
conv = ('Ni pratar om gamla riken i Afrika.',
 ['Vad visste du om Afrikas historia innan du läste texten?', 'Varför tror du att kvinnor hade stor makt i Kush?', 'Vad är bra och svårt med att föra historia vidare genom berättelser i stället för böcker?', 'Finns det berättare eller sångare i Japan som för historia vidare?'])
fd(410, 'riken-vid-nilen-och-i-vastafrika', 'Riken vid Nilen och i Västafrika', 'ナイル{川|がわ}と{西|にし}アフリカの{王国|おうこく}',
   'Lär dig om riket Kush i Nubien och riket Mali i Västafrika: hur de blev rika genom handel och vad de lämnade efter sig. Du kan också förklara hur historia kan föras vidare utan böcker.',
   'ヌビアのクシュ{王国|おうこく}と{西|にし}アフリカのマリ{王国|おうこく}について、{交易|こうえき}によってどのように{豊|ゆた}かになり、{何|なに}を{残|のこ}したかを{学|まな}びます。また、{本|ほん}を{使|つか}わずに{歴史|れきし}がどのように{受|う}け{継|つ}がれるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'Afrika'])
