import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.skärtorsdag.1', explanation={'sv': 'På skärtorsdagen firas nattvard i många kyrkor, eftersom Jesus åt sin sista måltid med lärjungarna den kvällen. I Sverige klär barnen ut sig med en duk på huvudet och röda kinder, går runt till grannarna och önskar glad påsk. Ofta får de godis. Traditionen kommer från gamla berättelser om kvinnor som flög genom luften på skärtorsdagen.',
    'ja': '{聖木曜日|せいもくようび}には、イエスがその{晩|ばん}に{弟子|でし}たちと{最後|さいご}の{食事|しょくじ}をしたことから、{多|おお}くの{教会|きょうかい}で{聖餐|せいさん}が{行|おこな}われます。スウェーデンでは、{子|こ}どもたちが{頭|あたま}に{布|ぬの}をかぶり、ほおを{赤|あか}くぬって{仮装|かそう}し、{近所|きんじょ}を{回|まわ}って「ハッピーイースター」と{言|い}います。たいていお{菓子|かし}がもらえます。この{習慣|しゅうかん}は、{聖木曜日|せいもくようび}に{女|おんな}たちが{空|そら}を{飛|と}んだという{古|ふる}い{言|い}い{伝|つた}えから{来|き}ています。'})

reading = ('Ett år av högtider', [
 'Kyrkoåret har många högtider, och flera av dem är röda dagar i Sverige. Efter julen kommer trettondedag jul den 6 januari. Då firar kristna att de vise männen kom till Jesus med gåvor.',
 'Sju veckor före påsk kommer fettisdagen. Förr var det den sista dagen då man fick äta fet mat innan fastan. I dag äter många svenskar semlor, men få fastar.',
 'Påskveckan börjar med palmsöndagen, då kristna minns att Jesus kom till Jerusalem. På skärtorsdagen klär barnen ut sig och går runt till grannarna. Långfredagen är en stilla dag, då man minns att Jesus dog. På påskdagen firar man att han uppstod från de döda.',
 'Kristi himmelsfärdsdag kommer 40 dagar efter påsk och är alltid en torsdag. Tio dagar senare kommer pingst. I början av november är det allhelgonahelg, då många tänder ljus på gravarna och minns sina döda.',
 'I Sverige finns det också många som firar andra religioners högtider. Islam är i dag en av de största religionerna i Sverige efter kristendomen. Även inom islam finns en månad av fasta, och när den är slut firar man en stor fest.',
 ], [
 ch('q1', 'detail', 'Vad firar kristna på trettondedag jul?', ['Att de vise männen kom till Jesus', 'Att Jesus dog', 'Att Jesus kom till Jerusalem', 'Att kyrkoåret börjar'],
    'Då firar kristna att de vise männen kom till Jesus med gåvor.',
    '{公現祭|こうげんさい}には、{東方|とうほう}の{三博士|さんはかせ}が{贈|おく}り{物|もの}を{持|も}ってイエスのもとに{来|き}たことを{祝|いわ}います。'),
 ch('q2', 'usage', 'Vad var fettisdagen från början?', ['Den sista dagen med fet mat före fastan', 'Den första dagen i fastan', 'En dag i november', 'Dagen efter påsk'],
    'Förr var det den sista dagen då man fick äta fet mat innan fastan.',
    '{昔|むかし}は、{断食|だんじき}の{前|まえ}に{脂|あぶら}っこいものを{食|た}べられる{最後|さいご}の{日|ひ}でした。'),
 tf('q3', 'detail', 'Kristi himmelsfärdsdag är alltid en fredag.', False,
    'Kristi himmelsfärdsdag kommer 40 dagar efter påsk och är alltid en torsdag.',
    'キリスト{昇天|しょうてん}の{日|ひ}はいつも{木曜日|もくようび}です。'),
 ch('q4', 'inference', 'Varför är långfredagen en stilla dag?', ['Man minns att Jesus dog', 'Det är den sista dagen före fastan', 'Barnen klär ut sig', 'Kyrkoåret tar slut'],
    'Långfredagen är en stilla dag, då man minns att Jesus dog.',
    '{聖金曜日|せいきんようび}はイエスの{死|し}を{思|おも}い{起|お}こす{日|ひ}なので、{静|しず}かに{過|す}ごします。'),
 tf('q5', 'inference', 'Fasta finns också i andra religioner än kristendomen.', True,
    'Även inom islam finns en månad av fasta, och när den är slut firar man en stor fest.',
    'イスラム{教|きょう}にも{断食|だんじき}の{月|つき}があり、それが{終|お}わると{大|おお}きなお{祝|いわ}いをします。'),
 ])
conv = ('Ni pratar om högtider under året i Sverige och i andra länder.',
 ['Vilken svensk högtid tycker du bäst om? Varför?', 'Har du ätit semlor? När äter man dem?',
  'Vilka högtider minns man de döda på i ditt land?', 'Vad gör man i Sverige på skärtorsdagen, och finns det något liknande i ditt land?'])
fo(180, 'kyrkoarets-hogtider', 'Kyrkoårets högtider', '{教会暦|きょうかいれき}の{祝日|しゅくじつ}',
   'Lär dig berätta om de kristna högtiderna under året, vad de betyder och hur man firar dem i Sverige i dag.',
   '{一年|いちねん}のキリスト{教|きょう}の{祝日|しゅくじつ}について、その{意味|いみ}と、{今|いま}のスウェーデンでの{祝|いわ}い{方|かた}を{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'högtider'],
   factSources=[('Trettondedag jul (6 januari), långfredag, annandag påsk och Kristi himmelsfärdsdag är allmänna helgdagar i Sverige; Kristi himmelsfärdsdag infaller 39 dagar efter påskdagen (den 40:e dagen räknat från påsk) och pingstdagen tio dagar senare.', 'Lag (1989:253) om allmänna helgdagar', 'aldrig'),
    ('Islam är efter kristendomen en av de största religionerna i Sverige; fastemånaden ramadan avslutas med högtiden id al-fitr.', 'Myndigheten för stöd till trossamfund; Nationalencyklopedin, artikeln ramadan', 'årligen')])
