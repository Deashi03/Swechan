import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.cykelpassage.1', explanation={
    'sv': 'En cykelpassage ser nästan ut som en cykelöverfart, men reglerna är olika. Vid en cykelpassage får bilarna köra först, så cyklisten måste vänta tills det är fritt. Skillnaden är svår, även för många svenskar, så det är bäst att alltid vara försiktig.',
    'ja': '「cykelpassage」は「cykelöverfart」とほとんど{同|おな}じに{見|み}えますが、ルールが{違|ちが}います。「cykelpassage」では{車|くるま}が{先|さき}に{進|すす}むので、{自転車|じてんしゃ}は{空|あ}くまで{待|ま}たなければなりません。この{違|ちが}いは{多|おお}くのスウェーデン{人|じん}にも{難|むずか}しいので、いつも{注意|ちゅうい}するのがいちばんです。'})
reading = ('Ny cykelpendlare', [
 'Daniel har flyttat till Malmö och fått jobb på ett kontor i centrum. Han har ingen bil, och Malmö är en mycket cykelvänlig stad. Därför har han bestämt sig för att bli cykelpendlare.',
 'Den första veckan har han ingen egen cykel. Han tar en hyrcykel med en app i mobilen och lämnar den vid kontoret. Det kostar inte mycket, men han vill ändå köpa en egen.',
 'Det mesta av vägen är en trafikseparerad cykelväg genom en park. Där kör inga bilar alls. Sista biten är ett cykelfält på en stor gata, med en vit linje mellan cyklarna och bilarna.',
 'På vägen finns två ställen där han måste korsa gatan. Vid den första platsen, en cykelöverfart, ska bilarna stanna och släppa fram honom. Vid den andra, en cykelpassage, är det han som måste vänta. – Det är svårt att se skillnaden, säger hans kollega Ida. Var alltid försiktig.',
 'Utanför kontoret finns ett stort cykelställ där han kan låsa fast cykeln. På helgen vill han prova en längre cykelled längs kusten. – Om man cyklar varje dag behöver man inget gym, skrattar Ida.'],
 [ch('q1', 'detail', 'Varför vill Daniel cykla till jobbet?', ['Han har ingen bil, och staden är cykelvänlig.', 'Bussen är för dyr.', 'Han tycker inte om att gå.', 'Kontoret ligger långt bort.'],
     'Han har ingen bil, och Malmö är en mycket cykelvänlig stad.', '{車|くるま}がなく、マルメは{自転車|じてんしゃ}にやさしい{町|まち}だからです。'),
  ch('q2', 'usage', 'Vad betyder det att cykelvägen är trafikseparerad?', ['Cyklar och bilar kör inte på samma väg.', 'Bara bilar får köra där.', 'Det finns många ljus där.', 'Man får inte cykla där på natten.'],
     'Där kör inga bilar alls.', '「trafikseparerad」は、{自転車|じてんしゃ}と{車|くるま}が{同|おな}じ{道|みち}を{走|はし}らないということです。'),
  tf('q3', 'detail', 'Vid cykelpassagen ska bilarna stanna för Daniel.', False,
     'Vid den andra, en cykelpassage, är det han som måste vänta.', '「cykelpassage」では、{待|ま}たなければならないのは{自転車|じてんしゃ}のほうです。'),
  tf('q4', 'detail', 'Daniel använder en hyrcykel den första veckan.', True,
     'Han tar en hyrcykel med en app i mobilen och lämnar den vid kontoret.', '{最初|さいしょ}の{週|しゅう}は、アプリでレンタサイクルを{借|か}ります。'),
  ch('q5', 'inference', 'Vad är en cykelled?', ['En lång skyltad väg att cykla på', 'Ett ställ för cyklar', 'En app för att hyra cykel', 'En linje mitt på gatan'],
     'På helgen vill han prova en längre cykelled längs kusten.', '「cykelled」は、{標識|ひょうしき}のある{長|なが}いサイクリングルートです。')])
conv = ('Ni pratar om att cykla i staden.',
 ['Cyklar du till jobbet eller skolan?', 'Är staden där du bor cykelvänlig? Varför?',
  'Har du använt en hyrcykel?', 'Hur skiljer sig cykling i Japan och i Sverige?'])
v4(103, 'cykla-till-jobbet-i-stan', 'Cykla till jobbet i stan', '{町|まち}で{自転車|じてんしゃ}{通勤|つうきん}',
   'Lär dig prata om att cykla i en svensk stad och förstå var cyklar och bilar ska köra och vänta.',
   'スウェーデンの{町|まち}で{自転車|じてんしゃ}に{乗|の}ることについて{話|はな}し、{自転車|じてんしゃ}と{車|くるま}がどこを{走|はし}り、どこで{待|ま}つかが{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'trafik', 'cykel'])
