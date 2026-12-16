import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sjöman.1', defSv='En person som arbetar på ett fartyg.', defJa='{船|ふね}に{乗|の}って{働|はたら}く{人|ひと}。')
fix('s.stuva.2', explanation={
 'sv': 'Att stuva betyder att packa saker så att de tar lite plats och inte flyttar sig. På ett fartyg stuvar man lasten så att tunga saker hamnar längst ner och fartyget ligger stabilt. I vardagen kan man också stuva in väskorna i bilen. Samma ord används i köket om att laga mat i vit sås, men det är ett helt annat sammanhang.',
 'ja': '「stuva」は、{物|もの}が{場所|ばしょ}を{取|と}らず{動|うご}かないように{詰|つ}めることです。{船|ふね}では、{重|おも}い{物|もの}が{一番下|いちばんした}になるように{貨物|かもつ}を{積|つ}み、{船|ふね}が{安定|あんてい}するようにします。ふだんの{生活|せいかつ}では、かばんを{車|くるま}に{詰|つ}め{込|こ}むときにも{使|つか}えます。{台所|だいどころ}で{白|しろ}いソースで{煮|に}るときにも{同|おな}じ{言葉|ことば}を{使|つか}いますが、まったく{別|べつ}の{場面|ばめん}です。'})
reading = ('En hamn som aldrig sover', [
 'Det mesta av det vi köper har någon gång rest med ett lastfartyg, ett fartyg som transporterar varor i stället för passagerare. Fartygen ägs av rederier, företag som bestämmer vart fartygen ska gå, anställer sjömän och köper bränsle. Ett stort rederi kan ha hundratals fartyg på alla världshav.',
 'I en stor hamn arbetar hamnarbetarna dygnet runt. När ett fartyg kommer in kastar besättningen trossarna, de grova repen, till land. Hamnarbetarna lägger dem runt pollarna på kajen, så att fartyget ligger fast. Sedan kan lossningen börja.',
 'De flesta varor reser i dag i containrar, stora lådor av stål som alla har samma mått. En containerkran, en mycket hög kran på kajen, lyfter dem en i taget från fartyget till land. Föraren sitter i en hytt högt upp, och en container kan flyttas på bara ett par minuter. På fartyget är det viktigt att stuva lasten rätt: tunga containrar längst ner, så att fartyget ligger stabilt och inte lutar.',
 'Ibland är det fullt vid kajen. Då måste fartyget vänta utanför hamnen. Det ankrar, alltså släpper ner sitt ankare, ett tungt föremål av järn, till botten, så att det ligger kvar på samma plats. När det finns plats tar fartyget upp ankaret och går in.',
 'När den gamla lasten har lyfts i land och ny last har kommit på plats, kan fartyget lägga ut igen. Det kan ta bara ett dygn innan det har lämnat hamnen och är på väg till nästa land.'],
 [ch('q1', 'detail', 'Vad gör ett rederi?', ['Äger fartyg och bestämmer vart de ska gå', 'Lyfter containrar på kajen', 'Bygger nya hamnar', 'Säljer varor i butiker'],
     'Fartygen ägs av rederier, företag som bestämmer vart fartygen ska gå, anställer sjömän och köper bränsle.', '{海運会社|かいうんがいしゃ}は{船|ふね}を{持|も}ち、{船|ふね}がどこへ{行|い}くかを{決|き}める{会社|かいしゃ}です。'),
  tf('q2', 'detail', 'Hamnarbetarna lägger trossarna runt pollarna på kajen.', True,
     'Hamnarbetarna lägger dem runt pollarna på kajen, så att fartyget ligger fast.', '{港湾労働者|こうわんろうどうしゃ}はもやい{綱|づな}を{係船柱|けいせんちゅう}にかけます。'),
  ch('q3', 'inference', 'Varför ska tunga containrar ligga längst ner?', ['Så att fartyget ligger stabilt', 'Så att kranen går fortare', 'Så att de syns bättre', 'Så att de tar mindre plats'],
     'På fartyget är det viktigt att stuva lasten rätt: tunga containrar längst ner, så att fartyget ligger stabilt och inte lutar.', '{重|おも}いコンテナを{下|した}に{積|つ}むと、{船|ふね}が{安定|あんてい}して{傾|かたむ}かないからです。'),
  ch('q4', 'usage', 'Vad gör ett fartyg som ankrar?', ['Släpper ner ankaret och ligger stilla', 'Lämnar hamnen', 'Lyfter containrar', 'Fyller på bränsle'],
     'Det ankrar, alltså släpper ner sitt ankare, ett tungt föremål av järn, till botten, så att det ligger kvar på samma plats.', '「ankra」とは、{錨|いかり}を{下|お}ろして{同|おな}じ{場所|ばしょ}にとどまることです。'),
  tf('q5', 'inference', 'Ett lastfartyg stannar ofta i hamnen i flera veckor.', False,
     'Det kan ta bara ett dygn innan det har lämnat hamnen och är på väg till nästa land.', '{貨物船|かもつせん}は、たった{一日|いちにち}で{港|みなと}を{出|で}ることもあります。')])
conv = ('Ni pratar om hamnar, fartyg och varor som reser över havet.',
 ['Har du varit i en stor hamn? Vad såg du?', 'Vilka saker hemma tror du har rest med ett lastfartyg?',
  'Skulle du vilja arbeta som sjöman? Vad lockar och vad skrämmer?', 'Vilka stora hamnar finns i Japan?'])
fd(399, 'hamnar-och-kajer', 'Hamnar och kajer', '{港|みなと}と{岸壁|がんぺき}',
   'Lär dig förklara vad som händer när ett lastfartyg kommer till hamnen, från förtöjningen till lastningen och avfärden.',
   '{貨物船|かもつせん}が{港|みなと}に{着|つ}いてから、{係留|けいりゅう}、{荷役|にやく}、{出港|しゅっこう}までに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['sjöfart', 'hamn', 'logistik'])
