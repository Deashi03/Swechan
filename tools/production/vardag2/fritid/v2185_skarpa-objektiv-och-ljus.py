import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.reflexskärm.1', defSv='En vit eller blank skiva som reflekterar ljus mot det man fotograferar.',
    defJa='{撮影|さつえい}する{相手|あいて}に{光|ひかり}を{反射|はんしゃ}させる、{白|しろ}い{板|いた}や{光|ひか}る{板|いた}。')
fix('s.vidvinkelobjektiv.1', examples=[
    {'sv': 'Med ett vidvinkelobjektiv får man med hela kyrkan.', 'ja': '{広角|こうかく}レンズを{使|つか}えば、{教会|きょうかい}{全体|ぜんたい}が{写|うつ}ります。'},
    {'sv': 'Säljaren av huset tog bilder av köket med vidvinkelobjektiv, så det såg större ut.', 'ja': '{家|いえ}の{売|う}り{主|ぬし}が{広角|こうかく}レンズでキッチンを{撮|と}ったので、{実際|じっさい}より{広|ひろ}く{見|み}えました。'}])
fix('s.teleobjektiv.1', explanation={'sv': 'Med ett teleobjektiv ser man saker långt borta som om de vore nära. Fotografer använder det för fåglar, djur och sport, när de inte kan komma nära. Ett vidvinkelobjektiv gör tvärtom och får med mycket på bilden. Med teleobjektiv blir skärpedjupet ofta kort.',
    'ja': '{望遠|ぼうえん}レンズを{使|つか}うと、{遠|とお}くのものがすぐ{近|ちか}くにあるように{見|み}えます。カメラマンは、{近|ちか}づけない{鳥|とり}や{動物|どうぶつ}、スポーツを{撮|と}るときに{使|つか}います。「vidvinkelobjektiv（{広角|こうかく}レンズ）」はその{反対|はんたい}で、たくさんのものを{写|うつ}します。{望遠|ぼうえん}レンズでは、{被写界深度|ひしゃかいしんど}が{浅|あさ}くなることが{多|おお}いです。'})

reading = ('En kväll i parken', [
 'Naoko har köpt sin första systemkamera och vill lära sig mer. Hennes vän Johan är fotograf och har en egen fotostudio. En kväll i juni följer han med henne till en stor park i Göteborg. – Nu är det den gyllene timmen, säger han. Ljuset är mjukt och varmt.',
 'Naoko fotograferar en röd blomma. Hon har kameran på autofokus, men kameran ställer in skärpan på bladen bakom blomman. – Välj fokuspunkt själv, säger Johan. Då vet kameran vad som är viktigast.',
 'Sedan förklarar Johan skärpedjup. – Om du öppnar bländaren mycket blir skärpedjupet kort. Då är blomman skarp, och allt bakom den blir suddigt.',
 'Johan har med sig tre objektiv. Med vidvinkelobjektivet får Naoko med hela dammen och träden runt den. Med teleobjektivet kan hon zooma in på en and på andra sidan vattnet. Med makroobjektivet tar hon en bild av en liten fluga på ett blad.',
 'Till sist tar Johan en bild av Naoko. Han ger henne en reflexskärm att hålla under ansiktet. – Den gör skuggorna mjukare, säger han. I fotostudion har jag lampor, men här ute räcker solen.',
 ], [
  ch('q1', 'detail', 'Var tar Naoko och Johan bilderna?', ['I en park i Göteborg', 'På ett museum', 'Vid havet', 'I Johans fotostudio'],
     'En kväll i juni följer han med henne till en stor park i Göteborg.', 'ヨーテボリの{大|おお}きな{公園|こうえん}で{撮|と}ります。'),
  ch('q2', 'detail', 'Varför ska Naoko välja fokuspunkt själv?', ['Kameran ställer in skärpan på bladen bakom blomman.', 'Batteriet är nästan slut.', 'Det är för mörkt.', 'Johan vill ta bilden själv.'],
     'Hon har kameran på autofokus, men kameran ställer in skärpan på bladen bakom blomman.', 'カメラが{花|はな}の{後|うし}ろの{葉|は}にピントを{合|あ}わせてしまうからです。'),
  ch('q3', 'usage', 'Vad händer med skärpedjupet om man öppnar bländaren mycket?', ['Det blir kort.', 'Det blir längre.', 'Det försvinner helt.', 'Ingenting händer.'],
     '– Om du öppnar bländaren mycket blir skärpedjupet kort.', '{絞|しぼ}りを{大|おお}きく{開|ひら}くと、{被写界深度|ひしゃかいしんど}は{浅|あさ}くなります。'),
  tf('q4', 'detail', 'Naoko använder teleobjektivet när hon fotograferar flugan.', False,
     'Med makroobjektivet tar hon en bild av en liten fluga på ett blad.', 'ハエの{写真|しゃしん}はマクロレンズで{撮|と}りました。'),
  tf('q5', 'inference', 'Johan behöver inga lampor i parken, eftersom solen ger ljus.', True,
     'I fotostudion har jag lampor, men här ute räcker solen.', '{外|そと}では{太陽|たいよう}の{光|ひかり}で{十分|じゅうぶん}なので、ライトは{要|い}りません。'),
 ])
conv = ('Ni pratar om att fotografera: ljus, skärpa och olika objektiv.',
 ['Tycker du om bilder med kort skärpedjup? Varför?', 'Vad skulle du helst vilja fotografera med ett teleobjektiv?', 'När på dagen tycker du att ljuset är finast för bilder?', 'Vilka små saker skulle vara roliga att fotografera med ett makroobjektiv?'])
v2(185, 'skarpa-objektiv-och-ljus', 'Skärpa, objektiv och ljus', 'ピント、レンズ、{光|ひかり}',
   'Lär dig prata om hur man tar en bra bild: hur kameran ställer in skärpan, vad olika objektiv kan göra och hur man använder ljuset.',
   'いい{写真|しゃしん}を{撮|と}る{方法|ほうほう}について、カメラのピントの{合|あ}わせ{方|かた}、いろいろなレンズでできること、{光|ひかり}の{使|つか}い{方|かた}を{話|はな}せるようになります。',
   'B2', reading, conv, tags=['fritid', 'fotografi', 'kamera'],
   factSources=[('En större bländaröppning ger kortare skärpedjup.', 'Nationalencyklopedin, uppslaget ”skärpedjup”', 'aldrig')])
