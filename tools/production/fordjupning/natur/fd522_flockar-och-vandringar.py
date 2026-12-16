import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att leva tillsammans och att resa långt', [
 'Vissa djur klarar sig bäst ensamma. Björnen och lodjuret är ensamlevande. De träffar andra av samma art nästan bara när de ska para sig. Andra djur är flockdjur och mår dåligt om de blir ensamma. Vargen, hästen och många fåglar lever i grupper.',
 'I en flock finns det ofta en rangordning, som visar vem som får äta först och vem som bestämmer. Hos höns kallas den hackordning. De dominanta djuren får de bästa platserna och den bästa maten. I en vargflock är de dominanta djuren oftast föräldrarna, och de är också flockens ledare. De andra vargarna är deras ungar från olika år.',
 'Att leva i flock har många fördelar. Vargar kan döda en stor älg genom flockjakt, som de aldrig skulle klara ensamma. När en flock gäss äter på en åker, brukar några av dem hålla vakt. De sträcker upp halsen och tittar efter rävar och andra fiender, medan de andra äter. Om de ser fara, varnar de med höga ljud.',
 'Många djur gör också långa resor. Migration betyder att djur varje år förflyttar sig mellan två platser. Renar i norra Sverige migrerar mellan skogen på vintern och fjällen på sommaren. Flyttfåglar som svalan flyger ända till Afrika på hösten.',
 'Det mest förvånande är kanske att många djur hittar tillbaka. Laxen föds i en älv, växer upp i havet och återvänder sedan till samma älv för att lägga sina ägg. Forskarna tror att laxen känner igen lukten av vattnet där den föddes.'],
 [ch('q1', 'detail', 'Vilket djur är ensamlevande, enligt texten?', ['Lodjuret', 'Vargen', 'Hästen', 'Gåsen'],
     'Björnen och lodjuret är ensamlevande.', 'クマとオオヤマネコは{単独|たんどく}で{生活|せいかつ}します。'),
  ch('q2', 'usage', 'Vilka är oftast ledare i en vargflock?', ['Föräldrarna', 'De yngsta vargarna', 'Den största ungen', 'Alla vargarna turas om'],
     'I en vargflock är de dominanta djuren oftast föräldrarna, och de är också flockens ledare.', 'オオカミの{群|む}れでは、ふつう{親|おや}が{優位|ゆうい}に{立|た}ち、{群|む}れのリーダーでもあります。'),
  tf('q3', 'detail', 'När en flock gäss äter, håller alla gässen vakt samtidigt.', False,
     'De sträcker upp halsen och tittar efter rävar och andra fiender, medan de andra äter.', '{何羽|なんわ}かのガンが{首|くび}を{伸|の}ばしてキツネなどの{敵|てき}を{見張|みは}り、その{間|あいだ}にほかのガンが{食|た}べます。'),
  tf('q4', 'detail', 'Renar i norra Sverige är på fjällen på vintern.', False,
     'Renar i norra Sverige migrerar mellan skogen på vintern och fjällen på sommaren.', 'スウェーデン{北部|ほくぶ}のトナカイは、{冬|ふゆ}は{森|もり}に、{夏|なつ}は{山|やま}にいます。'),
  ch('q5', 'inference', 'Varför kan vargar döda en älg?', ['De jagar tillsammans', 'De är större än älgen', 'De jagar bara på natten', 'Älgen är ensamlevande'],
     'Vargar kan döda en stor älg genom flockjakt, som de aldrig skulle klara ensamma.', 'オオカミは{群|む}れで{狩|か}りをするので、{一匹|いっぴき}ではとても{無理|むり}な{大|おお}きなヘラジカをしとめられます。')])
conv = ('Ni pratar om djur som lever i grupp och om djur som reser långt.',
 ['Är du mer som ett flockdjur eller som ett ensamlevande djur? Varför?', 'Finns det en rangordning i grupper av människor också? Ge ett exempel.',
  'Vilka djur i Japan migrerar varje år?', 'Hur tror du att fåglar hittar vägen så långt?'])
fd(522, 'flockar-och-vandringar', 'Flockar och vandringar', '{群|む}れと{渡|わた}り',
   'Lär dig beskriva hur djur lever i flockar, vilka fördelar det ger, och förklara varför och hur djur förflyttar sig långt varje år.',
   '{動物|どうぶつ}が{群|む}れでどのように{暮|く}らし、それにどんな{利点|りてん}があるかを{説明|せつめい}し、{動物|どうぶつ}が{毎年|まいとし}{遠|とお}くへ{移動|いどう}する{理由|りゆう}としくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'djur'])
