import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.rotknöl.2', explanation={
 'sv': 'Rotknölar hos baljväxter är små runda delar på rötterna, ofta lite rosa inuti. I rotknölarna bor bakterier som kan ta kväve ur luften och göra om det till näring. Växten får kvävet, och bakterierna får socker från växten. Därför blir jorden bättre när man odlar ärtor eller bönor.',
 'ja': 'マメ{科|か}の{植物|しょくぶつ}の{根粒|こんりゅう}は、{根|ね}についている{小|ちい}さな{丸|まる}い{部分|ぶぶん}で、{中|なか}はよく{少|すこ}しピンク{色|いろ}です。{根粒|こんりゅう}の{中|なか}には、{空気中|くうきちゅう}の{窒素|ちっそ}を{取|と}り{込|こ}んで{栄養|えいよう}に{変|か}えられる{細菌|さいきん}がすんでいます。{植物|しょくぶつ}は{窒素|ちっそ}をもらい、{細菌|さいきん}は{植物|しょくぶつ}から{糖|とう}をもらいます。そのため、エンドウや{豆|まめ}を{育|そだ}てると{土|つち}がよくなります。'})
fix('s.cyanobakterie.1', explanation={
 'sv': 'Cyanobakterier är bakterier som kan göra fotosyntes, precis som växter. De var de första organismerna som gjorde syre på jorden, och de gör fortfarande mycket av havets syre. Om vattnet får för mycket näring, kan de växa så mycket att vattnet blir grönt, och vissa sorter är giftiga för människor och hundar.',
 'ja': 'シアノバクテリアは、{植物|しょくぶつ}と{同|おな}じように{光合成|こうごうせい}ができる{細菌|さいきん}です。{地球|ちきゅう}で{初|はじ}めて{酸素|さんそ}を{作|つく}った{生物|せいぶつ}で、{今|いま}も{海|うみ}の{酸素|さんそ}の{多|おお}くを{作|つく}っています。{水|みず}に{栄養|えいよう}が{多|おお}すぎると、{水|みず}が{緑色|みどりいろ}になるほど{増|ふ}えることがあり、{人|ひと}や{犬|いぬ}にとって{有毒|ゆうどく}な{種類|しゅるい}もあります。'})
reading = ('Små organismer i stora sammanhang', [
 'Mikroorganismer är så små att vi inte kan se dem, men utan dem skulle naturen inte fungera. När ett löv faller till marken, förmultnar det långsamt. Det är bakterier och svampar som bryter ner det och gör det till jord. På så sätt kommer näringen tillbaka till växterna.',
 'Många mikroorganismer samarbetar med växter. Nästan alla träd i skogen lever i mykorrhiza med svampar. Svampens trådar växer ihop med trädets rötter. Svampen ger trädet vatten och näring, och trädet ger svampen socker. Ärtor och bönor har i stället små rotknölar på rötterna. Där bor kvävefixerande bakterier, som tar kväve ur luften och gör om det till näring som växten kan använda.',
 'Cyanobakterier är bakterier som kan göra fotosyntes. De var de första organismerna som gjorde syre på jorden. Men när vattnet får för mycket näring, till exempel från gödsel på åkrarna, kallas det övergödning. Då kan cyanobakterier och alger växa så mycket att vattnet blir grönt. En sådan algblomning är vanlig i Östersjön på sommaren, och vissa sorter är giftiga. Då ska man inte bada, och hundar ska inte dricka vattnet.',
 'Bakterier kan också vara ett problem i vården. Om man tar antibiotika för ofta, kan bakterierna förändras. Vissa överlever och blir resistenta, alltså motståndskraftiga mot medicinen. Därför varnar läkarna för överanvändning av antibiotika.',
 'Antibiotika kan dessutom ge biverkningar, som diarré, eftersom medicinen också dödar nyttiga bakterier i magen. Det visar hur viktiga de små organismerna är, även inne i vår egen kropp.'],
 [ch('q1', 'detail', 'Vad gör att ett löv förmultnar?', ['Bakterier och svampar bryter ner det', 'Solen torkar det', 'Regnet tar bort det', 'Träden tar upp det igen'],
     'Det är bakterier och svampar som bryter ner det och gör det till jord.', '{細菌|さいきん}やきのこが{葉|は}を{分解|ぶんかい}して{土|つち}にします。'),
  ch('q2', 'usage', 'Vad får trädet av svampen i en mykorrhiza?', ['Vatten och näring', 'Socker', 'Syre', 'Kväve från luften'],
     'Svampen ger trädet vatten och näring, och trädet ger svampen socker.', 'きのこは{木|き}に{水|みず}と{栄養|えいよう}を{与|あた}え、{木|き}はきのこに{糖|とう}を{与|あた}えます。'),
  tf('q3', 'detail', 'Algblomning är vanlig i Östersjön på vintern.', False,
     'En sådan algblomning är vanlig i Östersjön på sommaren, och vissa sorter är giftiga.', 'バルト{海|かい}で{藻類|そうるい}の{大量発生|たいりょうはっせい}がよく{起|お}こるのは{夏|なつ}です。'),
  ch('q4', 'inference', 'Varför varnar läkarna för överanvändning av antibiotika?', ['Bakterierna kan bli resistenta', 'Medicinen blir för dyr', 'Den ger algblomning', 'Den gör jorden sämre'],
     'Vissa överlever och blir resistenta, alltså motståndskraftiga mot medicinen.', '{抗生物質|こうせいぶっしつ}を{使|つか}いすぎると、{薬|くすり}に{耐性|たいせい}をもつ{細菌|さいきん}が{生|い}き{残|のこ}るからです。'),
  tf('q5', 'detail', 'Antibiotika kan döda nyttiga bakterier i magen.', True,
     'Antibiotika kan dessutom ge biverkningar, som diarré, eftersom medicinen också dödar nyttiga bakterier i magen.', '{抗生物質|こうせいぶっしつ}は、おなかの{役|やく}に{立|た}つ{細菌|さいきん}も{殺|ころ}してしまいます。')])
conv = ('Ni pratar om mikroorganismer i naturen och i kroppen.',
 ['Har du sett algblomning i en sjö eller i havet? Badade du ändå?', 'Har du plockat svamp i skogen? Vilka svampar?',
  'Har du fått biverkningar av någon medicin?', 'Vad kan man göra för att minska övergödningen av sjöar och hav?'])
fd(370, 'mikroorganismer-pa-gott-och-ont', 'Mikroorganismer på gott och ont', '{微生物|びせいぶつ}のよい{面|めん}と{悪|わる}い{面|めん}',
   'Lär dig förklara hur bakterier och svampar hjälper växter och bryter ner det som dör, och diskutera problem som övergödning och antibiotika som slutar fungera.',
   '{細菌|さいきん}やきのこが{植物|しょくぶつ}を{助|たす}け、{死|し}んだものを{分解|ぶんかい}するしくみを{説明|せつめい}し、{富栄養化|ふえいようか}や{効|き}かなくなる{抗生物質|こうせいぶっしつ}などの{問題|もんだい}について{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi', 'mikroorganismer'])
