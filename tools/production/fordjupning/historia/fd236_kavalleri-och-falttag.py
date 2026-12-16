import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hästar, krigselefanter och långa marscher', [
 'I antiken var hästar dyra, och bara rika män hade råd att hålla en egen häst. Därför var kavalleriet ofta litet, men det var viktigt. En beriden soldat kunde förflytta sig mycket snabbare än en fotsoldat, och han såg längre från hästens rygg.',
 'Ryttarna hade flera uppgifter. Före ett slag fick de spana efter fienden och ta reda på var den fanns och hur stor den var. Under slaget kunde de galoppera runt fiendens armé och anfalla från sidan eller bakifrån. Och när fienden började fly kunde de förfölja den, så att den inte kunde samla sig igen.',
 'En ryttare styrde hästen med tygeln. Men eftersom stigbygeln inte fanns ännu, var det svårt att sitta kvar på hästen. Därför kunde man inte anfalla med en lång lans på samma sätt som riddarna gjorde senare. Många ryttare kastade i stället spjut eller sköt med pil och båge.',
 'I Indien och senare i Nordafrika använde man krigselefanter. De var stora och farliga, och hästar som inte var vana vid dem blev rädda. Under ett fälttåg mot Rom år 218 före vår tideräkning tog en arméledare från Nordafrika med sig krigselefanter över Alperna. De flesta krigselefanterna dog dock på vägen.',
 'Ett fälttåg handlade inte bara om slag. Den största delen av tiden gick åt till marsch, ofta flera mil om dagen. Försörjningen var ett av de största problemen: tusentals soldater och hästar behövde mat och vatten varje dag. När maten tog slut tog arméerna ofta det de behövde från bönderna längs vägen.',
 ], [
  ch('q1', 'detail', 'Varför var kavalleriet ofta litet i antiken?', ['Hästar var dyra', 'Det fanns få hästar i Europa', 'Ryttare var inte viktiga', 'Hästar var förbjudna i krig'],
     'I antiken var hästar dyra, och bara rika män hade råd att hålla en egen häst.', '{古代|こだい}には{馬|うま}は{高価|こうか}で、{自分|じぶん}の{馬|うま}を{持|も}てるのは{豊|ゆた}かな{男|おとこ}だけでした。', correct=1),
  ch('q2', 'usage', 'Vad gjorde ryttarna före ett slag?', ['De spanade efter fienden', 'De byggde ett läger', 'De matade krigselefanterna', 'De sov'],
     'Före ett slag fick de spana efter fienden och ta reda på var den fanns och hur stor den var.', '{戦|たたか}いの{前|まえ}に、{騎兵|きへい}は{敵|てき}を{偵察|ていさつ}しました。', correct=0),
  tf('q3', 'detail', 'Ryttarna i antiken anföll ofta med lång lans, som riddarna senare.', False,
     'Därför kunde man inte anfalla med en lång lans på samma sätt som riddarna gjorde senare.', 'あぶみがなかったので、{後|のち}の{騎士|きし}のように{長|なが}い{槍|やり}で{突撃|とつげき}することはできませんでした。'),
  tf('q4', 'detail', 'De flesta krigselefanterna dog på vägen över Alperna.', True,
     'De flesta krigselefanterna dog dock på vägen.', 'ほとんどの{象|ぞう}は{途中|とちゅう}で{死|し}にました。'),
  ch('q5', 'inference', 'Varför led bönderna ofta när en armé var på fälttåg?', ['Arméerna tog mat från dem', 'Soldaterna köpte all deras mark', 'Krigselefanterna förstörde deras hus', 'Ryttarna spanade på dem'],
     'När maten tog slut tog arméerna ofta det de behövde från bönderna längs vägen.', '{食料|しょくりょう}がなくなると、{軍隊|ぐんたい}は{途中|とちゅう}の{農民|のうみん}から{必要|ひつよう}なものを{奪|うば}いました。', correct=3),
 ])
conv = ('Ni pratar om hästar, elefanter och arméer på väg i antiken.',
 ['Vilken uppgift för ryttarna tycker du var viktigast? Varför?', 'Vad tror du att det var svårast med att ta elefanter över bergen?', 'Varför var försörjningen så viktig för en armé?', 'Vilka djur har varit viktiga i ditt lands historia?'])
fd(236, 'kavalleri-och-falttag', 'Kavalleri och fälttåg', '{騎兵|きへい}と{遠征|えんせい}',
   'Lär dig vilken roll hästar och elefanter spelade i antikens krig och vad ryttarna gjorde före, under och efter ett slag. Du kan också förklara varför mat och vatten var ett av de största problemen för en armé på väg.',
   '{古代|こだい}の{戦争|せんそう}で{馬|うま}や{象|ぞう}がどんな{役割|やくわり}を{果|は}たし、{騎兵|きへい}が{戦|たたか}いの{前|まえ}、{最中|さいちゅう}、{後|あと}に{何|なに}をしたかを{学|まな}びます。また、{行軍中|こうぐんちゅう}の{軍隊|ぐんたい}にとって{食料|しょくりょう}や{水|みず}が{大|おお}きな{問題|もんだい}だった{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'antiken', 'krig'])
