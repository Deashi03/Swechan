import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fältskikt.1', defSv='Det lager i en skog som består av låga växter, som ris, gräs och blommor, ovanför de allra lägsta växterna på marken.',
 defJa='{森|もり}の{中|なか}で、{草|くさ}や{低木|ていぼく}、{花|はな}などの{低|ひく}い{植物|しょくぶつ}からなる{層|そう}。{地面|じめん}のいちばん{低|ひく}い{植物|しょくぶつ}の{上|うえ}にある。')
fix('s.vindfälle.1', explanation={'sv': 'Ett vindfälle är ett träd som har fallit i en storm. Granen har grunda rötter och faller lättare än tallen när det blåser. När ett vindfälle får ligga kvar i skogen blir det död ved, och då kan insekter, svampar och fåglar leva i det. I skogsbruket tar man ändå ofta bort vindfällen, eftersom en liten skalbagge som dödar granar kan föröka sig i dem.',
 'ja': '「vindfälle」は、{嵐|あらし}で{倒|たお}れた{木|き}のことです。トウヒは{根|ね}が{浅|あさ}いので、{松|まつ}よりも{倒|たお}れやすいです。{倒|たお}れた{木|き}をそのまま{森|もり}に{残|のこ}すと{枯|か}れ{木|き}になり、{昆虫|こんちゅう}やきのこ、{鳥|とり}のすみかになります。それでも{林業|りんぎょう}では、トウヒを{枯|か}らす{小|ちい}さな{甲虫|こうちゅう}が{増|ふ}えるのを{防|ふせ}ぐために、{風倒木|ふうとうぼく}を{取|と}り{除|のぞ}くことがよくあります。'})
reading = ('Skogen i flera lager', [
 'En skog är byggd i flera lager, som kallas skikt. Högst upp finns trädens kronor. Under dem växer buskar och unga träd. Sedan kommer fältskiktet, med låga växter som gräs, blommor och ris. Längst ner, direkt på marken, finns bottenskiktet.',
 'Bottenskiktet består mest av mossa och lav. Mossan håller kvar mycket vatten och gör marken mjuk att gå på. Lavar växer mycket långsamt och klarar både torka och kyla. I norra Sverige är lav viktig mat för renarna på vintern.',
 'I barrskogen är blåbärsris en av de vanligaste växterna i fältskiktet. Riset är skuggtåligt, så det kan växa bra även under täta granar. I juli och augusti plockar många svenskar blåbär i skogen.',
 'Lövskogen ser annorlunda ut. Där tappar träden sina löv på hösten, och på våren är det ljust på marken innan de nya löven har kommit. Då hinner många blommor blomma tidigt. Lövskog med ek och bok finns främst i södra Sverige.',
 'Skogen är också full av djur. En myrstack kan vara över en meter hög och vara hem för hundratusentals myror. Tjädern, en stor skogsfågel, äter barr från tallen på vintern. Även döda träd behövs. Ett vindfälle, ett träd som stormen har fällt, blir hem åt insekter, svampar och fåglar när det får ligga kvar.'],
 [ch('q1', 'detail', 'Vad finns i bottenskiktet?', ['Mossa och lav', 'Unga träd och buskar', 'Trädens kronor', 'Gräs och blommor'],
     'Bottenskiktet består mest av mossa och lav.', '{地表層|ちひょうそう}は、おもにコケと{地衣類|ちいるい}でできています。'),
  ch('q2', 'usage', 'Varför kan blåbärsris växa under täta granar?', ['Det är skuggtåligt', 'Det behöver mycket sol', 'Det växer bara på stenar', 'Det tappar sina löv på hösten'],
     'Riset är skuggtåligt, så det kan växa bra även under täta granar.', 'ブルーベリーの{低木|ていぼく}は{日陰|ひかげ}に{強|つよ}いので、{茂|しげ}ったトウヒの{下|した}でもよく{育|そだ}ちます。'),
  tf('q3', 'inference', 'I en lövskog är det ljust på marken tidigt på våren.', True,
     'Där tappar träden sina löv på hösten, och på våren är det ljust på marken innan de nya löven har kommit.', '{広葉樹林|こうようじゅりん}では、{春|はる}に{新|あたら}しい{葉|は}が{出|で}る{前|まえ}は、{地面|じめん}が{明|あか}るいです。'),
  ch('q4', 'detail', 'Vad äter tjädern på vintern?', ['Barr från tallen', 'Blåbär', 'Lav', 'Myror'],
     'Tjädern, en stor skogsfågel, äter barr från tallen på vintern.', 'ヨーロッパオオライチョウは、{冬|ふゆ}にマツの{葉|は}を{食|た}べます。'),
  tf('q5', 'inference', 'Ett vindfälle gör ingen nytta i skogen.', False,
     'Ett vindfälle, ett träd som stormen har fällt, blir hem åt insekter, svampar och fåglar när det får ligga kvar.', '{嵐|あらし}で{倒|たお}れた{木|き}をそのまま{残|のこ}すと、{昆虫|こんちゅう}やきのこ、{鳥|とり}のすみかになります。')])
conv = ('Ni pratar om en promenad i skogen och vad man kan se där.',
 ['Har du plockat blåbär eller svamp i skogen? Hur var det?', 'Vilka djur har du sett i en skog?',
  'Hur skiljer sig skogen i Japan från skogen i Sverige?', 'Ska man låta döda träd ligga kvar i skogen? Varför?'])
fd(301, 'skogens-skikt-och-liv', 'Skogens skikt och liv', '{森|もり}の{層|そう}と{生|い}き{物|もの}',
   'Lär dig beskriva hur en skog är byggd i lager, från mossan på marken till trädens kronor, och vilka växter och djur som lever där.',
   '{地面|じめん}のコケから{木|き}の{上|うえ}の{部分|ぶぶん}まで、{森|もり}がどのような{層|そう}でできているか、そしてそこにどんな{植物|しょくぶつ}や{動物|どうぶつ}がいるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'skog'])
