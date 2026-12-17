import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.hjärnstam.1', defSv='Den nedersta delen av hjärnan, som styr andning och hjärtslag.',
    defJa='{呼吸|こきゅう}や{心拍|しんぱく}をコントロールする、{脳|のう}のいちばん{下|した}の{部分|ぶぶん}。',
    explanation={'sv': 'Hjärnstammen sitter längst ner i hjärnan, nära nacken. Den styr sådant som vi inte tänker på, till exempel att andas, att hjärtat slår och att vi sover och vaknar. Den är alltså livsviktig.',
                 'ja': '「hjärnstam」は{首|くび}に{近|ちか}い、{脳|のう}のいちばん{下|した}にあります。{呼吸|こきゅう}・{心臓|しんぞう}の{拍動|はくどう}・{眠|ねむ}りと{目覚|めざ}めなど、{意識|いしき}しないことをコントロールしています。つまり{生|い}きるために{欠|か}かせません。'})
fix('s.förlamad.1', defSv='Som inte kan röra en del av kroppen, för att signalerna från hjärnan inte kommer fram.',
    defJa='{脳|のう}からの{信号|しんごう}が{届|とど}かず、{体|からだ}の{一部|いちぶ}を{動|うご}かせない。',
    explanation={'sv': 'Förlamad betyder att man inte kan röra en del av kroppen, till exempel benen eller ena sidan. Det beror på att hjärnan eller ryggen har skadats, så att signalerna från hjärnan inte kommer fram. Den som är förlamad i benen använder ofta rullstol. Man kan också säga att man är förlamad av rädsla, alltså inte kan röra sig.',
                 'ja': '「förlamad」は、{脚|あし}や{体|からだ}の{片側|かたがわ}など、{体|からだ}の{一部|いちぶ}を{動|うご}かせないことです。{脳|のう}や{背中|せなか}（{脊髄|せきずい}）が{傷|きず}ついて、{脳|のう}からの{信号|しんごう}が{届|とど}かないことが{原因|げんいん}です。{脚|あし}がまひしている{人|ひと}は{車|くるま}いすをよく{使|つか}います。「{恐怖|きょうふ}で{身|み}がすくむ」という{意味|いみ}でも{使|つか}います。'})
reading = ('Morfar och hjärnan', [
 'Morfar Lars är en glad och lite fyllig man på 72 år. En morgon i mars kunde han plötsligt inte prata ordentligt, och hans högra arm kändes tung. Mormor ringde 112 direkt.',
 'På sjukhuset fick familjen veta att han hade fått en stroke. Det var inte en hjärnblödning, utan en blodpropp. Läkarna kunde ta bort den snabbt. Ändå var hans högra arm förlamad de första veckorna.',
 'Barnbarnet Elin, femton år, ville förstå. Läkaren ritade en bild. – Storhjärnan är den största delen, där vi tänker och minns, sa han. Den har två hjärnhalvor. Den vänstra styr den högra sidan av kroppen, och därför blev det morfars högra arm.',
 '– Längst bak sitter lillhjärnan, som hjälper oss med balansen, fortsatte läkaren. Och längst ner sitter hjärnstammen, som styr andningen och hjärtat. Elin berättade att en kompis i hennes klass har epilepsi och att en annan fick hjärnskakning när han spelade fotboll.',
 '– Hjärnan är viktig att skydda, sa läkaren. Använd hjälm när du cyklar och åker skridskor. I dag tränar morfar med armen varje dag. Han kan skriva sitt namn igen, och han skämtar om att hans hjärna är lika bra som förut.'],
 [ch('q1', 'detail', 'Vilka tecken hade morfar en morgon i mars?', ['Han kunde inte prata ordentligt och armen kändes tung.', 'Han hade ont i magen.', 'Han hade feber.', 'Han kunde inte sova.'],
     'En morgon i mars kunde han plötsligt inte prata ordentligt, och hans högra arm kändes tung.', '{急|きゅう}にうまく{話|はな}せなくなり、{右腕|みぎうで}が{重|おも}く{感|かん}じました。'),
  tf('q2', 'detail', 'Morfar hade en hjärnblödning.', False,
     'Det var inte en hjärnblödning, utan en blodpropp.', '{脳出血|のうしゅっけつ}ではなく、{血栓|けっせん}でした。'),
  ch('q3', 'usage', 'Varför blev det morfars högra arm som blev förlamad?', ['Den vänstra hjärnhalvan styr den högra sidan av kroppen.', 'Han hade slagit armen.', 'Lillhjärnan var skadad.', 'Han hade epilepsi.'],
     'Den vänstra styr den högra sidan av kroppen, och därför blev det morfars högra arm.', '{左|ひだり}の{大脳半球|だいのうはんきゅう}が{体|からだ}の{右側|みぎがわ}を{動|うご}かしているからです。'),
  ch('q4', 'detail', 'Vad gör lillhjärnan enligt läkaren?', ['Den hjälper oss med balansen.', 'Den styr andningen.', 'Den hjälper oss att minnas.', 'Den styr hjärtat.'],
     '– Längst bak sitter lillhjärnan, som hjälper oss med balansen, fortsatte läkaren.', '{小脳|しょうのう}はバランスを{助|たす}けます。'),
  tf('q5', 'inference', 'Morfar har blivit mycket bättre.', True,
     'Han kan skriva sitt namn igen, och han skämtar om att hans hjärna är lika bra som förut.', 'また{自分|じぶん}の{名前|なまえ}を{書|か}けるようになり、{冗談|じょうだん}も{言|い}っています。')],
)
conv = ('Ni pratar om hjärnan och om att skydda den.',
 ['Vet du vad man ska göra om någon plötsligt inte kan prata ordentligt?', 'Använder du hjälm när du cyklar eller åker skridskor?',
  'Vad gör du för att hålla hjärnan i form?', 'Hur kan man stötta en släkting som har varit sjuk länge?'])
v4(86, 'hjarnans-delar-och-sjukdomar', 'Hjärnans delar och sjukdomar', '{脳|のう}の{部分|ぶぶん}と{病気|びょうき}',
   'Lär dig vad hjärnans delar heter och vad de gör, och berätta om sjukdomar och skador som kan drabba hjärnan.',
   '{脳|のう}の{各部分|かくぶぶん}の{名前|なまえ}と{働|はたら}きを{覚|おぼ}え、{脳|のう}に{起|お}こる{病気|びょうき}やけがについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kroppen', 'hälsa'],
   factSources=[('Den vänstra hjärnhalvan styr den högra sidan av kroppen och tvärtom.', '1177: Stroke', 'aldrig')])
