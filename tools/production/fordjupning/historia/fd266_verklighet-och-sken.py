import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kan vi lita på det vi ser?', [
 'En av filosofins äldsta frågor är om världen verkligen är så som den ser ut. Våra sinnen kan vara bedrägliga. En pinne i vatten ser böjd ut, och i en dröm tror vi att allt är verkligt tills vi vaknar.',
 'Platon berättade om detta i sin grottliknelse. Några människor sitter fast i en grotta och har aldrig sett något annat än skuggor på väggen. De tror att skuggorna är hela verkligheten. När en av dem kommer ut i solen blir det en vändpunkt i hans liv: han förstår att skuggorna bara var en avbild av något annat. Enligt Platon är tingen i vår värld på samma sätt avbilder av perfekta former i en idévärld, som man bara kan nå med tanken.',
 'Senare tänkare har gått ännu längre. Enligt idealismen består verkligheten i grunden av idéer och tankar, inte av materia. Kant menade på 1700-talet att vi bara kan veta hur saker visar sig för oss. Tinget i sig, alltså hur världen är utan våra sinnen, kan vi aldrig känna.',
 'I dag har frågan fått en ny form. Med datorer kan man göra en simulering som liknar verkligheten mycket, och några filosofer frågar på allvar om hela vår värld kan vara en simulering. Det låter som en film, men frågan är i grunden densamma som i Platons grotta.',
 'Vår verklighetsuppfattning påverkar också hur vi lever. Den som tror att världen bara är sken kan tycka att meningen med livet är att söka sanningen bakom den. Andra menar att vi ska leva i den värld vi har, även om vi aldrig kan veta allt om den.',
 ], [
  ch('q1', 'detail', 'Vad ser människorna i Platons grotta?', ['Skuggor på väggen', 'Solen', 'Perfekta former', 'En simulering'],
     'Några människor sitter fast i en grotta och har aldrig sett något annat än skuggor på väggen.', '{洞窟|どうくつ}に{閉|と}じ{込|こ}められた{人々|ひとびと}は、{壁|かべ}に{映|うつ}る{影|かげ}しか{見|み}たことがありません。'),
  ch('q2', 'usage', 'Vad är tingen i vår värld enligt Platon?', ['Avbilder av perfekta former', 'Tankar hos människan', 'Delar av en simulering', 'Skuggor av solen'],
     'Enligt Platon är tingen i vår värld på samma sätt avbilder av perfekta former i en idévärld, som man bara kan nå med tanken.', 'プラトンによれば、この{世界|せかい}の{物|もの}は、イデア{界|かい}にある{完全|かんぜん}な{形|かたち}の{写|うつ}しです。'),
  tf('q3', 'detail', 'Kant menade att vi kan veta hur tinget i sig är.', False,
     'Tinget i sig, alltså hur världen är utan våra sinnen, kan vi aldrig känna.', '{物自体|ものじたい}、つまり{感覚|かんかく}を{通|とお}さない{世界|せかい}の{姿|すがた}を、{私|わたし}たちは{決|けっ}して{知|し}ることができません。'),
  tf('q4', 'inference', 'Frågan om världen är en simulering liknar en mycket gammal fråga.', True,
     'Det låter som en film, men frågan är i grunden densamma som i Platons grotta.', '{映画|えいが}のように{聞|き}こえますが、{根本的|こんぽんてき}にはプラトンの{洞窟|どうくつ}と{同|おな}じ{問|と}いです。'),
  ch('q5', 'inference', 'Varför blir det en vändpunkt när mannen kommer ut ur grottan?', ['Han förstår att skuggorna inte var hela verkligheten', 'Han blir rädd för solen', 'Han glömmer grottan', 'Han hittar en simulering'],
     'När en av dem kommer ut i solen blir det en vändpunkt i hans liv: han förstår att skuggorna bara var en avbild av något annat.', '{外|そと}に{出|で}た{男|おとこ}は、{影|かげ}が{別|べつ}のものの{写|うつ}しにすぎなかったと{気|き}づきます。'),
 ])
conv = ('Ni pratar om verklighet, drömmar och sken.',
 ['Har du någon gång haft en dröm som kändes helt verklig?', 'Tror du att världen kan vara en simulering? Spelar det någon roll?', 'Vad tror du att Platon menar med att människorna i grottan inte vill lämna den?', 'Har du upplevt en vändpunkt som förändrade din syn på världen?'])
fd(266, 'verklighet-och-sken', 'Verklighet och sken', '{現実|げんじつ}と{見|み}かけ',
   'Lär dig berätta hur filosofer från Platon till i dag har frågat om världen är så som den ser ut. Du kan också diskutera på svenska om vi kan lita på våra sinnen.',
   'プラトンから{現代|げんだい}まで、{哲学者|てつがくしゃ}たちが「{世界|せかい}は{見|み}えるとおりなのか」とどう{問|と}うてきたかを{説明|せつめい}できるようになります。また、{自分|じぶん}の{感覚|かんかく}を{信|しん}じてよいのかを、スウェーデン{語|ご}で{議論|ぎろん}できるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi'])
