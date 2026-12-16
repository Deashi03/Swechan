import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När skuggor möts i rymden', [
 'Månen snurrar ett varv runt sig själv på samma tid som den går ett varv runt jorden. Därför ser vi alltid samma sida av månen. Den andra sidan kallas månens baksida, och den kunde ingen människa se förrän en farkost flög runt månen 1959.',
 'Ibland hamnar solen, månen och jorden på en rak linje. Om månen kommer mellan solen och jorden, blir det en solförmörkelse. Om jorden i stället kommer mellan solen och månen, faller jordens skugga på månen, och då blir det en månförmörkelse.',
 'Eftersom solen är så stor, får skuggan två delar. I mitten finns kärnskuggan, dit inget solljus når fram. Runt den finns halvskuggan, där bara en del av ljuset kommer fram. Den som står i månens kärnskugga ser en total solförmörkelse. Då täcker månen hela solskivan, och himlen blir mörk mitt på dagen. Bara då kan man se solens korona, den del av solens atmosfär som ligger längst ut, som ett vitt sken runt den svarta månen.',
 'Kärnskuggan är bara något hundratal kilometer bred. De flesta som ser en solförmörkelse står därför i halvskuggan och ser en partiell solförmörkelse, där månen bara täcker en del av solen. Ibland är månen lite längre bort än vanligt och ser mindre ut. Då kan den inte täcka hela solen, och solförmörkelsen blir ringformig. En lysande ring av solljus syns då runt månen. En sådan solförmörkelse kunde man se i Tokyo en morgon i maj 2012.',
 'Under en solförmörkelse får man aldrig titta direkt på solen utan särskilda glasögon. Ögonen kan skadas för alltid. En månförmörkelse är däremot ofarlig att titta på. Månen blir då ofta mörkt röd.'],
 [ch('q1', 'detail', 'Varför ser vi alltid samma sida av månen?', ['Månen snurrar ett varv på samma tid som den går runt jorden', 'Månens baksida är alltid mörk', 'Jorden står stilla', 'Månen snurrar inte alls'],
     'Månen snurrar ett varv runt sig själv på samma tid som den går ett varv runt jorden.', '{月|つき}は、{地球|ちきゅう}のまわりを{一周|いっしゅう}するのと{同|おな}じ{時間|じかん}で{一回|いっかい}{自転|じてん}するからです。'),
  ch('q2', 'detail', 'Vad händer vid en månförmörkelse?', ['Jordens skugga faller på månen', 'Månen kommer mellan solen och jorden', 'Månen täcker solskivan', 'Solens korona syns'],
     'Om jorden i stället kommer mellan solen och månen, faller jordens skugga på månen, och då blir det en månförmörkelse.', '{月食|げっしょく}では、{地球|ちきゅう}の{影|かげ}が{月|つき}にかかります。'),
  tf('q3', 'detail', 'Man kan se solens korona vid en partiell solförmörkelse.', False,
     'Bara då kan man se solens korona, den del av solens atmosfär som ligger längst ut, som ett vitt sken runt den svarta månen.', 'コロナが{見|み}えるのは、{月|つき}が{太陽|たいよう}を{完全|かんぜん}に{隠|かく}す{皆既日食|かいきにっしょく}のときだけです。'),
  ch('q4', 'inference', 'Varför ser de flesta bara en partiell solförmörkelse?', ['Kärnskuggan är smal, så de flesta står i halvskuggan', 'Månen är för liten', 'Solförmörkelser sker bara på natten', 'Halvskuggan är mörkare än kärnskuggan'],
     'De flesta som ser en solförmörkelse står därför i halvskuggan och ser en partiell solförmörkelse, där månen bara täcker en del av solen.', '{本影|ほんえい}はとても{狭|せま}いので、ほとんどの{人|ひと}は{半影|はんえい}の{中|なか}にいて{部分日食|ぶぶんにっしょく}を{見|み}ます。'),
  ch('q5', 'usage', 'Hur ser en ringformig solförmörkelse ut?', ['En lysande ring av solljus syns runt månen', 'Hela solen är svart', 'Månen blir röd', 'Solen ser ut som en halvmåne'],
     'En lysande ring av solljus syns då runt månen.', '{金環日食|きんかんにっしょく}では、{月|つき}の{周|まわ}りに{太陽|たいよう}の{光|ひかり}の{輪|わ}が{見|み}えます。')])
conv = ('Ni pratar om sol- och månförmörkelser.',
 ['Har du sett en solförmörkelse eller en månförmörkelse? Var var du då?', 'Varför tror du att människor förr blev rädda för förmörkelser?',
  'Skulle du resa långt för att se en total solförmörkelse? Varför?', 'Finns det gamla berättelser om förmörkelser i Japan?'])
fd(349, 'sol-och-manformorkelse', 'Sol- och månförmörkelse', '{日食|にっしょく}と{月食|げっしょく}',
   'Lär dig förklara hur sol- och månförmörkelser uppstår och beskriva skillnaden mellan olika slags solförmörkelser.',
   '{日食|にっしょく}と{月食|げっしょく}がどのように{起|お}こるかを{説明|せつめい}し、いろいろな{種類|しゅるい}の{日食|にっしょく}の{違|ちが}いを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'månen', 'solen'])
