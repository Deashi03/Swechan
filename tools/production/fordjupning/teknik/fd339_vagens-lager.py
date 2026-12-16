import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.slitlager.1', explanation={
 'sv': 'Slitlagret är den svarta ytan av asfalt som man ser när man kör på vägen. Dubbdäck och tunga lastbilar nöter på det, så det måste läggas om oftare än lagren under. Bärlagret ligger under slitlagret och ska bära tyngden, medan slitlagret ska tåla att däcken nöter på det och ge däcken bra grepp.',
 'ja': '{表層|ひょうそう}は、{道路|どうろ}を{走|はし}るときに{見|み}える{黒|くろ}いアスファルトの{面|めん}です。スパイクタイヤや{重|おも}いトラックがすり{減|へ}らすので、{下|した}の{層|そう}より{頻繁|ひんぱん}に{敷|し}き{直|なお}す{必要|ひつよう}があります。「bärlager（{上層路盤|じょうそうろばん}）」は{表層|ひょうそう}の{下|した}にあって{重|おも}さを{支|ささ}えますが、{表層|ひょうそう}はタイヤによるすり{減|へ}りに{耐|た}え、タイヤがよく{路面|ろめん}をとらえるようにする{役目|やくめ}です。'})
fix('s.bärlager.1', examples=[
 {'sv': 'Bärlagret måste vara tjockt där bussarna kör.', 'ja': 'バスが{走|はし}る{場所|ばしょ}では、{上層路盤|じょうそうろばん}を{厚|あつ}くしなければなりません。'},
 {'sv': 'Arbetarna packade bärlagren innan asfalten kom.', 'ja': '{作業員|さぎょういん}たちは、アスファルトを{敷|し}く{前|まえ}に{上層路盤|じょうそうろばん}を{締|し}め{固|かた}めました。'}],
 explanation={
 'sv': 'Bärlagret är vägens ”rygg”. Det ligger direkt under slitlagret och tar emot tyngden från bilar och lastbilar. Om bärlagret är för tunt eller blött kommer det sprickor och gropar i asfalten. Slitlagret ovanför ska tåla däcken, och lagret under bärlagret är grövre och tjockare.',
 'ja': '{上層路盤|じょうそうろばん}は{道路|どうろ}の「{背骨|せぼね}」です。{表層|ひょうそう}のすぐ{下|した}にあり、{車|くるま}やトラックの{重|おも}さを{受|う}け{止|と}めます。{薄|うす}すぎたり{水|みず}を{含|ふく}んでいたりすると、アスファルトにひびや{穴|あな}ができます。{上|うえ}の「slitlager（{表層|ひょうそう}）」はタイヤに{耐|た}えるための{層|そう}で、{上層路盤|じょうそうろばん}の{下|した}の{層|そう}はもっと{粗|あら}くて{厚|あつ}い{層|そう}です。'})
fix('s.slänt.1', defSv='Den sluttande marken vid sidan av en väg eller en järnväg.',
 defJa='{道路|どうろ}や{線路|せんろ}の{横|よこ}にある{傾|かたむ}いた{地面|じめん}。',
 examples=[
 {'sv': 'Slänten ner från vägen är full av blommor.', 'ja': '{道路|どうろ}から{下|くだ}る{斜面|しゃめん}には{花|はな}がたくさん{咲|さ}いています。'},
 {'sv': 'Bilen gled av vägen och hamnade i slänten.', 'ja': '{車|くるま}は{道路|どうろ}から{滑|すべ}り{落|お}ちて、{斜面|しゃめん}で{止|と}まりました。'}],
 explanation={
 'sv': 'En slänt är den sneda kanten mellan vägen och marken bredvid. Vid motorvägar är slänterna ofta flacka, så att det inte blir en svår olycka om en bil kör av vägen. En backe är något annat: det är en väg eller mark som går uppåt, som man går eller cyklar i.',
 'ja': '{法面|のりめん}は、{道路|どうろ}と{横|よこ}の{地面|じめん}の{間|あいだ}にある{傾|かたむ}いた{部分|ぶぶん}です。{高速道路|こうそくどうろ}の{法面|のりめん}は、{車|くるま}が{道|みち}から{外|はず}れても{大|おお}きな{事故|じこ}にならないように、ゆるやかなことが{多|おお}いです。「backe（{坂|さか}）」は{別|べつ}のもので、{歩|ある}いたり{自転車|じてんしゃ}で{登|のぼ}ったりする{上|のぼ}り{坂|ざか}の{道|みち}や{土地|とち}のことです。'})
fix('s.dränera.1', defSv='Få vatten att rinna bort från mark, till exempel med rör i jorden.',
 defJa='{地中|ちちゅう}の{管|くだ}などを{使|つか}って、{土地|とち}から{水|みず}を{取|と}り{除|のぞ}く。',
 explanation={
 'sv': 'Att dränera betyder att få bort vatten som annars blir kvar i marken. På en åker lägger man rör i jorden, så att vattnet rinner bort. Lerjord behöver ofta dräneras, eftersom leran är tät och håller kvar vattnet. Man dränerar också runt husgrunder.',
 'ja': '「dränera」は、{地面|じめん}にたまる{水|みず}を{外|そと}へ{流|なが}すことです。{畑|はたけ}では{土|つち}の{中|なか}に{管|くだ}を{埋|う}めて、{水|みず}を{流|なが}します。{粘土|ねんど}は{水|みず}を{通|とお}さないので、{粘土質|ねんどしつ}の{土|つち}はよく{排水|はいすい}が{必要|ひつよう}です。{家|いえ}の{土台|どだい}のまわりでも{排水|はいすい}をします。'})
reading = ('Vad finns under asfalten?', [
 'När man kör bil ser man bara den svarta ytan av asfalt. Men en väg är byggd i flera lager, och det mesta av arbetet ligger under ytan. Varje lager har sin egen uppgift.',
 'Det översta lagret kallas slitlagret. Det är det som däcken kör på, och det nöts mest. Dubbdäck och tunga lastbilar gör att slitlagret måste läggas om med några års mellanrum. Under det ligger bärlagret, som tar emot tyngden från trafiken. Om bärlagret är för tunt eller blött kommer det sprickor och gropar i asfalten.',
 'Längst ner, ovanpå den vanliga marken, ligger förstärkningslagret. Det består av makadam, alltså krossat berg i kantiga stenar, och kan vara en halv meter tjockt. De kantiga stenarna låser fast i varandra när man packar dem. Det skiljer makadam från grus, som oftast har rundade stenar i olika storlekar. På leriga platser lägger man först en markduk på marken, så att stenen inte trycks ner i leran.',
 'Varje lager packas med tunga maskiner innan nästa läggs på. Annars sjunker vägen ihop när trafiken börjar köra på den, och det blir gropar.',
 'Vatten är vägens största fiende. Om vatten blir kvar i lagren kan det frysa på vintern och trycka upp vägen. Därför måste man dränera vägen, alltså se till att vattnet rinner bort. Vägen lutar lite åt sidan, så att regnet rinner av ytan, över vägrenen och ner i slänten. Vägrenen är den smala kanten vid sidan av körfältet, där man kan stanna om något händer. Slänten är den sluttande marken bredvid vägen.'],
 [ch('q1', 'detail', 'Vilket lager tar emot tyngden från trafiken?', ['Bärlagret', 'Slitlagret', 'Markduken', 'Vägrenen'],
     'Under det ligger bärlagret, som tar emot tyngden från trafiken.', '{交通|こうつう}の{重|おも}さを{受|う}け{止|と}めるのは{上層路盤|じょうそうろばん}です。'),
  ch('q2', 'usage', 'Hur skiljer sig makadam från grus?', ['Makadam har kantiga stenar', 'Makadam har rundade stenar', 'Makadam är mjukare', 'Makadam är en sorts asfalt'],
     'Det skiljer makadam från grus, som oftast har rundade stenar i olika storlekar.', '{砕石|さいせき}は{角|かど}ばった{石|いし}で、{砂利|じゃり}はたいてい{丸|まる}い{石|いし}です。'),
  tf('q3', 'detail', 'Man lägger en markduk på leran för att stenen inte ska tryckas ner i den.', True,
     'På leriga platser lägger man först en markduk på marken, så att stenen inte trycks ner i leran.', '{粘土|ねんど}の{多|おお}い{場所|ばしょ}では、{石|いし}が{粘土|ねんど}に{沈|しず}まないように、まずシートを{敷|し}きます。'),
  ch('q4', 'inference', 'Vad kan hända om man inte packar lagren?', ['Vägen sjunker ihop och får gropar', 'Asfalten blir för hård', 'Vattnet rinner bort för fort', 'Vägrenen blir bredare'],
     'Annars sjunker vägen ihop när trafiken börjar köra på den, och det blir gropar.', '{締|し}め{固|かた}めないと、{車|くるま}が{走|はし}り{始|はじ}めたときに{道路|どうろ}が{沈|しず}んで{穴|あな}ができます。'),
  tf('q5', 'inference', 'Vatten i vägens lager är ett problem bara på sommaren.', False,
     'Om vatten blir kvar i lagren kan det frysa på vintern och trycka upp vägen.', '{層|そう}に{残|のこ}った{水|みず}は{冬|ふゆ}に{凍|こお}って、{道路|どうろ}を{押|お}し{上|あ}げることがあります。')])
conv = ('Ni pratar om vägar och om vad som händer med dem över tid.',
 ['Hur ser vägarna ut där du bor? Finns det många gropar?', 'Varför tror du att vägar i Sverige har problem på vinter och vår?',
  'Har du sett ett vägbygge? Vad gjorde arbetarna?', 'Vem tycker du ska betala för att laga vägarna?'])
fd(339, 'vagens-lager', 'Vägens lager', '{道路|どうろ}の{層|そう}',
   'Lär dig förklara hur en väg är byggd i lager, vad varje lager gör och varför vatten måste ledas bort från vägen.',
   '{道路|どうろ}がどのような{層|そう}でできているか、それぞれの{層|そう}が{何|なに}をするか、そしてなぜ{水|みず}を{道路|どうろ}から{流|なが}さなければならないかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['väg', 'byggteknik'])
