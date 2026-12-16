import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att vårda och laga naturen', [
 'Naturvård är arbete för att skydda naturen och ta hand om den, så att djur och växter kan leva kvar. Det första steget är att veta var naturvärdena finns. Forskare och länsstyrelser letar efter platser med gamla träd, död ved, sällsynta arter eller ovanliga miljöer. En plats med höga naturvärden kan bedömas som skyddsvärd, och då kan den bli ett naturreservat.',
 'Men det räcker inte alltid att skydda ett område. Många miljöer behöver skötsel. En gammal äng växer igen med buskar och träd om ingen slår gräset eller låter djur beta där. Då försvinner blommorna och insekterna som behöver ängen.',
 'Vissa arter behöver till och med brand. Förr brann skogen ofta efter blixtnedslag, och många skalbaggar och svampar lever bara i bränd skog. I dag släcks bränderna snabbt. Därför gör man ibland en naturvårdsbränning: man bränner en del av skogen med flit och under kontroll.',
 'Också i skogsbruket ska man ta naturhänsyn. När man hugger skog ska man lämna kvar gamla träd och död ved. Längs sjöar och bäckar ska det finnas en kantzon med träd och buskar. Den ger skugga åt vattnet och stoppar jord och näring från att rinna ut i det.',
 'När naturen redan är skadad, kan man försöka laga den. Det kallas restaurering. Förr grävde man diken för att göra våtmarker torra. Nu kan man fylla igen dikena, så att marken blir blöt igen. I många åar har dammar byggts. En damm är ett vandringshinder för fiskar som laxen, som måste simma uppströms för att lägga sina ägg. Om man river dammen eller bygger en väg förbi den, kan fisken komma tillbaka.'],
 [ch('q1', 'detail', 'Vad händer med en gammal äng utan skötsel?', ['Den växer igen med buskar och träd', 'Den blir en våtmark', 'Den får fler blommor', 'Den brinner'],
     'En gammal äng växer igen med buskar och träd om ingen slår gräset eller låter djur beta där.', '{誰|だれ}も{草|くさ}を{刈|か}ったり{家畜|かちく}に{草|くさ}を{食|た}べさせたりしないと、{古|ふる}い{草地|くさち}は{低木|ていぼく}や{木|き}に{覆|おお}われてしまいます。'),
  ch('q2', 'inference', 'Varför gör man naturvårdsbränningar?', ['Vissa arter lever bara i bränd skog', 'Man vill få bort gamla träd', 'Skogen ska bli en äng', 'Det ger mer virke'],
     'Förr brann skogen ofta efter blixtnedslag, och många skalbaggar och svampar lever bara i bränd skog.', '{多|おお}くの{甲虫|こうちゅう}やキノコは{焼|や}けた{森|もり}にしかすめないからです。'),
  tf('q3', 'detail', 'En kantzon ger skugga åt vattnet.', True,
     'Den ger skugga åt vattnet och stoppar jord och näring från att rinna ut i det.', '{緩衝帯|かんしょうたい}は{水|みず}に{日陰|ひかげ}をつくり、{土|つち}や{養分|ようぶん}が{水|みず}に{流|なが}れ{込|こ}むのを{防|ふせ}ぎます。'),
  ch('q4', 'usage', 'Vad gör man med dikena när man restaurerar en våtmark?', ['Man fyller igen dem', 'Man gräver fler', 'Man bygger dammar i dem', 'Man bränner dem'],
     'Nu kan man fylla igen dikena, så att marken blir blöt igen.', '{溝|みぞ}を{埋|う}めると、{土地|とち}はまたぬれた{状態|じょうたい}に{戻|もど}ります。'),
  tf('q5', 'detail', 'En damm hjälper laxen att simma uppströms.', False,
     'En damm är ett vandringshinder för fiskar som laxen, som måste simma uppströms för att lägga sina ägg.', 'ダムは、{産卵|さんらん}のために{上流|じょうりゅう}へ{泳|およ}ぐサケなどの{魚|さかな}の{移動|いどう}を{妨|さまた}げます。')])
conv = ('Ni pratar om hur man kan skydda och laga naturen.',
 ['Vilka platser nära dig tycker du är skyddsvärda?', 'Vad tycker du om att man bränner skog med flit för att hjälpa arter?',
  'Ska man riva gamla dammar för att hjälpa fiskarna, även om de ger el?', 'Har du själv varit med och arbetat med naturvård?'])
fd(486, 'naturvard', 'Naturvård', '{自然保護|しぜんほご}',
   'Lär dig förklara hur man hittar och skyddar värdefull natur, varför den behöver skötsel och hur man kan laga natur som har skadats.',
   '{価値|かち}のある{自然|しぜん}をどう{見|み}つけて{守|まも}るか、なぜ{手入|てい}れが{必要|ひつよう}なのか、そして{傷|きず}ついた{自然|しぜん}をどう{再生|さいせい}できるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['naturvård', 'ekologi'])
