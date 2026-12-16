import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kränga.1', explanation={
 'sv': 'När en bil kränger lutar hela bilen ut åt sidan i en kurva, så att de som sitter i bilen trycks mot dörren. Höga bilar och bilar med mjuka fjädrar kränger mer. Ordet används också om båtar som lutar i vind och vågor. Något annat är när bilen glider åt sidan på vägen: då lutar den inte, utan tappar greppet.',
 'ja': '{車|くるま}が「kränga」すると、カーブで{車|くるま}{全体|ぜんたい}が{外側|そとがわ}に{傾|かたむ}き、{乗|の}っている{人|ひと}はドアのほうに{押|お}しつけられます。{背|せ}の{高|たか}い{車|くるま}やばねの{柔|やわ}らかい{車|くるま}はよく{傾|かたむ}きます。{風|かぜ}や{波|なみ}で{傾|かたむ}く{船|ふね}にも{使|つか}います。{車|くるま}が{道|みち}の{上|うえ}で{横|よこ}に{滑|すべ}るのは{別|べつ}のことで、そのときは{傾|かたむ}くのではなく、タイヤのグリップを{失|うしな}っています。'})
fix('s.antisladdsystem.1', defSv='Ett system i bilen som bromsar enskilda hjul automatiskt när bilen börjar glida åt sidan på vägen.',
 defJa='{車|くるま}が{道|みち}の{上|うえ}で{横|よこ}に{滑|すべ}り{始|はじ}めると、{自動的|じどうてき}に{一|ひと}つ{一|ひと}つの{車輪|しゃりん}にブレーキをかける{装置|そうち}。',
 explanation={'sv': 'Om bilen börjar glida åt sidan i en kurva känner antisladdsystemet det direkt. Det bromsar då ett eller flera hjul på egen hand, så att bilen går dit föraren styr. På instrumentbrädan blinkar en lampa när systemet arbetar. ABS-bromsar är något annat: de gör att hjulen inte låser sig när man själv bromsar.',
  'ja': 'カーブで{車|くるま}が{横|よこ}に{滑|すべ}り{始|はじ}めると、{横滑|よこすべ}り{防止装置|ぼうしそうち}はすぐにそれを{感知|かんち}します。そして{一|ひと}つまたは{複数|ふくすう}の{車輪|しゃりん}に{自動|じどう}でブレーキをかけ、{車|くるま}がドライバーの{思|おも}う{方向|ほうこう}に{進|すす}むようにします。{装置|そうち}が{働|はたら}いているときは、{計器盤|けいきばん}のランプが{点滅|てんめつ}します。ABSブレーキは{別|べつ}のもので、{自分|じぶん}でブレーキをかけたときに{車輪|しゃりん}がロックしないようにするものです。'})
fix('s.startmotor.1', defSv='En liten motor som går på el och får den stora motorn att börja gå när man startar bilen.')
fix('s.kablage.1', explanation={
 'sv': 'Kablaget går genom hela bilen, mellan batteriet, lamporna och de små datorer som styr bilen. Kablarna är ofta samlade i tjocka knippen med plast runt. Om möss äter på kablaget kan det bli konstiga fel på elen i bilen. En kabel är en enda ledning; kablage är alla tillsammans.',
 'ja': '{配線|はいせん}は、バッテリー、ランプ、{車|くるま}を{制御|せいぎょ}する{小|ちい}さなコンピューターの{間|あいだ}をつないで、{車|くるま}{全体|ぜんたい}に{通|とお}っています。ケーブルはたいていプラスチックで{包|つつ}まれた{太|ふと}い{束|たば}になっています。ネズミが{配線|はいせん}をかじると、{車|くるま}の{電気|でんき}に{変|へん}な{故障|こしょう}が{起|お}きることがあります。「kabel」は1{本|ぽん}のケーブル、「kablage」はそれ{全体|ぜんたい}です。'})
reading = ('El i bilen och bilen på vägen', [
 'En modern bil är full av el. Bilens elsystem består av bilbatteriet, kablar, säkringar, lampor och många små datorer. Alla kablar i bilen kallas tillsammans kablaget. De är ofta samlade i tjocka knippen med plast runt och går genom hela bilen.',
 'När man startar bilen slår man först på tändningen med nyckeln eller en knapp. Då får lamporna och instrumenten ström. Sedan får startmotorn, en liten motor som går på el, den stora motorn att börja gå. Startmotorn tar mycket ström från bilbatteriet. När det är mycket kallt ger batteriet mindre ström, och därför kan det vara svårt att starta bilen en vinterdag.',
 'Om något elektriskt slutar fungera, till exempel lamporna eller radion, kan en säkring ha gått. Alla säkringar sitter i en säkringsdosa, ofta under ratten eller framme vid motorn. En säkring går när det blir för mycket ström, och den skyddar då kablaget mot att bli för varmt.',
 'Bilens väghållning, alltså hur bra den håller sig kvar på vägen och går dit föraren styr, beror bland annat på däcken, stötdämparna och bilens form. Höga bilar kränger mer i kurvor än låga, och det kan kännas obehagligt för den som sitter i bilen. Ett antisladdsystem hjälper föraren: om bilen börjar glida åt sidan bromsar systemet ett eller flera hjul på egen hand. Alla nya bilar i EU har ett sådant system.',
 'När man jämför bilar kan man också titta på svängradien. Den säger hur liten cirkel bilen kan köra runt i när ratten är vriden så långt det går. En liten bil med kort svängradie är lätt att vända och parkera på en smal gata.'],
 [ch('q1', 'detail', 'Var sitter bilens säkringar?', ['I en säkringsdosa', 'I startmotorn', 'I bilbatteriet', 'I tändningen'],
     'Alla säkringar sitter i en säkringsdosa, ofta under ratten eller framme vid motorn.', 'ヒューズはすべてヒューズボックスに{入|はい}っていて、ハンドルの{下|した}かエンジンのそばにあることが{多|おお}いです。'),
  tf('q2', 'detail', 'Höga bilar kränger mindre i kurvor än låga.', False,
     'Höga bilar kränger mer i kurvor än låga, och det kan kännas obehagligt för den som sitter i bilen.', '{背|せ}の{高|たか}い{車|くるま}は、{低|ひく}い{車|くるま}よりカーブで{大|おお}きく{傾|かたむ}きます。'),
  ch('q3', 'usage', 'Vad slår man på först när man ska starta bilen?', ['Tändningen', 'Antisladdsystemet', 'Säkringsdosan', 'Kablaget'],
     'När man startar bilen slår man först på tändningen med nyckeln eller en knapp.', 'エンジンをかけるときは、まずキーやボタンでイグニッションを{入|い}れます。'),
  tf('q4', 'inference', 'Det kan vara svårare att starta bilen en kall vinterdag.', True,
     'När det är mycket kallt ger batteriet mindre ström, och därför kan det vara svårt att starta bilen en vinterdag.', 'とても{寒|さむ}いとバッテリーの{電気|でんき}が{弱|よわ}くなるので、{冬|ふゆ}はエンジンがかかりにくいことがあります。'),
  ch('q5', 'inference', 'Vilken bil är lättast att parkera på en smal gata?', ['En liten bil med kort svängradie', 'En hög bil som kränger mycket', 'En bil med ett stort bilbatteri', 'En stor bil med lång svängradie'],
     'En liten bil med kort svängradie är lätt att vända och parkera på en smal gata.', '{最小回転半径|さいしょうかいてんはんけい}の{小|ちい}さい{小型車|こがたしゃ}は、{狭|せま}い{道|みち}でも{向|む}きを{変|か}えたり{駐車|ちゅうしゃ}したりしやすいです。')])
conv = ('Ni pratar om bilar och om att köra på vintern.',
 ['Har du kört bil i snö eller på is? Hur kändes det?', 'Vad gör du om bilen inte startar?',
  'Vad tittar du på när du jämför bilar?', 'Tycker du att alla nya bilar ska ha mycket teknik? Varför?'])
fd(78, 'bilens-el-och-vaghallning', 'Bilens el och väghållning', '{車|くるま}の{電気系統|でんきけいとう}と{走行安定性|そうこうあんていせい}',
   'Lär dig förklara hur bilens el fungerar när man startar och vad som händer när något slutar fungera, och beskriva hur en bil beter sig på vägen.',
   'エンジンをかけるときに{車|くるま}の{電気|でんき}がどう{働|はたら}くか、{何|なに}かが{動|うご}かなくなったときに{何|なに}が{起|お}きているかを{説明|せつめい}し、{道路|どうろ}での{車|くるま}の{挙動|きょどう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fordon', 'bil'])
