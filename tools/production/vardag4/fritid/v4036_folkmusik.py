import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Midsommar i Dalarna', [
 'Naoko bor i Uppsala och firar midsommar hos sin vän Ingrid i Dalarna. På midsommarafton går hela byn bakom ett spelmanslag till ängen. Spelmännen har folkdräkt och spelar en gammal polska.',
 'På ängen klär man midsommarstången med blommor och björklöv. Sedan visar en grupp folkdans, och till slut dansar alla runt stången, både barn och gamla. Naoko tycker att det påminner om sommarfesterna i Japan, där man också dansar i ring.',
 'Ingrids farfar är spelman. Han har aldrig lärt sig läsa musik, utan spelar på gehör. – Jag lärde mig låtarna av min farfar, säger han. Musiken har gått i arv i fem generationer. När han inte har något att spela på trallar han melodierna i stället.',
 'Nästa dag går de till en gammal fäbod i skogen. Där står en kvinna och sjunger kulning. Den höga rösten hörs långt bort, och några kor kommer faktiskt gående.',
 'På kvällen sjunger de folkvisor vid bordet. Naoko sjunger en japansk folkvisa från Hokkaido. När hon kommer hem till Uppsala anmäler hon sig till en kurs i folkmusik på ett studieförbund. Hon vill hålla traditionen levande, även om den inte är hennes egen från början.'],
 [ch('q1', 'detail', 'Vem går först när byn går till ängen?', ['Ett spelmanslag', 'Ingrids farfar ensam', 'En grupp barn', 'En kvinna som sjunger kulning'],
     'På midsommarafton går hela byn bakom ett spelmanslag till ängen.', '{村|むら}の{人|ひと}たちは、{民俗音楽|みんぞくおんがく}の{合奏団|がっそうだん}の{後|うし}ろについて{歩|ある}きます。'),
  ch('q2', 'usage', 'Vad betyder det att farfar spelar på gehör?', ['Han spelar utan papper', 'Han spelar mycket högt', 'Han spelar bara på midsommar', 'Han har aldrig spelat polska'],
     'Han har aldrig lärt sig läsa musik, utan spelar på gehör.', '{楽譜|がくふ}を{使|つか}わずに、{耳|みみ}で{覚|おぼ}えて{弾|ひ}くという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vad händer när kvinnan på fäboden sjunger kulning?', ['Några kor kommer', 'Alla börjar dansa', 'Spelmanslaget börjar spela', 'Det börjar regna'],
     'Den höga rösten hörs långt bort, och några kor kommer faktiskt gående.', '{高|たか}い{声|こえ}が{遠|とお}くまで{聞|き}こえ、{何頭|なんとう}かの{牛|うし}が{本当|ほんとう}にやって{来|き}ます。'),
  tf('q4', 'detail', 'Musiken har gått i arv i farfars familj i många generationer.', True,
     'Musiken har gått i arv i fem generationer.', '{音楽|おんがく}は5{世代|せだい}にわたって{受|う}け{継|つ}がれてきました。'),
  tf('q5', 'inference', 'Naoko tycker att svensk folkmusik bara är för svenskar.', False,
     'Hon vill hålla traditionen levande, även om den inte är hennes egen från början.', 'ナオコは、もともと{自分|じぶん}のものではない{伝統|でんとう}でも、{守|まも}っていきたいと{思|おも}っています。')])
conv = ('Ni pratar om folkmusik och traditioner.',
 ['Har du firat midsommar i Sverige? Hur var det?', 'Finns det folkmusik eller folkdans där du kommer ifrån?', 'Har du lärt dig en sång eller en låt på gehör av någon i din familj?', 'Vilken tradition skulle du vilja föra vidare till dina barn eller vänner?'])
v4(36, 'folkmusik', 'Folkmusik', '{民俗音楽|みんぞくおんがく}',
   'Lär dig prata om svensk folkmusik och traditionerna runt den: hur spelmän lär sig låtarna, hur man firar midsommar och vad kulning är, så att du kan jämföra med musiken där du kommer ifrån.',
   'スウェーデンの{民俗音楽|みんぞくおんがく}とそれにまつわる{伝統|でんとう}について{話|はな}せるようになります。{演奏家|えんそうか}がどのように{曲|きょく}を{覚|おぼ}えるのか、{夏至祭|げしさい}をどう{祝|いわ}うのか、クールニングとは{何|なに}かを{学|まな}び、{自分|じぶん}の{国|くに}の{音楽|おんがく}と{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'folkmusik'],
   factSources=[('Polskan är den vanligaste dansformen i svensk folkmusik.', 'Nationalencyklopedin, polska; Svenskt visarkiv (Musikverket)', 'aldrig'),
                ('Kulning är en gammal sångteknik som användes för att kalla på boskap, särskilt vid fäbodarna.', 'Nationalencyklopedin, kulning; Svenskt visarkiv (Musikverket)', 'aldrig')])
