import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från höga berg till regnskog', [
 'Längs hela västra sidan av Sydamerika går Anderna, världens längsta bergskedja. Den är ungefär 7 000 kilometer lång och går genom sju länder. Många berg är över 6 000 meter höga. Snögränsen ligger högt, eftersom bergen ligger nära ekvatorn, men på de högsta topparna finns det snö och glaciärer hela året.',
 'Människor har bott högt uppe i Anderna i tusentals år. Där odlar man potatis och quinoa, som klarar kyla och tunn luft. Lamor används för att bära saker på de smala vägarna i bergen, och av alpacka får man varm och mjuk ull. Över bergen flyger kondoren, en av världens största fåglar. Den kan glida länge på vinden utan att röra vingarna.',
 'På västra sidan av Anderna, mellan bergen och Stilla havet, ligger Atacamaöknen. Den är en av de torraste platserna på jorden, och på vissa ställen har det inte regnat på många år. Luften är så torr och klar att flera av världens största teleskop har byggts där.',
 'På östra sidan ser det helt annorlunda ut. Där börjar Amazonas regnskog, den största regnskogen i världen. Vattnet från bergen rinner ner mot öster och bildar Amazonasfloden, som har mer vatten än någon annan flod. Den rinner genom norra Sydamerika ut i Atlanten.',
 'I regnskogen lever fler arter än nästan någon annanstans. I träden hänger sengångaren, som rör sig så långsamt att det växer alger i dess päls. I floden finns pirayor med vassa tänder, och i vattnet och längs stränderna lever anakondan, en av världens största ormar.'],
 [ch('q1', 'detail', 'Hur lång är Anderna?', ['Ungefär 7 000 kilometer', 'Ungefär 700 kilometer', 'Ungefär 6 000 meter', 'Ungefär 70 000 kilometer'],
     'Den är ungefär 7 000 kilometer lång och går genom sju länder.', 'アンデス{山脈|さんみゃく}は{長|なが}さ{約|やく}7000キロメートルで、7つの{国|くに}を{通|とお}っています。'),
  ch('q2', 'usage', 'Vad får man av alpacka?', ['Varm och mjuk ull', 'Mat som liknar ris', 'Hjälp att bära saker', 'Mjölk'],
     'Lamor används för att bära saker på de smala vägarna i bergen, och av alpacka får man varm och mjuk ull.', 'アルパカの{毛|け}からは、{暖|あたた}かくてやわらかい{毛糸|けいと}がとれます。'),
  tf('q3', 'inference', 'Atacamaöknen är en bra plats för stora teleskop.', True,
     'Luften är så torr och klar att flera av världens största teleskop har byggts där.', '{空気|くうき}がとても{乾燥|かんそう}して{澄|す}んでいるので、{世界最大級|せかいさいだいきゅう}の{望遠鏡|ぼうえんきょう}がいくつも{建|た}てられています。'),
  tf('q4', 'detail', 'Amazonasfloden rinner ut i Stilla havet.', False,
     'Den rinner genom norra Sydamerika ut i Atlanten.', 'アマゾン{川|がわ}は{南|みなみ}アメリカ{北部|ほくぶ}を{流|なが}れて{大西洋|たいせいよう}に{注|そそ}ぎます。'),
  ch('q5', 'detail', 'Varför växer det alger i sengångarens päls?', ['Den rör sig mycket långsamt', 'Den lever i floden', 'Den äter alger', 'Den lever i öknen'],
     'I träden hänger sengångaren, som rör sig så långsamt att det växer alger i dess päls.', 'ナマケモノはとてもゆっくり{動|うご}くので、{毛|け}の{中|なか}に{藻|も}が{生|は}えます。')])
conv = ('Ni pratar om Sydamerikas berg, öknar och regnskog.',
 ['Har du ätit quinoa? Hur lagar man den?', 'Skulle du vilja resa till Anderna eller till Amazonas? Varför?',
  'Vilket av djuren i texten tycker du är mest spännande?', 'Hur tror du att det är att bo på 4 000 meters höjd?'])
fd(488, 'anderna-och-amazonas', 'Anderna och Amazonas', 'アンデスとアマゾン',
   'Lär dig beskriva hur Anderna skapar mycket olika miljöer i Sydamerika, från höga berg och torr öken till regnskog, och hur människor och djur lever där.',
   'アンデス{山脈|さんみゃく}が{高|たか}い{山|やま}や{乾燥|かんそう}した{砂漠|さばく}から{熱帯雨林|ねったいうりん}まで、{南|みなみ}アメリカにさまざまな{環境|かんきょう}をつくっていること、そしてそこで{人|ひと}や{動物|どうぶつ}がどう{暮|く}らしているかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'Sydamerika'])
