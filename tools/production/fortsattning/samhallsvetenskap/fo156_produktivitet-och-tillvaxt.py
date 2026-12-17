import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.småföretag.1', explanation={'sv': 'I ett småföretag arbetar få människor, i statistiken färre än femtio. De flesta företag i Sverige är småföretag. Många av dem har bara en eller två personer.',
    'ja': '{小|ちい}さな{会社|かいしゃ}で{働|はたら}く{人|ひと}は{少|すく}なく、{統計|とうけい}では50{人|にん}{未満|みまん}です。スウェーデンの{会社|かいしゃ}のほとんどは{小|ちい}さな{会社|かいしゃ}です。その{多|おお}くは1{人|ひとり}か2{人|ふたり}だけの{会社|かいしゃ}です。'})
fix('s.produktion.2', defSv='En film, något som visas på tv eller något som visas på en teater.',
    defJa='{作|つく}られた{映画|えいが}や、テレビや{劇場|げきじょう}で{見|み}せる{作品|さくひん}。')
fix('s.effektivisera.1', examples=[
    {'sv': 'Lagret effektiviserade arbetet med hjälp av datorer.', 'ja': '{倉庫|そうこ}はコンピューターを{使|つか}って{作業|さぎょう}を{効率化|こうりつか}しました。'},
    {'sv': 'Kommunen vill effektivisera sin verksamhet för att spara pengar.', 'ja': '{市|し}はお{金|かね}を{節約|せつやく}するために、{業務|ぎょうむ}を{効率化|こうりつか}したいと{考|かんが}えています。'}])
fix('s.globalisering.1', explanation={'sv': 'Globalisering betyder att världen hänger ihop mer och mer. Varor tillverkas i ett land och säljs i ett annat, företag finns i många länder och information sprids snabbt över hela jorden. Globaliseringen har gjort många varor billigare, men den har också gjort att jobb har flyttat mellan länder.',
    'ja': '「globalisering（グローバル{化|か}）」は、{世界|せかい}がますますつながっていくことです。ある{国|くに}で{作|つく}られた{商品|しょうひん}が{別|べつ}の{国|くに}で{売|う}られ、{会社|かいしゃ}は{多|おお}くの{国|くに}にあり、{情報|じょうほう}はすぐに{世界中|せかいじゅう}に{広|ひろ}がります。{多|おお}くの{商品|しょうひん}が{安|やす}くなった{一方|いっぽう}で、{仕事|しごと}が{国|くに}から{国|くに}へ{移|うつ}ることもありました。'})
reading = ('Hur ett land blir rikare', [
 'Ett vanligt sätt att mäta ett lands ekonomi är BNP, alltså värdet av alla varor och tjänster som produceras i landet under ett år. När BNP ökar talar man om tillväxt. För att jämföra länder räknar man ofta BNP per invånare.',
 'Tillväxt kan komma på två sätt. Fler människor kan arbeta, eller så kan varje person producera mer på samma tid. Det senare kallas att produktiviteten ökar. Under en lång tid är det framför allt högre produktivitet som gör ett land rikare.',
 'Hur kan man öka produktionen utan att arbeta fler timmar? Företag kan köpa bättre maskiner och effektivisera arbetet. Ett effektivt företag får mer gjort med mindre tid och pengar. Det gäller både storföretag och småföretag. Ett företag som blir mer effektivt kan sänka sina priser och öka sin marknadsandel.',
 'Globaliseringen har också påverkat tillväxten. När länder handlar mer med varandra kan varje land göra det som det är bäst på. Många varor har blivit billigare, men en del jobb har flyttat till länder där lönerna är lägre.',
 'Alla är inte överens om att tillväxt alltid är bra. Gröna partier frågar om ekonomin kan fortsätta att växa utan att skada naturen.'],
 [ch('q1', 'detail', 'Vad mäter BNP?', ['Värdet av allt som produceras i ett land under ett år', 'Hur många som arbetar i ett land', 'Hur mycket ett företag säljer', 'Lönerna i ett land'],
     'Ett vanligt sätt att mäta ett lands ekonomi är BNP, alltså värdet av alla varor och tjänster som produceras i landet under ett år.', 'BNP（GDP）は、ある{国|くに}で1{年間|ねんかん}に{生産|せいさん}されたすべての{商品|しょうひん}とサービスの{価値|かち}です。'),
  tf('q2', 'detail', 'Produktiviteten ökar när varje person producerar mer på samma tid.', True,
     'Fler människor kan arbeta, eller så kan varje person producera mer på samma tid.', '{同|おな}じ{時間|じかん}でより{多|おお}く{生産|せいさん}できれば、{生産性|せいさんせい}が{上|あ}がったことになります。'),
  ch('q3', 'usage', 'Vad gör ett företag som effektiviserar arbetet?', ['Får mer gjort med mindre tid och pengar', 'Arbetar fler timmar', 'Höjer alla priser', 'Säljer mindre'],
     'Ett effektivt företag får mer gjort med mindre tid och pengar.', '{効率化|こうりつか}とは、より{少|すく}ない{時間|じかん}とお{金|かね}でより{多|おお}くをすることです。'),
  ch('q4', 'inference', 'Varför kan ett mer effektivt företag öka sin marknadsandel?', ['Det kan sänka sina priser', 'Det blir ett storföretag', 'Det får hjälp av staten', 'Det slutar handla med andra länder'],
     'Ett företag som blir mer effektivt kan sänka sina priser och öka sin marknadsandel.', '{効率的|こうりつてき}になると{値段|ねだん}を{下|さ}げられるので、{客|きゃく}が{増|ふ}えます。'),
  tf('q5', 'inference', 'Enligt texten har globaliseringen bara haft goda följder.', False,
     'Många varor har blivit billigare, men en del jobb har flyttat till länder där lönerna är lägre.', '{商品|しょうひん}が{安|やす}くなった{一方|いっぽう}で、{仕事|しごと}が{給料|きゅうりょう}の{低|ひく}い{国|くに}へ{移|うつ}ることもありました。')])
conv = ('Ni diskuterar om ekonomin alltid måste växa.',
 ['Är BNP ett bra sätt att mäta hur bra människor har det? Varför eller varför inte?', 'Hur kan man arbeta mer effektivt i skolan eller på jobbet?',
  'Vad har globaliseringen betytt för ditt land?', 'Kan ekonomin växa utan att skada naturen?'])
fo(156, 'produktivitet-och-tillvaxt', 'Produktivitet och tillväxt', '{生産性|せいさんせい}と{経済成長|けいざいせいちょう}',
   'Lär dig förklara hur man mäter ett lands ekonomi och vad som får den att växa.',
   '{国|くに}の{経済|けいざい}をどう{測|はか}るか、また{何|なに}が{経済|けいざい}を{成長|せいちょう}させるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi'])
