import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.självså-sig.1', examples=[
 {'sv': 'Ringblomman självsår sig varje år i trädgården.', 'ja': 'キンセンカは{毎年|まいとし}、{庭|にわ}で{自然|しぜん}に{種|たね}がこぼれて{生|は}えてきます。'},
 {'sv': 'Blommorna har självsått sig mellan stenarna.', 'ja': '{花|はな}が{石|いし}の{間|あいだ}に、こぼれ{種|だね}で{生|は}えてきました。'}],
 explanation={'sv': 'Att en växt självsår sig betyder att den sår sina egna frön. Fröna faller ner på marken på hösten, och nästa vår kommer nya plantor upp, ibland på helt nya ställen. Många blommor som bara lever ett år självsår sig gärna. Det kan vara trevligt, men vissa växter självsår sig så mycket att de blir ett problem.',
  'ja': '「självså sig」は、{植物|しょくぶつ}が{自分|じぶん}で{種|たね}をまくことです。{秋|あき}に{種|たね}が{地面|じめん}に{落|お}ちて、{次|つぎ}の{春|はる}に、{時|とき}にはまったく{新|あたら}しい{場所|ばしょ}に{新|あたら}しい{苗|なえ}が{出|で}てきます。{一年|いちねん}しか{生|い}きない{花|はな}の{多|おお}くは、よくこぼれ{種|だね}で{増|ふ}えます。{楽|たの}しいこともありますが、{増|ふ}えすぎて{困|こま}る{植物|しょくぶつ}もあります。'})
fix('s.rotskott.1', defSv='Ett nytt skott som växer upp från roten, en bit bort från den gamla plantan.')
fix('s.jordstam.1', explanation={'sv': 'En jordstam ser ut som en rot, men det är en stam som ligger under jorden. Den växer åt sidan och skjuter upp nya skott med jämna mellanrum. Så kan en enda växt bli en stor matta. Många sorters gräs sprider sig med jordstammar, och ingefära är också en jordstam.',
  'ja': '「jordstam（{地下茎|ちかけい}）」は{根|ね}のように{見|み}えますが、{土|つち}の{中|なか}にある{茎|くき}です。{横|よこ}に{伸|の}びて、ところどころで{新|あたら}しい{芽|め}を{出|だ}します。こうして{一株|ひとかぶ}の{植物|しょくぶつ}が{大|おお}きなじゅうたんのように{広|ひろ}がります。{多|おお}くの{種類|しゅるい}の{草|くさ}が{地下茎|ちかけい}で{広|ひろ}がり、ショウガも{地下茎|ちかけい}です。'})
fix('s.växtplats.1', explanation={'sv': 'Växtplats betyder platsen där en växt lever. När man beskriver en växtplats talar man om hur den ser ut: är det torrt eller blött, ljust eller mörkt, och vilken sorts jord finns där? Varje växt har sina egna krav, och därför hittar man olika växter på olika växtplatser. Ordet används i böcker om växter och i naturguider.',
  'ja': '「växtplats」は、{植物|しょくぶつ}が{生|い}きている{場所|ばしょ}のことです。{生育地|せいいくち}を{説明|せつめい}するときは、{乾|かわ}いているか{湿|しめ}っているか、{明|あか}るいか{暗|くら}いか、どんな{土|つち}があるかを{話|はな}します。{植物|しょくぶつ}にはそれぞれ{必要|ひつよう}な{条件|じょうけん}があるので、{場所|ばしょ}によって{違|ちが}う{植物|しょくぶつ}が{見|み}つかります。{植物|しょくぶつ}の{本|ほん}や{自然|しぜん}ガイドで{使|つか}われる{言葉|ことば}です。'})
reading = ('Hur växter sprider sig och klarar svåra platser', [
 'En växt kan inte gå någonstans. Ändå hittar växter vägar att sprida sig och att överleva på platser där livet är svårt. Forskare brukar skilja mellan två sätt att föröka sig: med frön och utan frön.',
 'Många blommor självsår sig. Fröna faller ner på marken, och nästa vår kommer nya plantor upp, ofta en bit bort från den gamla. Andra växter klarar sig utan frön. Asp och hallon skjuter rotskott, alltså nya skott som kommer upp från rötterna. Gräs sprider sig ofta med en jordstam, en stam som växer åt sidan under jorden. Potatisen sparar näring i en knöl, och varje knöl kan bli en ny planta.',
 'Varje art har sin egen växtplats. På torra platser växer suckulenter, som sparar vatten i tjocka blad eller stammar. Många växter i torka har också ett tjockt vaxskikt på bladen, som gör att vattnet inte avdunstar så lätt.',
 'Ljuset är lika viktigt som vattnet. Björk och tall är ljuskrävande och växer bäst på öppen mark. Vid havet måste växterna dessutom klara salt. Salttåliga växter kan ta upp vatten även när jorden är salt, och därför finns de också längs vägar som saltas på vintern.',
 'Människan har länge använt växter som medicin. Ett viktigt läkemedel mot cancer kommer till exempel från ett träd. Det kan ges före eller efter strålbehandling, när läkarna vill att tumören ska bli mindre.'],
 [ch('q1', 'detail', 'Hur sprider sig gräs ofta, enligt texten?', ['Med en jordstam', 'Med knölar', 'Med rotskott', 'Med frön som flyger'],
     'Gräs sprider sig ofta med en jordstam, en stam som växer åt sidan under jorden.', '{草|くさ}はよく、{土|つち}の{中|なか}を{横|よこ}に{伸|の}びる{地下茎|ちかけい}で{広|ひろ}がります。'),
  tf('q2', 'detail', 'Suckulenter sparar vatten i tjocka blad eller stammar.', True,
     'På torra platser växer suckulenter, som sparar vatten i tjocka blad eller stammar.', '{乾|かわ}いた{場所|ばしょ}には、{厚|あつ}い{葉|は}や{茎|くき}に{水|みず}をためる{多肉植物|たにくしょくぶつ}が{生|は}えます。'),
  ch('q3', 'usage', 'Vilket ord beskriver en växt som behöver mycket sol?', ['Ljuskrävande', 'Salttålig', 'Självsådd', 'Saftig'],
     'Björk och tall är ljuskrävande och växer bäst på öppen mark.', 'シラカバやマツは{光|ひかり}を{多|おお}く{必要|ひつよう}とし、{開|ひら}けた{土地|とち}でよく{育|そだ}ちます。'),
  tf('q4', 'inference', 'En potatis kan bli en ny planta utan frön.', True,
     'Potatisen sparar näring i en knöl, och varje knöl kan bli en ny planta.', 'じゃがいもは{塊茎|かいけい}に{栄養|えいよう}をため、その{塊茎|かいけい}から{新|あたら}しい{株|かぶ}ができます。{種|たね}は{要|い}りません。'),
  ch('q5', 'inference', 'Varför växer salttåliga växter längs vägar?', ['Vägarna saltas på vintern', 'Det är mycket ljust där', 'Jorden är blöt där', 'Människor sår dem där'],
     'Salttåliga växter kan ta upp vatten även när jorden är salt, och därför finns de också längs vägar som saltas på vintern.', '{冬|ふゆ}に{道路|どうろ}に{塩|しお}をまくので、{塩|しお}に{強|つよ}い{植物|しょくぶつ}が{道|みち}{沿|ぞ}いにも{生|は}えます。')])
conv = ('Ni pratar om växter i naturen och hemma.',
 ['Vilka växter har du hemma, och vilken växtplats tycker de om?', 'Har du sett växter som självsår sig eller sprider sig mycket i en trädgård?',
  'Vilka växter växer vid havet i Japan?', 'Vilka växter används som medicin i ditt land?'])
fd(394, 'vaxternas-spridning-och-anpassning', 'Växternas spridning och anpassning', '{植物|しょくぶつ}の{広|ひろ}がり{方|かた}と{適応|てきおう}',
   'Lär dig beskriva hur växter förökar sig med och utan frön och hur de klarar torka, skugga och salt på sin växtplats.',
   '{植物|しょくぶつ}が{種|たね}を{使|つか}って、または{種|たね}なしでどのように{増|ふ}えるか、そして{生育地|せいいくち}で{乾燥|かんそう}、{日陰|ひかげ}、{塩|しお}にどう{対応|たいおう}するかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['biologi', 'växter'])
