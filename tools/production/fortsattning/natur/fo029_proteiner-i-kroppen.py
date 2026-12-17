import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.syrebrist.1', explanation={
 'sv': 'Syrebrist betyder att det finns för lite syre. Högt upp i bergen är lufttrycket lägre, så man får mindre syre varje gång man andas in än nere vid havet. Kroppen kan anpassa sig om man går upp långsamt, men syrebrist kan också vara farligt.',
 'ja': '「syrebrist」は、{酸素|さんそ}が{少|すく}なすぎることです。{高|たか}い{山|やま}では{気圧|きあつ}が{低|ひく}いので、{息|いき}を{吸|す}うたびに{取|と}り{込|こ}む{酸素|さんそ}が{海|うみ}の{近|ちか}くより{少|すく}なくなります。ゆっくり{登|のぼ}れば{体|からだ}は{慣|な}れていきますが、{酸素不足|さんそぶそく}は{危険|きけん}なこともあります。'})
fix('s.mjölksyra.1',
 defSv='En svag syra som bildas när bakterier gör mjölk sur. Den bildas också i musklerna vid hårt arbete.',
 defJa='{細菌|さいきん}が{牛乳|ぎゅうにゅう}を{酸|す}っぱくするときにできる{弱|よわ}い{酸|さん}。{激|はげ}しい{運動|うんどう}をしたときには{筋肉|きんにく}の{中|なか}にもできる。',
 examples=[{'sv': 'Mjölksyran gör att gammal mjölk smakar surt.', 'ja': '{古|ふる}くなった{牛乳|ぎゅうにゅう}が{酸|す}っぱいのは{乳酸|にゅうさん}のためです。'}])
fix('s.ribosom.1', explanation={
 'sv': 'Ribosomer är cellens små proteinfabriker. De är så små att man inte kan se dem i ett vanligt mikroskop. En ribosom läser en kopia av en liten del av arvsmassan och sätter fast en aminosyra i taget vid kedjan, tills proteinet är färdigt. Både eukaryoter och bakterier har ribosomer.',
 'ja': 'リボソームは{細胞|さいぼう}の{小|ちい}さなたんぱく{質|しつ}{工場|こうじょう}です。ふつうの{顕微鏡|けんびきょう}では{見|み}えないほど{小|ちい}さいです。リボソームは{遺伝情報|いでんじょうほう}の{一部|いちぶ}のコピーを{読|よ}み、たんぱく{質|しつ}ができあがるまで、アミノ{酸|さん}を{一|ひと}つずつ{鎖|くさり}につなげていきます。{真核生物|しんかくせいぶつ}にも{細菌|さいきん}にもリボソームがあります。'})
fix('s.enzym.1',
 examples=[{'sv': 'Enzymer i magen bryter ner maten.', 'ja': '{胃|い}の{中|なか}の{酵素|こうそ}が{食|た}べ{物|もの}を{分解|ぶんかい}します。'},
  {'sv': 'Det finns enzymer redan i munnen.', 'ja': '{口|くち}の{中|なか}にも、もう{酵素|こうそ}があります。'}],
 explanation={
 'sv': 'Enzymer är ämnen som kroppen gör och som får saker att hända snabbare, till exempel att maten bryts ner i små delar. Det finns enzymer i munnen, i magen och i tarmen. Man ser också ordet på tvättmedel, där enzymer hjälper till att ta bort fläckar. Ordet används mest i biologi och kemi.',
 'ja': '「enzym」は{体|からだ}がつくる{物質|ぶっしつ}で、{食|た}べ{物|もの}を{小|ちい}さく{分解|ぶんかい}するなど、{物事|ものごと}を{早|はや}く{進|すす}めます。{口|くち}・{胃|い}・{腸|ちょう}に{酵素|こうそ}があります。{洗剤|せんざい}にも「enzym」と{書|か}いてあり、しみを{落|お}とすのを{助|たす}けます。おもに{生物|せいぶつ}や{化学|かがく}で{使|つか}う{言葉|ことば}です。'})
fix('s.antikropp.1',
 examples=[{'sv': 'Efter sjukdomen har kroppen antikroppar.', 'ja': '{病気|びょうき}のあと、{体|からだ}には{抗体|こうたい}があります。'},
  {'sv': 'Kroppen bildar antikroppar mot viruset.', 'ja': '{体|からだ}はそのウイルスに{対|たい}する{抗体|こうたい}をつくります。'}],
 explanation={
 'sv': 'En antikropp är ett litet ämne som kroppen gör när den har mött ett visst virus eller en viss bakterie. Antikroppen passar bara på just den sorten, ungefär som en nyckel i ett lås, och hjälper kroppen att ta bort den. Därför blir man ofta inte sjuk igen av samma virus.',
 'ja': '「antikropp」は、ある{特定|とくてい}のウイルスや{細菌|さいきん}に{出会|であ}ったときに{体|からだ}がつくる{小|ちい}さな{物質|ぶっしつ}です。{鍵|かぎ}と{錠|じょう}のように、その{種類|しゅるい}にだけぴったり{合|あ}い、{体|からだ}がそれを{取|と}り{除|のぞ}くのを{助|たす}けます。そのため、{同|おな}じウイルスでは{二度目|にどめ}は{病気|びょうき}にならないことが{多|おお}いのです。'})
fix('s.keratin.1', explanation={
 'sv': 'Keratin är ett protein som gör hår, naglar och det översta lagret av huden hårt och starkt. Hos djur finns det också i horn, klor och fjädrar. Hår och naglar består av döda celler fyllda med keratin, och därför gör det inte ont att klippa dem.',
 'ja': 'ケラチンは、{髪|かみ}、{爪|つめ}、{皮膚|ひふ}のいちばん{外側|そとがわ}の{層|そう}を{硬|かた}く{丈夫|じょうぶ}にするたんぱく{質|しつ}です。{動物|どうぶつ}では{角|つの}、かぎ{爪|づめ}、{羽|はね}にもあります。{髪|かみ}や{爪|つめ}はケラチンでいっぱいの{死|し}んだ{細胞|さいぼう}なので、{切|き}っても{痛|いた}くないのです。'})
fix('s.kollagen.1',
 examples=[{'sv': 'När man blir äldre gör kroppen mindre kollagen.', 'ja': '{年|とし}をとると、{体|からだ}がつくるコラーゲンは{少|すく}なくなります。'},
  {'sv': 'Huden och senorna innehåller mycket kollagen.', 'ja': '{皮膚|ひふ}や{腱|けん}にはコラーゲンがたくさん{含|ふく}まれています。'}],
 explanation={
 'sv': 'Kollagen är det vanligaste proteinet i kroppen. Det finns i huden, senorna, brosket och skelettet och fungerar som starka trådar som håller ihop vävnaderna. När man blir äldre minskar kollagenet, och huden blir tunnare och mindre mjuk.',
 'ja': 'コラーゲンは、{体|からだ}の{中|なか}でいちばん{多|おお}いたんぱく{質|しつ}です。{皮膚|ひふ}、{腱|けん}、{軟骨|なんこつ}、{骨|ほね}にあり、{組織|そしき}をつなぎとめる{丈夫|じょうぶ}な{糸|いと}のように{働|はたら}きます。{年|とし}をとるとコラーゲンが{減|へ}り、{皮膚|ひふ}は{薄|うす}く、やわらかさがなくなっていきます。'})
reading = ('Proteinerna som bygger kroppen', [
 'Proteiner är några av kroppens viktigaste ämnen. Ett protein är en lång kedja av små molekyler som kallas aminosyror. Det finns 20 olika aminosyror, och ordningen mellan dem bestämmer vilket protein det blir och hur det fungerar.',
 'När cellen bygger ett protein kallas det proteinsyntes. Hur proteinet ska se ut står i arvsmassan i cellkärnan. Cellen gör en kopia av den del som behövs. Kopian går ut till en ribosom, som läser den och sätter ihop aminosyrorna i rätt ordning.',
 'Kroppen har tusentals olika proteiner med olika uppgifter. Keratin gör hår och naglar hårda, och kollagen håller ihop huden och senorna. Ett enzym är ett protein som får kemiska reaktioner att gå snabbare, till exempel när maten bryts ner. En antikropp är ett protein som känner igen ett virus eller en bakterie.',
 'Musklerna består också till stor del av protein. När man tränar styrka och äter tillräckligt med protein kan muskelmassan öka. Om man inte tränar minskar den, särskilt när man blir äldre.',
 'För att arbeta behöver musklerna syre. Vid mycket hårt arbete räcker syret inte till, och musklerna får syrebrist. Då bildas mjölksyra, och benen känns tunga. Efter en stund med lugn andning blir det bättre igen.'],
 [ch('q1', 'detail', 'Vad bestämmer vilket protein det blir?', ['Ordningen mellan aminosyrorna', 'Hur stor cellen är', 'Hur mycket syre det finns', 'Vilken färg cellkärnan har'],
     'Det finns 20 olika aminosyror, och ordningen mellan dem bestämmer vilket protein det blir och hur det fungerar.', 'アミノ{酸|さん}の{並|なら}ぶ{順番|じゅんばん}で、どのたんぱく{質|しつ}になるかが{決|き}まります。'),
  ch('q2', 'usage', 'Vad gör en ribosom?', ['Den sätter ihop aminosyror till ett protein', 'Den bryter ner maten', 'Den känner igen virus', 'Den gör håret hårt'],
     'Kopian går ut till en ribosom, som läser den och sätter ihop aminosyrorna i rätt ordning.', 'リボソームはコピーを{読|よ}んで、アミノ{酸|さん}を{正|ただ}しい{順番|じゅんばん}につなげます。'),
  tf('q3', 'detail', 'Ett enzym är ett protein.', True,
     'Ett enzym är ett protein som får kemiska reaktioner att gå snabbare, till exempel när maten bryts ner.', '{酵素|こうそ}は、{化学反応|かがくはんのう}を{速|はや}めるたんぱく{質|しつ}です。'),
  tf('q4', 'inference', 'Muskelmassan ökar av sig själv när man blir äldre.', False,
     'Om man inte tränar minskar den, särskilt när man blir äldre.', '{年|とし}をとると、トレーニングをしなければ{筋肉量|きんにくりょう}は{減|へ}ります。'),
  ch('q5', 'inference', 'Varför bildas mjölksyra vid mycket hårt arbete?', ['Musklerna får för lite syre', 'Musklerna får för mycket protein', 'Kroppen bildar antikroppar', 'Huden förlorar kollagen'],
     'Vid mycket hårt arbete räcker syret inte till, och musklerna får syrebrist.', '{激|はげ}しい{運動|うんどう}では{酸素|さんそ}が{足|た}りなくなり、{乳酸|にゅうさん}ができるからです。')])
conv = ('Ni pratar om protein, mat och träning.',
 ['Vilken mat med mycket protein äter du ofta?', 'Har du känt mjölksyra i benen? När?',
  'Varför tror du att många köper produkter med kollagen?', 'Hur tränar du för att behålla din muskelmassa?'])
fo(29, 'proteiner-i-kroppen', 'Proteiner i kroppen', '{体|からだ}の{中|なか}のたんぱく{質|しつ}',
   'Lär dig förklara hur cellen bygger proteiner, vilka uppgifter olika proteiner har i kroppen och vad som händer i musklerna vid hårt arbete.',
   '{細胞|さいぼう}がたんぱく{質|しつ}をどのようにつくるか、{体|からだ}の{中|なか}でいろいろなたんぱく{質|しつ}がどんな{働|はたら}きをするか、そして{激|はげ}しい{運動|うんどう}のとき{筋肉|きんにく}で{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'kroppen'])
