import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.klocktorn.1', examples=[{'sv': 'Vi ses under klocktornet på torget.', 'ja': '{広場|ひろば}の{時計塔|とけいとう}の{下|した}で{会|あ}いましょう。'}])
fix('s.monument.1', explanation={
    'sv': 'Ett monument är något stort som man har byggt eller ställt upp för att minnas en viktig person eller något viktigt som har hänt. Det kan vara en figur av sten eller metall, en hög sten, ett torn eller en hel byggnad. Ordet används också om mycket gamla och kända byggnader.',
    'ja': '「monument」は、{大切|たいせつ}な{人物|じんぶつ}や{出来事|できごと}を{記念|きねん}するために{建|た}てたり{置|お}いたりした{大|おお}きなものです。{石|いし}や{金属|きんぞく}の{像|ぞう}、{大|おお}きな{石|いし}、{塔|とう}、{建物|たてもの}{全体|ぜんたい}のこともあります。とても{古|ふる}くて{有名|ゆうめい}な{建造物|けんぞうぶつ}にも{使|つか}います。'})
fix('s.utsiktsplats.1', defSv='En hög plats där man kan se långt åt alla håll.', defJa='{遠|とお}くまで{見渡|みわた}せる{高|たか}い{場所|ばしょ}。')
fix('s.välkänd.1', examples=[{'sv': 'Klocktornet på torget är välkänt i hela staden.', 'ja': '{広場|ひろば}の{時計塔|とけいとう}は{町中|まちじゅう}でよく{知|し}られています。'}],
    explanation={'sv': 'Välkänd betyder att många människor redan vet vad något är eller var det ligger. Om man ska träffas på en välkänd plats behöver man inte förklara vägen. Man kan säga att en plats, ett namn eller ett problem är välkänt.',
    'ja': '{多|おお}くの{人|ひと}が、それが{何|なに}か、どこにあるかをすでに{知|し}っているという{意味|いみ}です。よく{知|し}られた{場所|ばしょ}で{待|ま}ち{合|あ}わせるなら、{道|みち}を{説明|せつめい}する{必要|ひつよう}がありません。{場所|ばしょ}や{名前|なまえ}、{問題|もんだい}について「よく{知|し}られている」と{言|い}うことができます。'})
reading = ('Takeshi hälsar på', [
 'Takeshi är på besök hos sin vän Nils, som bor i en gammal stad vid en flod. De bestämmer att de ska ses under klocktornet på torget. – Du hittar det lätt, säger Nils. Det är stadens mest välkända landmärke.',
 'Klockan elva börjar en stadsvandring vid klocktornet. En guide visar gruppen runt i två timmar. Hon berättar att klocktornet är över trehundra år gammalt och att klockorna fortfarande ringer varje timme.',
 'Sedan går de över den gamla bron. Den är byggd av sten och är en populär turistattraktion. Många tar bilder där. På andra sidan floden står ett monument över de människor som byggde bron.',
 'Efter lunch vill Nils visa en sevärdhet som inte många turister känner till. De går upp för en lång trappa till en utsiktsplats på ett berg. Därifrån ser de hela staden: floden, bron och klocktornet.',
 '– Det här är den plats i staden som jag tycker mest om, säger Nils. Takeshi tar en bild och skickar den till sin familj i Japan. ”Jag förstår varför Nils tycker om sin stad”, skriver han.'],
 [ch('q1', 'detail', 'Var ska Takeshi och Nils ses?', ['Under klocktornet på torget', 'På den gamla bron', 'Vid monumentet', 'På utsiktsplatsen'],
     'De bestämmer att de ska ses under klocktornet på torget.', '{広場|ひろば}の{時計塔|とけいとう}の{下|した}で{会|あ}うことにします。'),
  tf('q2', 'usage', 'Klocktornet är svårt att hitta.', False,
     'Det är stadens mest välkända landmärke.', '{時計塔|とけいとう}は{町|まち}でいちばんよく{知|し}られた{目印|めじるし}なので、すぐ{見|み}つかります。'),
  ch('q3', 'detail', 'Hur länge håller stadsvandringen på?', ['Två timmar', 'En timme', 'Trehundra minuter', 'Hela dagen'],
     'En guide visar gruppen runt i två timmar.', 'ガイドが2{時間|じかん}グループを{案内|あんない}します。'),
  ch('q4', 'usage', 'Varför står det ett monument på andra sidan floden?', ['För att minnas dem som byggde bron', 'För att visa vägen till klocktornet', 'För att turister ska kunna sitta där', 'För att visa tiden'],
     'På andra sidan floden står ett monument över de människor som byggde bron.', '{橋|はし}を{造|つく}った{人|ひと}たちを{記念|きねん}するための{記念碑|きねんひ}です。'),
  tf('q5', 'inference', 'Utsiktsplatsen är en plats där det brukar finnas många turister.', False,
     'Efter lunch vill Nils visa en sevärdhet som inte många turister känner till.', 'ニルスが{案内|あんない}したのは、{観光客|かんこうきゃく}があまり{知|し}らない{名所|めいしょ}です。')])
conv = ('En vän kommer och hälsar på, och du vill visa din stad.',
 ['Vilket är det mest välkända landmärket i din stad?', 'Vilka sevärdheter skulle du visa en gäst?',
  'Har du gått på en stadsvandring med guide? Var?', 'Finns det en utsiktsplats nära där du bor? Vad ser man därifrån?'])
vd(187, 'visa-staden-for-en-gast', 'Visa staden för en gäst', 'お{客|きゃく}さんに{町|まち}を{案内|あんない}する',
   'Lär dig berätta om kända platser i en stad, bestämma var ni ska ses och visa en gäst runt.',
   '{町|まち}の{有名|ゆうめい}な{場所|ばしょ}について{話|はな}し、{待|ま}ち{合|あ}わせ{場所|ばしょ}を{決|き}め、お{客|きゃく}さんを{案内|あんない}できるようになります。',
   'B1', reading, conv, tags=['samhälle', 'stad', 'turism'])
