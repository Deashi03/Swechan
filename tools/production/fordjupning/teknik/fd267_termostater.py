import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.nattsänkning.1', explanation={'sv': 'Nattsänkning betyder att termostaten är inställd på en lägre temperatur när alla sover, till exempel två grader lägre. På morgonen blir det varmt igen innan man går upp. Det sparar mest i hus som snabbt blir varma igen, men passar sämre med golvvärme, som tar lång tid att bli varm.',
 'ja': '「nattsänkning」は、みんなが{寝|ね}ている{間|あいだ}、サーモスタットをたとえば2{度|ど}{低|ひく}い{温度|おんど}に{設定|せってい}しておくことです。{朝|あさ}{起|お}きる{前|まえ}にまた{暖|あたた}かくなります。すぐに{暖|あたた}まる{家|いえ}ではいちばん{節約|せつやく}になりますが、{暖|あたた}まるのに{時間|じかん}がかかる{床暖房|ゆかだんぼう}にはあまり{向|む}きません。'})
reading = ('Den lilla apparaten som håller värmen', [
 'En termostat är en apparat som håller temperaturen jämn. Den finns i element, kylskåp, strykjärn och i hela uppvärmningssystem. Principen är alltid densamma: termostaten mäter temperaturen och jämför den med det värde man har ställt in.',
 'I äldre termostater sitter en bimetall. Den består av två tunna bitar av olika metaller som sitter ihop. När det blir varmt växer den ena metallen mer än den andra, och hela biten böjer sig. På så sätt kan den bryta strömmen när det blir för varmt och släppa på den igen när det har svalnat. Därför hör man ibland hur ett kylskåp slår till och sedan stängs av en stund senare. Samma princip skyddar många apparater mot överhettning.',
 'Moderna hus har ofta ett styrsystem med en liten dator. Då kan man ställa in olika temperaturer för olika tider. Med nattsänkning blir det till exempel två grader kallare på natten, och varmt igen innan familjen vaknar. En programmerbar termostat kan också sänka värmen när ingen är hemma.',
 'Många villor har en utegivare på husets norra sida. Den mäter temperaturen ute, så att värmen kan öka redan innan det blir kallt inne. Det är viktigt eftersom ett hus är trögt: det tar lång tid innan en ändring ute märks inne, och lika lång tid innan värmen hinner ikapp.',
 'Den som åker bort länge på vintern kan ställa termostaten på frostskydd. Då hålls bara några få grader värme i huset, men tillräckligt för att rören inte ska frysa sönder.'],
 [ch('q1', 'detail', 'Vad händer med en bimetall när den blir varm?', ['Den böjer sig', 'Den smälter', 'Den blir kallare', 'Den mäter utetemperaturen'],
     'När det blir varmt växer den ena metallen mer än den andra, och hela biten böjer sig.', '{温|あたた}まると{一方|いっぽう}の{金属|きんぞく}がもう{一方|いっぽう}より{大|おお}きく{伸|の}びるので、{全体|ぜんたい}が{曲|ま}がります。'),
  tf('q2', 'detail', 'Utegivaren sitter ofta på husets norra sida.', True,
     'Många villor har en utegivare på husets norra sida.', '{多|おお}くの{一戸建|いっこだ}てでは、{家|いえ}の{北側|きたがわ}に{屋外|おくがい}{温度|おんど}センサーが{付|つ}いています。'),
  ch('q3', 'usage', 'Vilket läge ska man välja när man åker bort länge på vintern?', ['Frostskydd', 'Nattsänkning', 'Överhettning', 'Utegivare'],
     'Den som åker bort länge på vintern kan ställa termostaten på frostskydd.', '{冬|ふゆ}に{長|なが}く{家|いえ}を{空|あ}けるときは、サーモスタットを{凍結|とうけつ}{防止|ぼうし}に{設定|せってい}できます。'),
  ch('q4', 'inference', 'Varför är det bra att värmen ökar redan innan det blir kallt inne?', ['Ett hus tar lång tid att värma upp', 'Termostaten går annars sönder', 'Bimetallen behöver vila', 'Elen är billigare på natten'],
     'Det är viktigt eftersom ett hus är trögt: det tar lång tid innan en ändring ute märks inne, och lika lång tid innan värmen hinner ikapp.', '{家|いえ}は{反応|はんのう}が{遅|おそ}いので、これは{大切|たいせつ}です。{外|そと}の{変化|へんか}が{中|なか}に{伝|つた}わるまでに{長|なが}い{時間|じかん}がかかり、{暖房|だんぼう}が{追|お}いつくまでにも{同|おな}じくらいかかります。'),
  tf('q5', 'inference', 'Med frostskydd blir det ungefär lika varmt som vanligt i huset.', False,
     'Då hålls bara några få grader värme i huset, men tillräckligt för att rören inte ska frysa sönder.', 'そのとき{家|いえ}の{中|なか}は{数度|すうど}の{暖|あたた}かさしか{保|たも}たれませんが、{管|かん}が{凍|こお}って{壊|こわ}れない{程度|ていど}には{十分|じゅうぶん}です。')])
conv = ('Ni pratar om värme och temperatur hemma.',
 ['Vilken temperatur har du hemma på natten?', 'Har du en termostat som du kan styra med mobilen?',
  'Skulle du vilja ha nattsänkning? Varför eller varför inte?', 'Vad gör man med värmen i ett hus i Japan när man åker bort på vintern?'])
fd(267, 'termostater', 'Termostater', 'サーモスタット',
   'Lär dig förklara hur en termostat fungerar och hur man kan ställa in värmen för att spara energi.',
   'サーモスタットのしくみと、エネルギーを{節約|せつやく}するために{暖房|だんぼう}をどう{設定|せってい}できるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'styrning'])
