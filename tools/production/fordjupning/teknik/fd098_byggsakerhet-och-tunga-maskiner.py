import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.markvibrator.1', explanation={
 'sv': 'En markvibrator gör marken hård, så att den inte sjunker senare. Den används på små ytor, där stora maskiner inte kommer fram. Man använder den innan man lägger plattor eller gör en grund. Maskinen skakar hela tiden och låter mycket, så man har hörselskydd när man kör den.',
 'ja': 'プレートコンパクターは、あとで{沈|しず}まないように{地面|じめん}を{固|かた}くします。{大|おお}きな{機械|きかい}が{入|はい}れない{狭|せま}い{場所|ばしょ}で{使|つか}います。{敷石|しきいし}を{敷|し}いたり{基礎|きそ}を{作|つく}ったりする{前|まえ}に{使|つか}います。{機械|きかい}はずっと{振動|しんどう}していて{音|おと}が{大|おお}きいので、{使|つか}うときは{耳|みみ}を{守|まも}る{道具|どうぐ}をつけます。'})
fix('s.vält.1', defSv='En tung maskin med stora rullar som trycker ihop marken eller ytan på en ny väg, så att den blir hård och slät.',
 defJa='{大|おお}きな{円筒|えんとう}で{地面|じめん}や{新|あたら}しい{道路|どうろ}の{表面|ひょうめん}を{押|お}し{固|かた}めて{平|たい}らにする{重|おも}い{機械|きかい}。',
 explanation={'sv': 'En vält har en eller två stora rullar av stål i stället för vanliga hjul. När den kör över grus eller över ytan på en ny väg blir den hård och slät. Vältar ser man mest när man bygger vägar och parkeringar. På små ytor, till exempel runt ett hus, använder man i stället en markvibrator som man går bakom.',
  'ja': 'ローラーには、ふつうのタイヤのかわりに{鋼鉄|こうてつ}の{大|おお}きな{円筒|えんとう}が{一|ひと}つか{二|ふた}つついています。{砂利|じゃり}や{新|あたら}しい{道路|どうろ}の{表面|ひょうめん}の{上|うえ}を{走|はし}ると、{固|かた}くて{平|たい}らになります。ローラーは{主|おも}に{道路|どうろ}や{駐車場|ちゅうしゃじょう}を{作|つく}るときに{見|み}られます。{家|いえ}のまわりなど{狭|せま}い{場所|ばしょ}では、{後|うし}ろを{歩|ある}いて{操作|そうさ}するプレートコンパクターを{使|つか}います。'})
fix('s.manövrera.2', defSv='Handla skickligt och lite i hemlighet för att få som man vill, till exempel i politik.',
 defJa='{政治|せいじ}などで、{自分|じぶん}の{望|のぞ}むものを{得|え}るために、うまく、{少|すこ}しひそかに{行動|こうどう}する。')
reading = ('Regler och maskiner på bygget', [
 'Ett bygge är en farlig arbetsplats, och därför finns det många regler. Runt bygget står ett byggstängsel, så att människor som inte arbetar där inte kan komma in. Särskilt barn kan tycka att ett bygge är spännande, men det är farligt att leka där.',
 'Den som ska arbeta på ett bygge får först en säkerhetsintroduktion. Där får man veta vilka risker det finns, var man får gå, vilken skyddsutrustning man ska ha och vad man ska göra vid en olycka. Varje dag skriver alla in sig i personalliggaren när de kommer och skriver ut sig när de går. Då vet man vilka som är på bygget om det blir en brand. Skatteverket kan också kontrollera listan.',
 'På bygget arbetar många tunga maskiner. När grunden eller ett bjälklag ska gjutas kommer betongbilen. Den har en stor trumma som snurrar, så att betongen inte stelnar på vägen. Om bilen inte kan komma fram tar man hjälp av en betongpump, som har en lång arm med ett rör. Genom röret kan betongen pumpas högt upp eller långt in på bygget.',
 'Innan man gjuter eller lägger plattor måste marken vara hård. På stora ytor kör man en vält, en tung maskin med stora rullar av stål. På små ytor använder man en markvibrator, som man går bakom och styr. När man i stället ska ta bort gammal betong eller kakel använder man en bilningshammare, som slår mycket snabbt och hårt.',
 'Om det inte finns el på bygget kan man använda ett elverk, en maskin med en motor som gör el. Den ger avgaser och måste stå utomhus. Alla maskiner kräver att föraren kan manövrera dem säkert. Därför får bara den som har lärt sig en maskin köra den.'],
 [ch('q1', 'detail', 'Varför snurrar trumman på betongbilen?', ['Så att betongen inte stelnar', 'Så att betongen blir varm', 'Så att bilen kan köra fortare', 'Så att marken blir hård'],
     'Den har en stor trumma som snurrar, så att betongen inte stelnar på vägen.', 'ミキサー{車|しゃ}のドラムは、{途中|とちゅう}でコンクリートが{固|かた}まらないように{回|まわ}り{続|つづ}けます。'),
  tf('q2', 'detail', 'Alla skriver in sig i personalliggaren när de kommer till bygget.', True,
     'Varje dag skriver alla in sig i personalliggaren när de kommer och skriver ut sig när de går.', '{毎日|まいにち}、{全員|ぜんいん}が{来|き}たときと{帰|かえ}るときに{作業員|さぎょういん}{名簿|めいぼ}に{記録|きろく}します。'),
  ch('q3', 'usage', 'Vilken maskin använder man för att ta bort gammalt kakel?', ['En bilningshammare', 'En vält', 'En betongpump', 'Ett elverk'],
     'När man i stället ska ta bort gammal betong eller kakel använder man en bilningshammare, som slår mycket snabbt och hårt.', '{古|ふる}いコンクリートやタイルを{取|と}り{除|のぞ}くときは、はつり{機|き}を{使|つか}います。'),
  tf('q4', 'inference', 'Man kan ställa ett elverk i ett rum utan fönster.', False,
     'Den ger avgaser och måste stå utomhus.', '{発電機|はつでんき}は{排気|はいき}ガスを{出|だ}すので、{外|そと}に{置|お}かなければなりません。'),
  ch('q5', 'inference', 'Varför är personalliggaren viktig vid en brand?', ['Man vet vilka som är på bygget', 'Den visar var elverket står', 'Den gör att branden slutar', 'Den visar var man får gå'],
     'Då vet man vilka som är på bygget om det blir en brand.', '{名簿|めいぼ}があれば、{火事|かじ}のときに{誰|だれ}が{現場|げんば}にいるかがわかります。')])
conv = ('Ni pratar om säkerhet på arbetsplatser.',
 ['Har du fått en säkerhetsintroduktion på ett jobb? Vad handlade den om?', 'Vilka regler för säkerhet finns där du arbetar eller studerar?',
  'Finns det något bygge nära där du bor? Hur märks det?', 'Vilken maskin på ett bygge tror du är svårast att manövrera?'])
fd(98, 'byggsakerhet-och-tunga-maskiner', 'Byggsäkerhet och tunga maskiner', '{建設|けんせつ}{現場|げんば}の{安全|あんぜん}と{重機|じゅうき}',
   'Lär dig förklara vilka regler som gäller för den som arbetar på ett bygge och vad de tunga maskinerna används till när man gjuter och förbereder marken.',
   '{建設|けんせつ}{現場|げんば}で{働|はたら}く{人|ひと}が{守|まも}る{規則|きそく}と、コンクリートを{流|なが}し{込|こ}んだり{地面|じめん}を{準備|じゅんび}したりするときに{重機|じゅうき}が{何|なに}に{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'säkerhet'])
