import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bauxit.1', explanation={'sv': 'Bauxit är den råvara som nästan all aluminium kommer från. Man bryter den i stora öppna gruvor, mest i varma länder, och gör den sedan i flera steg till ren metall. Av ungefär fyra ton bauxit får man ett ton aluminium.',
 'ja': 'ボーキサイトは、ほとんどすべてのアルミニウムの{原料|げんりょう}です。おもに{暑|あつ}い{国|くに}の{大|おお}きな{露天掘|ろてんぼ}りの{鉱山|こうざん}で{掘|ほ}られ、いくつもの{工程|こうてい}を{経|へ}て{純粋|じゅんすい}な{金属|きんぞく}になります。{約|やく}{四|よん}トンのボーキサイトから、{一|いち}トンのアルミニウムができます。'})
fix('s.smältverk.1', defSv='En fabrik där man smälter skrot eller sten med metall i och får fram ren metall.',
 defJa='くず{鉄|てつ}や{金属|きんぞく}を{含|ふく}む{石|いし}を{溶|と}かして、{純粋|じゅんすい}な{金属|きんぞく}を{取|と}り{出|だ}す{工場|こうじょう}。',
 explanation={'sv': 'I ett smältverk blir sten med metall i eller gammal metall till ren metall, till exempel koppar eller aluminium. Det krävs mycket värme och el, så smältverk ligger ofta där det finns billig el. Ett stålverk gör däremot stål av järn och skrot, medan ett smältverk främst gör andra metaller.',
 'ja': '{製錬所|せいれんじょ}では、{金属|きんぞく}を{含|ふく}む{石|いし}や{古|ふる}い{金属|きんぞく}から、{銅|どう}やアルミニウムなどの{純粋|じゅんすい}な{金属|きんぞく}を{作|つく}ります。たくさんの{熱|ねつ}と{電気|でんき}が{必要|ひつよう}なので、{電気|でんき}の{安|やす}い{場所|ばしょ}にあることが{多|おお}いです。{製鉄所|せいてつじょ}は{鉄|てつ}とくず{鉄|てつ}から{鋼|はがね}を{作|つく}りますが、{製錬所|せいれんじょ}はおもにそれ{以外|いがい}の{金属|きんぞく}を{作|つく}ります。'})
fix('s.återvinningsbar.1', explanation={'sv': 'Slutet -bar betyder att något går att göra. Att en förpackning är återvinningsbar betyder att man kan återvinna den, men inte att någon alltid gör det.',
 'ja': '-bar という{語尾|ごび}は「〜できる」という{意味|いみ}です。パッケージがリサイクル{可能|かのう}だというのは、リサイクルできるということで、{必|かなら}ずリサイクルされるという{意味|いみ}ではありません。'})
reading = ('Aluminium, koppar och stål', [
 'Metaller finns överallt omkring oss: i bilar, hus, sladdar och burkar. Olika metaller har olika egenskaper, och därför används de till olika saker.',
 'Aluminium är en lätt metall som inte rostar. Därför används den i flygplan, cyklar och burkar. Aluminium görs av bauxit, en röd bergart som bryts i stora gruvor, mest i varma länder. Sedan smälts den i ett smältverk, och det kräver väldigt mycket el. I Sundsvall finns ett stort smältverk för aluminium.',
 'Det lönar sig mycket att återvinna aluminium. Att smälta om gammal aluminium kräver bara omkring fem procent av den energi som behövs för att göra ny. Metallen är återvinningsbar hur många gånger som helst. När man lämnar tillbaka en pantburk i affären blir den ofta en ny burk inom några månader.',
 'Koppar har mycket hög ledningsförmåga, alltså leder ström och värme mycket bra. Därför finns koppar i nästan alla sladdar och ledningar. I många hus är vattenledningarna gjorda av kopparrör. Koppar kan också blandas med andra metaller. Med zink blir det mässing, som används i nycklar och kranar.',
 'Stål är den metall som används mest. Det görs av järn, men i dag också av skrot, till exempel gamla bilar. Stål kan rosta, och därför täcker man det ofta med zink. Verktyg och knivar ska vara hårda, så man härdar stålet: man värmer det tills det glöder och kyler det sedan snabbt i vatten eller olja.'],
 [ch('q1', 'detail', 'Vad görs aluminium av?', ['Bauxit', 'Skrot från bilar', 'Koppar och zink', 'Mässing'],
     'Aluminium görs av bauxit, en röd bergart som bryts i stora gruvor, mest i varma länder.', 'アルミニウムはボーキサイトという{赤|あか}っぽい{岩石|がんせき}から{作|つく}られます。'),
  tf('q2', 'detail', 'Det kräver mer energi att återvinna aluminium än att göra ny.', False,
     'Att smälta om gammal aluminium kräver bara omkring fem procent av den energi som behövs för att göra ny.', '{古|ふる}いアルミニウムを{溶|と}かし{直|なお}すのに{必要|ひつよう}なエネルギーは、{新|あたら}しく{作|つく}る{場合|ばあい}の{約|やく}5パーセントだけです。'),
  ch('q3', 'usage', 'Hur härdar man stål?', ['Man värmer det och kyler det sedan snabbt', 'Man täcker det med zink', 'Man blandar det med koppar', 'Man smälter det i ett smältverk'],
     'Verktyg och knivar ska vara hårda, så man härdar stålet: man värmer det tills det glöder och kyler det sedan snabbt i vatten eller olja.', '{鋼|はがね}に{焼|や}き{入|い}れをするには、{赤|あか}くなるまで{熱|ねっ}してから、{水|みず}や{油|あぶら}で{急|きゅう}に{冷|ひ}やします。'),
  ch('q4', 'inference', 'Varför finns koppar i nästan alla sladdar?', ['För att den leder ström mycket bra', 'För att den är lätt', 'För att den inte kan återvinnas', 'För att den är billigast av alla metaller'],
     'Koppar har mycket hög ledningsförmåga, alltså leder ström och värme mycket bra.', '{銅|どう}は{伝導性|でんどうせい}がとても{高|たか}く、{電気|でんき}や{熱|ねつ}をよく{伝|つた}えます。'),
  tf('q5', 'inference', 'Ett smältverk för aluminium passar bäst där elen är billig.', True,
     'Sedan smälts den i ett smältverk, och det kräver väldigt mycket el.', '{製錬所|せいれんじょ}ではとてもたくさんの{電気|でんき}を{使|つか}うので、{電気|でんき}の{安|やす}い{場所|ばしょ}が{向|む}いています。')])
conv = ('Ni pratar om metaller, återvinning och pant.',
 ['Lämnar du tillbaka pantburkar? Finns det pant där du kommer ifrån?', 'Vilka saker av metall använder du varje dag?',
  'Vad gör man med gamla bilar och cyklar där du bor?', 'Tycker du att det ska vara lättare att återvinna saker? Hur?'])
fd(166, 'metaller-och-deras-egenskaper', 'Metaller och deras egenskaper', '{金属|きんぞく}とその{性質|せいしつ}',
   'Lär dig beskriva egenskaperna hos aluminium, koppar och stål, berätta hur metallerna tillverkas och förklara varför det lönar sig att återvinna dem.',
   'アルミニウム、{銅|どう}、{鋼|はがね}の{性質|せいしつ}を{説明|せつめい}し、{金属|きんぞく}の{作|つく}り{方|かた}や、リサイクルする{意味|いみ}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['material'])
