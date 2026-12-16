import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.groddjur.1', examples=[
 {'sv': 'Alla groddjur är skyddade i Sverige.', 'ja': 'スウェーデンでは、すべての{両生類|りょうせいるい}が{保護|ほご}されています。'},
 {'sv': 'Groddjuren lägger oftast sina ägg i vatten.', 'ja': '{両生類|りょうせいるい}はたいてい{水|みず}の{中|なか}に{卵|たまご}を{産|う}みます。'}])
fix('s.sexuell-selektion.1', examples=[
 {'sv': 'Fåglarnas vackra färger och fina sång är ofta ett resultat av sexuell selektion.', 'ja': '{鳥|とり}の{美|うつく}しい{色|いろ}やきれいな{鳴|な}き{声|ごえ}は、{性選択|せいせんたく}の{結果|けっか}であることが{多|おお}いです。'},
 {'sv': 'Älgens stora horn har vuxit fram genom sexuell selektion.', 'ja': 'ヘラジカの{大|おお}きな{角|つの}は、{性選択|せいせんたく}によって{発達|はったつ}しました。'}])
reading = ('Olika djur, olika sätt att leva', [
 'Ryggradsdjuren delas in i flera grupper. Däggdjur föder levande ungar, och ungarna diar sin mamma. Även valen, som lever i havet, och fladdermusen, som kan flyga, är däggdjur. Fåglar och däggdjur kan själva hålla kroppen varm.',
 'Kräldjur, som ormar och ödlor, har torr hud med fjäll. Groddjur, som grodor och paddor, har tunn och fuktig hud och lägger oftast sina ägg i vatten. Både kräldjur och groddjur är växelvarma. När det blir kallt blir de också kalla och långsamma. Därför gömmer de sig och vilar under vintern i Sverige.',
 'Hos de flesta djur behövs en hane och en hona för att få ungar. Men det är inte alltid lätt att få en partner. Ofta väljer honan den hane som har starka färger, en fin sång eller de största hornen. Hanarna kan också slåss med varandra om honorna.',
 'När honorna väljer på det här sättet, får de hanar som honorna väljer fler ungar. Deras egenskaper blir därför vanligare i nästa generation. Det kallas sexuell selektion. På så sätt kan till exempel en lång och vacker stjärt bli vanlig, även om den gör det svårare för fågeln att fly.',
 'Men inte allt som lever behöver en partner. Mögel, som växer på gammal mat, är en svamp. Det kan sprida sig med mycket små korn genom luften, utan hanar och honor.'],
 [ch('q1', 'detail', 'Vad gör ungarna hos däggdjur?', ['De diar sin mamma', 'De lägger ägg i vatten', 'De har fjäll', 'De växer på gammal mat'],
     'Däggdjur föder levande ungar, och ungarna diar sin mamma.', '{哺乳類|ほにゅうるい}の{子|こ}どもは、{母親|ははおや}のお{乳|ちち}を{飲|の}みます。'),
  tf('q2', 'detail', 'Valen är ett däggdjur.', True,
     'Även valen, som lever i havet, och fladdermusen, som kan flyga, är däggdjur.', '{海|うみ}にすむクジラも、{空|そら}を{飛|と}ぶコウモリも{哺乳類|ほにゅうるい}です。'),
  ch('q3', 'usage', 'Vilket ord beskriver ett djur som blir lika kallt som luften runt omkring?', ['Växelvarm', 'Ryggradslös', 'Besläktad', 'Utdöd'],
     'Både kräldjur och groddjur är växelvarma.', '{周|まわ}りの{温度|おんど}と{同|おな}じ{体温|たいおん}になる{動物|どうぶつ}は「växelvarm（{変温|へんおん}の）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför kan en lång stjärt bli vanlig hos en fågel?', ['Honorna väljer hanar med lång stjärt', 'Den hjälper fågeln att fly', 'Den håller fågeln varm', 'Den hjälper ungarna att dia'],
     'Ofta väljer honan den hane som har starka färger, en fin sång eller de största hornen.', 'メスが{美|うつく}しいオスを{選|えら}ぶので、そのオスの{特徴|とくちょう}が{次|つぎ}の{世代|せだい}に{広|ひろ}がります。'),
  tf('q5', 'inference', 'Mögel behöver en hane och en hona för att sprida sig.', False,
     'Det kan sprida sig med mycket små korn genom luften, utan hanar och honor.', 'カビはオスとメスがいなくても、{空気|くうき}の{中|なか}のとても{小|ちい}さな{粒|つぶ}で{広|ひろ}がります。')])
conv = ('Ni pratar om olika djurgrupper och om hur djur hittar en partner.',
 ['Vilka kräldjur eller groddjur finns där du kommer ifrån?', 'Har du sett en val eller en fladdermus i naturen?',
  'Vilka djur känner du till där hanen och honan ser mycket olika ut?', 'Varför tror du att honorna väljer hanar med vackra färger?'])
fd(109, 'djurgrupper-och-fortplantning', 'Djurgrupper och fortplantning', '{動物|どうぶつ}のグループと{繁殖|はんしょく}',
   'Lär dig beskriva de stora grupperna av ryggradsdjur och förklara hur valet av partner kan göra vissa egenskaper vanligare.',
   '{脊椎動物|せきついどうぶつ}の{大|おお}きなグループについて{説明|せつめい}し、{相手|あいて}の{選|えら}び{方|かた}によってある{特徴|とくちょう}が{広|ひろ}がっていくしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'evolution', 'djur'])
