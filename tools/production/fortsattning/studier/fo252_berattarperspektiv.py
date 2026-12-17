import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.ordlek.1', explanation={'sv': 'En ordlek bygger på att ett ord kan förstås på två sätt eller låter nästan som ett annat ord. Ordlekar är vanliga i slogans, rubriker och namn på butiker, eftersom de får oss att le och komma ihåg texten. En butik där man klipper håret kan till exempel heta ”Hårfint”, som både handlar om hår och betyder ’mycket noga’. Ordlekar är svåra att översätta till andra språk.',
    'ja': '「ordlek」は、{一|ひと}つの{言葉|ことば}に{二|ふた}つの{意味|いみ}があったり、{別|べつ}の{言葉|ことば}とほとんど{同|おな}じ{音|おと}だったりすることを{利用|りよう}したものです。{笑|わら}わせて{覚|おぼ}えてもらえるので、スローガン、{見出|みだ}し、{店|みせ}の{名前|なまえ}によく{使|つか}われます。たとえば{美容院|びよういん}の{名前|なまえ}「Hårfint」は、「hår（{髪|かみ}）」と、「とても{細|こま}かい・{微妙|びみょう}な」という{意味|いみ}の「hårfin」をかけています。{言葉遊|ことばあそ}びはほかの{言語|げんご}に{訳|やく}すのが{難|むずか}しいです。'})
fix('s.uppläsning.1', defSv='När någon läser en text högt för många som lyssnar, till exempel en poet som läser sina dikter.',
    defJa='{詩人|しじん}が{自分|じぶん}の{詩|し}を{読|よ}むなど、{誰|だれ}かが{大勢|おおぜい}の{聞|き}き{手|て}の{前|まえ}で{文章|ぶんしょう}を{声|こえ}に{出|だ}して{読|よ}むこと。',
    examples=[{'sv': 'Efter uppläsningen kunde alla som lyssnade ställa frågor.', 'ja': '{朗読会|ろうどくかい}の{後|あと}、{聞|き}いていた{人|ひと}はみんな{質問|しつもん}することができました。'},
    {'sv': 'Bokhandeln ordnar uppläsningar med nya författare varje månad.', 'ja': 'その{書店|しょてん}では、{毎月|まいつき}{新人作家|しんじんさっか}の{朗読会|ろうどくかい}を{開|ひら}いています。'}])
fix('s.läsa-upp.1', explanation={'sv': 'Att läsa upp är att läsa högt för någon: en lärare läser upp namn, en talare läser upp ett tal, och en telefon kan läsa upp ett sms när man kör bil. När det är en dator som läser upp används tekniken talsyntes. Läsa upp är motsatsen till att diktera: där blir tal till text, här blir text till tal.',
    'ja': '「läsa upp」は、{誰|だれ}かのために{声|こえ}に{出|だ}して{読|よ}むことです。{先生|せんせい}が{名前|なまえ}を{読|よ}み{上|あ}げたり、{話|はな}し{手|て}が{原稿|げんこう}を{読|よ}み{上|あ}げたり、{運転中|うんてんちゅう}に{電話|でんわ}がSMSを{読|よ}み{上|あ}げたりします。コンピューターが{読|よ}み{上|あ}げるときは、「talsyntes（{音声合成|おんせいごうせい}）」という{技術|ぎじゅつ}が{使|つか}われます。「diktera」の{反対|はんたい}で、「diktera」は{声|こえ}が{文字|もじ}になり、「läsa upp」は{文字|もじ}が{声|こえ}になります。'})
fix('s.läsa-upp.2', examples=[{'sv': 'Han läser upp matten på vuxenutbildningen.', 'ja': '{彼|かれ}は{成人教育|せいじんきょういく}で{数学|すうがく}の{成績|せいせき}を{上|あ}げるために{勉強|べんきょう}しています。'}])

reading = ('Halims dagbok', [
 'Kenji går i en bokcirkel på biblioteket. Den här månaden läser gruppen Ett öga rött av Jonas Hassen Khemiri. Bibliotekarien Ingrid börjar med en fråga om berättarperspektivet: vem berättar, och ur vems perspektiv ser vi det som händer?',
 'Boken är skriven som en dagbok, och berättaren är tonåringen Halim. Han är en jagberättare: han skriver ”jag”, och vi ser allt inifrån, genom hans ögon. Kenji tycker att det är svårt men roligt, eftersom Halim skriver på sin egen svenska.',
 'Ingrid jämför med en allvetande berättare, som vet vad alla personer tänker och känner. En sådan berättare berättar ofta i tredje person och kan växla mellan olika personer. I Halims dagbok får vi bara hans synvinkel. Vi hör hans inre monolog, men vi vet aldrig säkert vad pappan tänker.',
 'Naoko säger att man inte alltid kan lita på Halim som berättare. Han tror att han förstår allt, men läsaren ser mer än han. Små detaljer avslöjar dolda känslor, till exempel att han saknar sin mamma.',
 'Kenji berättar att många japanska romaner också har en jagberättare, och att japanskan har flera olika ord för ”jag”. Valet av ord säger mycket om berättaren. – Precis som Halims egen svenska, säger Ingrid.',
 'Innan de går hem berättar Ingrid att biblioteket ordnar en uppläsning nästa månad. En poet ska läsa upp dikter ur sin nya bok, och en musiker har tonsatt några av dem. – Det blir många ordlekar, säger hon. Kenji skrattar. Ordlekar är det svåraste av allt på ett nytt språk.',
 ], [
 ch('q1', 'detail', 'Hur är boken Ett öga rött skriven?', ['Som en dagbok', 'Som en serie brev', 'Som ett brev till en vän', 'Som en tidningsartikel'],
    'Boken är skriven som en dagbok, och berättaren är tonåringen Halim.',
    '{日記|にっき}の{形|かたち}で{書|か}かれていて、{語|かた}り{手|て}は{十代|じゅうだい}のハリムです。', correct=1),
 ch('q2', 'usage', 'Vad är typiskt för en allvetande berättare?', ['Den vet vad alla personer tänker och känner', 'Den skriver alltid ”jag”', 'Den är yngst i boken', 'Den vet mindre än läsaren'],
    'Ingrid jämför med en allvetande berättare, som vet vad alla personer tänker och känner.',
    '{全知|ぜんち}の{語|かた}り{手|て}は、すべての{人物|じんぶつ}が{何|なに}を{考|かんが}え、どう{感|かん}じているかを{知|し}っています。', correct=1),
 ch('q3', 'inference', 'Varför kan man inte alltid lita på Halim som berättare, enligt Naoko?', ['Läsaren förstår mer än Halim själv', 'Halim ljuger hela tiden för sin pappa', 'Halim skriver mycket kort', 'Halim berättar om andra personer'],
    'Han tror att han förstår allt, men läsaren ser mer än han.',
    'ハリムは{自分|じぶん}がすべてわかっていると{思|おも}っていますが、{読者|どくしゃ}には{彼|かれ}より{多|おお}くのことが{見|み}えています。', correct=2),
 tf('q4', 'detail', 'I dagboken får läsaren veta exakt vad Halims pappa tänker.', False,
    'Vi hör hans inre monolog, men vi vet aldrig säkert vad pappan tänker.',
    '{父親|ちちおや}が{何|なに}を{考|かんが}えているかは、はっきりとはわかりません。'),
 tf('q5', 'detail', 'Kenji säger att japanskan har flera ord för ”jag”.', True,
    'Kenji berättar att många japanska romaner också har en jagberättare, och att japanskan har flera olika ord för ”jag”.',
    '{日本語|にほんご}には「{私|わたし}」を{表|あらわ}す{言葉|ことば}がいくつもある、とケンジは{言|い}います。'),
 ])
conv = ('Ni pratar om vem som berättar i böcker och filmer som ni tycker om.', ['Läser du helst böcker med en jagberättare eller en allvetande berättare? Varför?', 'Tänk på en saga du kan. Hur skulle den bli ur en annan persons perspektiv?', 'Har du läst en bok där du inte litade på berättaren?', 'Hur visar japanska romaner vem som berättar?'])
fo(252, 'berattarperspektiv', 'Berättarperspektiv', '{語|かた}りの{視点|してん}',
   'Du lär dig tala om vem som berättar en historia: skillnaden mellan en jagberättare och en allvetande berättare, hur perspektivet styr vad läsaren får veta och hur man diskuterar det i en bokcirkel.',
   '{物語|ものがたり}を{誰|だれ}が{語|かた}っているかについて{話|はな}す{方法|ほうほう}：{一人称|いちにんしょう}の{語|かた}り{手|て}と{全知|ぜんち}の{語|かた}り{手|て}の{違|ちが}い、{視点|してん}によって{読者|どくしゃ}が{知|し}ることがどう{変|か}わるか、そしてそれを{読書会|どくしょかい}でどう{話|はな}し{合|あ}うかを{学|まな}びます。',
   'B2', reading, conv, tags=['litteratur', 'läsa', 'berättande'], factSources=[{'text': 'Ett öga rött är en roman av Jonas Hassen Khemiri från 2003, skriven som tonåringen Halims dagbok.', 'source': 'Nationalencyklopedin, uppslagsordet Jonas Hassen Khemiri', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
