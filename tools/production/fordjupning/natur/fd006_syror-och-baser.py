import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Syror och baser omkring oss', [
 'I kemin delar man ofta in ämnen i syror och baser. En syra är ett ämne som ger ifrån sig vätejoner när det löses i vatten. Ju fler vätejoner det finns i en lösning, desto surare är den. En bas gör tvärtom: den tar upp vätejoner. Många baser ger också hydroxidjoner i vatten.',
 'När man blandar en syra och en bas kan en vätejon och en hydroxidjon tillsammans bli vatten. Om det finns lagom mycket av båda blir lösningen neutral, alltså inte sur alls. Samtidigt bildas ett salt. Vanligt salt, som man saltar vägarna med på vintern, kan bildas av en syra och en bas.',
 'Syror finns på många ställen i vardagen. Citronsyra finns i citroner och ger dem deras sura smak. Man kan köpa citronsyra som ett vitt pulver och använda den för att ta bort kalk i en vattenkokare. Vinäger är också en syra. Förr konserverade man gurka och annan mat i vinäger, eftersom bakterier har svårt att växa där det är surt.',
 'Många rengöringsmedel är i stället baser. Lösningar med baser känns hala, som tvål, och de är bra på att lösa upp fett. Starka syror och starka baser kan båda skada huden, så man ska använda handskar när man arbetar med dem.',
 'Syror och baser märks också i trädgården. Hortensian är en buske med stora bollar av blommor. I sur jord blir blommorna ofta blå, och i jord som inte är sur blir de rosa. Även lukter har med kemi att göra: när en syra reagerar med en alkohol bildas ofta ämnen med en söt doft av frukt.'],
 [ch('q1', 'detail', 'Vad gör en bas med vätejoner?', ['Den tar upp dem', 'Den ger ifrån sig dem', 'Den gör dem surare', 'Den gör dem till fett'],
     'En bas gör tvärtom: den tar upp vätejoner.', '{塩基|えんき}は{酸|さん}とは{逆|ぎゃく}に、{水素|すいそ}イオンを{受|う}け{取|と}ります。'),
  tf('q2', 'detail', 'Hortensians blommor blir ofta blå i sur jord.', True,
     'I sur jord blir blommorna ofta blå, och i jord som inte är sur blir de rosa.', '{酸性|さんせい}の{土|つち}ではアジサイの{花|はな}はよく{青|あお}くなり、そうでない{土|つち}ではピンクになります。'),
  ch('q3', 'usage', 'Vilket ord passar? Förr … man gurka i vinäger för att den skulle hålla länge.', ['konserverade', 'tvättade', 'löste', 'smakade'],
     'Förr konserverade man gurka och annan mat i vinäger, eftersom bakterier har svårt att växa där det är surt.', '「konservera」は、{食|た}べ{物|もの}を{長|なが}くもつようにすることです。{昔|むかし}はきゅうりなどを{酢|す}に{漬|つ}けて{保存|ほぞん}しました。'),
  tf('q4', 'inference', 'Mat i vinäger håller länge, eftersom det är surt där.', True,
     'Förr konserverade man gurka och annan mat i vinäger, eftersom bakterier har svårt att växa där det är surt.', '{酸|す}っぱいところでは{細菌|さいきん}が{増|ふ}えにくいので、{酢|す}に{漬|つ}けた{食|た}べ{物|もの}は{長|なが}くもちます。'),
  ch('q5', 'inference', 'Varför ska man använda handskar när man arbetar med starka syror och baser?', ['De kan skada huden', 'De luktar illa', 'De gör händerna blå', 'De blir till salt på huden'],
     'Starka syror och starka baser kan båda skada huden, så man ska använda handskar när man arbetar med dem.', '{強|つよ}い{酸|さん}も{強|つよ}い{塩基|えんき}も{皮膚|ひふ}を{傷|いた}めることがあるので、{手袋|てぶくろ}を{使|つか}います。')])
conv = ('Ni pratar om syror och baser som ni använder hemma.',
 ['Vilka sura saker äter eller dricker du ofta?', 'Vilka rengöringsmedel har du hemma, och vad använder du dem till?',
  'Hur konserverar man mat i Japan, till exempel grönsaker?', 'Vilka dofter tycker du om, och vilka tycker du inte om?'])
fd(6, 'syror-och-baser', 'Syror och baser', '{酸|さん}と{塩基|えんき}',
   'Lär dig förklara vad som skiljer en syra från en bas, vad som händer när de blandas och var man möter dem i vardagen, i köket och i trädgården.',
   '{酸|さん}と{塩基|えんき}の{違|ちが}い、{混|ま}ぜたときに{起|お}こること、そして{日常生活|にちじょうせいかつ}や{台所|だいどころ}、{庭|にわ}で{出会|であ}う{酸|さん}と{塩基|えんき}について{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kemi', 'syror och baser'])
