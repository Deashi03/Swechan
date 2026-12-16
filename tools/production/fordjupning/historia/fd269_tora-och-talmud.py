import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Den skrivna texten och samtalet om den', [
 'I judendomen är Toran den viktigaste texten. Där finns berättelser om Abraham, Mose och folket i Egypten, men också många regler. De tio budorden är mest kända, men enligt traditionen innehåller Toran 613 bud. Många handlar om mat, om vilodagen och om hur man ska behandla andra människor.',
 'I synagogan läser man Toran ur en torarulle. Den är skriven för hand på pergament av en särskild skrivare, och det kan ta mer än ett år att skriva en enda rulle. När man inte läser ur torarullarna förvaras de i toraskåpet, som står vid den vägg som är vänd mot Jerusalem. Framför skåpet hänger ofta en lampa som alltid lyser.',
 'Under gudstjänsten sjunger kantorn bönerna, och församlingen sjunger med. En gammal judisk symbol är menoran, en ljusstake med sju armar. Enligt Bibeln stod en menora i templet i Jerusalem.',
 'Men Toran är inte alltid lätt att förstå. Vad betyder det till exempel att man ska vila på vilodagen? Får man laga mat? Får man gå långt? Under många hundra år diskuterade lärda män sådana frågor. Det de sa skrevs till slut ner i Talmud, för ungefär 1 500 år sedan.',
 'En sida i Talmud ser speciell ut. I mitten står en kort text, och runt den finns kommentarer från rabbiner från olika tider. Rabbinerna håller ofta inte med varandra, och båda svaren får stå kvar. Därför studerar man ofta Talmud två och två. Man läser, frågar och diskuterar, och samtalet blir en del av religionen.',
 ], [
  ch('q1', 'detail', 'Hur många bud innehåller Toran enligt traditionen?', ['613', '10', '108', '1 500'],
     'De tio budorden är mest kända, men enligt traditionen innehåller Toran 613 bud.', '{伝統|でんとう}によれば、トーラーには613の{戒律|かいりつ}があります。'),
  ch('q2', 'detail', 'Var förvaras torarullarna när man inte läser ur dem?', ['I toraskåpet', 'Under menoran', 'Hos kantorn', 'I Talmud'],
     'När man inte läser ur torarullarna förvaras de i toraskåpet, som står vid den vägg som är vänd mot Jerusalem.', '{読|よ}まないときは、エルサレムの{方|ほう}を{向|む}いた{壁|かべ}にあるトーラーの{櫃|ひつ}にしまっておきます。'),
  tf('q3', 'usage', 'Kantorn är den som skriver torarullen.', False,
     'Under gudstjänsten sjunger kantorn bönerna, och församlingen sjunger med.', 'カントルは{礼拝|れいはい}で{祈|いの}りを{歌|うた}う{人|ひと}で、{巻物|まきもの}を{書|か}く{人|ひと}ではありません。'),
  ch('q4', 'usage', 'Vad står runt texten i mitten på en sida i Talmud?', ['Kommentarer från rabbiner', 'De tio budorden', 'Bilder av menoran', 'Sånger för kantorn'],
     'I mitten står en kort text, och runt den finns kommentarer från rabbiner från olika tider.', '{真|ま}ん{中|なか}に{短|みじか}い{本文|ほんぶん}があり、そのまわりにさまざまな{時代|じだい}のラビの{注解|ちゅうかい}があります。'),
  tf('q5', 'inference', 'I Talmud finns det bara ett rätt svar på varje fråga.', False,
     'Rabbinerna håller ofta inte med varandra, och båda svaren får stå kvar.', 'ラビたちの{意見|いけん}はよく{分|わ}かれますが、どちらの{答|こた}えも{残|のこ}されています。'),
 ])
conv = ('Ni pratar om heliga texter och hur man läser dem.',
 ['Vilka gamla texter läser man fortfarande i Japan, i tempel eller i skolan?', 'Vad tycker du om att Talmud låter olika svar stå kvar?', 'Har du studerat något tillsammans med en vän? Hjälpte det?', 'Varför tror du att man fortfarande skriver torarullar för hand?'])
fd(269, 'tora-och-talmud', 'Tora och Talmud', 'トーラーとタルムード',
   'Lär dig berätta om Toran och Talmud och om hur man läser och diskuterar dem i synagogan. Du kan också förklara på svenska varför samtalet om texten är så viktigt i judendomen.',
   'トーラーとタルムードについて、またシナゴーグでそれらをどのように{読|よ}み、{議論|ぎろん}するかについて{説明|せつめい}できるようになります。また、ユダヤ{教|きょう}で{文章|ぶんしょう}について{話|はな}し{合|あ}うことがなぜ{大切|たいせつ}なのかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'judendom'])
