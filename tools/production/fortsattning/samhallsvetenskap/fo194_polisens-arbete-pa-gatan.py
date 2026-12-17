import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.nykterhetskontroll.1', explanation={'sv': 'Vid en nykterhetskontroll stoppar polisen bilar, ofta många efter varandra. Den som kör får blåsa i ett litet rör, och då ser polisen om hen har alkohol i kroppen. Polisen får göra sådana kontroller även när de inte tror att någon särskild har druckit.',
    'ja': '{飲酒検問|いんしゅけんもん}では、{警察|けいさつ}が{車|くるま}を{次々|つぎつぎ}に{止|と}めます。{運転者|うんてんしゃ}が{小|ちい}さな{管|くだ}に{息|いき}を{吹|ふ}き{込|こ}むと、{体|からだ}にアルコールが{入|はい}っているかどうかがわかります。{特定|とくてい}の{人|ひと}が{飲|の}んだと{疑|うたが}う{理由|りゆう}がなくても、{警察|けいさつ}はこの{検問|けんもん}をすることができます。'})
reading = ('Polisen ute på gatan', [
 'Polisen har många olika uppgifter. En av de viktigaste är att upprätthålla allmän ordning, alltså att se till att människor kan vara ute på gator och torg utan att vara rädda. När poliserna är i tjänst har de uniform, så att alla kan se vilka de är.',
 'Ett vanligt sätt att arbeta är att patrullera. Poliserna går, cyklar eller kör runt i ett område. Att de syns ute på gatan kan i sig göra att färre brott begås, och de kan upptäcka problem tidigt.',
 'Polisen är inte ensam om att hålla ordning. På krogar och vid stora matcher arbetar ordningsvakter. En ordningsvakt är inte polis, men har fått rätt av polisen att till exempel be en person att lämna en plats.',
 'En annan uppgift är trafiken. Vid en trafikkontroll stoppar polisen bilar för att kontrollera förarna och bilarna. Vid en nykterhetskontroll får alla som kör förbi blåsa i ett litet rör, så att polisen ser om de har druckit alkohol.',
 'Polisen ska också skydda människor. Om någon är så berusad att hen inte kan ta hand om sig själv kan polisen omhänderta personen. Det är inte ett straff, utan ett skydd. Och när någon har blivit ett brottsoffer ska polisen ta emot anmälan och berätta var personen kan få stöd.'],
 [ch('q1', 'detail', 'Varför har poliserna uniform när de är i tjänst?', ['Så att alla kan se vilka de är', 'Så att de inte fryser', 'Så att ordningsvakterna kan hitta dem', 'Så att de kan blåsa i ett rör'],
     'När poliserna är i tjänst har de uniform, så att alla kan se vilka de är.', '{勤務中|きんむちゅう}の{警察官|けいさつかん}は、だれが{警察官|けいさつかん}かわかるように{制服|せいふく}を{着|き}ています。'),
  tf('q2', 'detail', 'En ordningsvakt är en polis.', False,
     'En ordningsvakt är inte polis, men har fått rätt av polisen att till exempel be en person att lämna en plats.', '{秩序監視員|ちつじょかんしいん}は{警察官|けいさつかん}ではありません。'),
  ch('q3', 'usage', 'Vad gör poliser som patrullerar?', ['Rör sig runt i ett område', 'Sitter på polisstationen', 'Dömer i domstolen', 'Arbetar på en krog'],
     'Poliserna går, cyklar eller kör runt i ett område.', '「patrullera」は、ある{地域|ちいき}を{回|まわ}ることです。'),
  tf('q4', 'inference', 'Att bli omhändertagen av polisen är ett straff.', False,
     'Det är inte ett straff, utan ett skydd.', '{警察|けいさつ}による{保護|ほご}は{罰|ばつ}ではなく、その{人|ひと}を{守|まも}るためのものです。'),
  ch('q5', 'inference', 'Varför kan det vara brottsförebyggande att polisen patrullerar?', ['Att polisen syns kan göra att färre brott begås', 'Poliserna stoppar alla bilar', 'Ordningsvakterna får mer makt', 'Brottsoffren får stöd'],
     'Att de syns ute på gatan kan i sig göra att färre brott begås, och de kan upptäcka problem tidigt.', '{警察|けいさつ}の{姿|すがた}が{見|み}えるだけで、{犯罪|はんざい}が{減|へ}ることがあります。')])
conv = ('Ni pratar om vad polisen gör i er stad och vad ni tycker att de borde göra mer av.',
 ['Har du sett poliser patrullera där du bor? Hur kändes det?', 'Är det bra att polisen får göra nykterhetskontroller utan att misstänka något?',
  'Vad tycker du är polisens viktigaste uppgift?', 'Hur skiljer sig polisens arbete i ditt land från i Sverige?'])
fo(194, 'polisens-arbete-pa-gatan', 'Polisens arbete på gatan', '{街|まち}での{警察|けいさつ}の{仕事|しごと}',
   'Lär dig beskriva vad polisen gör ute på gatan och hur polisen skyddar människor.',
   '{街|まち}で{警察|けいさつ}が{何|なに}をしているか、また{警察|けいさつ}がどのように{人|ひと}を{守|まも}っているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'polis'])
