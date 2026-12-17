import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.fjäderdräkt.1', examples=[{'sv': 'Domherren har en vacker fjäderdräkt.', 'ja': 'ウソは{美|うつく}しい{羽色|はいろ}をしています。'},
    {'sv': 'Unga måsar har en brun fjäderdräkt med små fläckar.', 'ja': '{若|わか}いカモメは、{小|ちい}さな{斑点|はんてん}のある{茶色|ちゃいろ}の{羽|はね}をしています。'}])
fix('s.strimmig.1', explanation={'sv': 'Strimmig används om mönster av många smala linjer, ofta i olika riktningar och inte helt raka. Om breda och raka ränder, som på en tröja, säger man oftare att något har ränder.',
    'ja': '「strimmig」は、{細|ほそ}い{線|せん}がたくさんある{模様|もよう}に{使|つか}います。{線|せん}はいろいろな{方向|ほうこう}を{向|む}いていて、まっすぐとは{限|かぎ}りません。セーターのような{太|ふと}くてまっすぐなしま{模様|もよう}には、ふつう「ränder（しま）」という{言葉|ことば}を{使|つか}います。'})

reading = ('Vad näbben berättar', [
 'Ingrid är lärare och har tagit med sin klass till ett naturhistoriskt museum. I ett stort rum står fåglar från hela Sverige. – Titta på näbbarna, säger Ingrid. Näbbens form visar vad fågeln äter.',
 'Örnen och ugglan har kraftiga, krokiga näbbar som de river kött med. Hackspetten har en lång, spetsig näbb som den slår hål i träd med. Domherren har en kort och tjock näbb för att öppna frön, och gräsanden har en bred, platt näbb.',
 'Sedan pratar Ingrid om fjädrar. Närmast kroppen har fåglarna mjukt dun som håller dem varma. Över dunet sitter större fjädrar, och de längsta fjädrarna på vingarna och stjärten använder de när de flyger. Vissa fåglar har också en tofs på huvudet. Fåglarna putsar sina fjädrar varje dag, och sjöfåglarnas fjädrar är nästan vattentäta.',
 '– Fjädrarna blir gamla, säger Ingrid. Därför ruggar fåglarna och får nya fjädrar, ofta en gång om året. Många hanar har en färgglad praktdräkt på våren. Gräsandhanen har grönt huvud, men honan är brun och oansenlig.',
 '– Varför är honan så tråkig? frågar en elev. – Hon sitter på äggen, svarar Ingrid. Med en brun och strimmig fjäderdräkt syns hon nästan inte i gräset. Det skyddar både henne och ungarna.',
 ], [
  ch('q1', 'detail', 'Vad visar näbbens form, enligt Ingrid?', ['Vad fågeln äter', 'Hur gammal fågeln är', 'Var fågeln bor', 'Hur snabbt fågeln flyger'],
     'Näbbens form visar vad fågeln äter.', 'くちばしの{形|かたち}は、その{鳥|とり}が{何|なに}を{食|た}べるかを{示|しめ}しています。'),
  ch('q2', 'detail', 'Vilken fågel har en kort och tjock näbb för att öppna frön?', ['Domherren', 'Örnen', 'Hackspetten', 'Gräsanden'],
     'Domherren har en kort och tjock näbb för att öppna frön …', 'ウソは{種|たね}を{割|わ}るための{短|みじか}くて{太|ふと}いくちばしを{持|も}っています。'),
  ch('q3', 'usage', 'Vad betyder det att fåglarna ruggar?', ['De får nya fjädrar', 'De bygger bo', 'De flyger söderut', 'De sjunger på morgonen'],
     'Därför ruggar fåglarna och får nya fjädrar …', '{換羽|かんう}とは、{羽|はね}が{新|あたら}しく{生|は}え{変|か}わることです。'),
  tf('q4', 'detail', 'Dunet sitter närmast kroppen och håller fåglarna varma.', True,
     'Närmast kroppen har fåglarna mjukt dun som håller dem varma.', '{綿羽|めんう}は{体|からだ}のすぐ{近|ちか}くにあり、{鳥|とり}を{暖|あたた}かく{保|たも}ちます。'),
  tf('q5', 'inference', 'Honan hos gräsanden har lika färgglad fjäderdräkt som hanen.', False,
     'Gräsandhanen har grönt huvud, men honan är brun och oansenlig.', 'マガモのメスは{茶色|ちゃいろ}で{地味|じみ}です。'),
 ])
conv = ('Ni pratar om hur fåglar ser ut och varför.',
 ['Vilken fågel tycker du har den vackraste fjäderdräkten?', 'Har du ett täcke eller en jacka med dun?', 'Varför tror du att honorna ofta är mindre färgglada än hanarna?', 'Vilken näbb skulle du vilja ha om du var en fågel?'])
v3(84, 'nabbar-och-fjaderdrakt', 'Näbbar och fjäderdräkt', '{嘴|くちばし}と{羽毛|うもう}',
   'Lär dig vad näbbens form berättar om vad en fågel äter, vad fjädrar och dun har för uppgifter och varför hanar och honor ofta ser olika ut.',
   'くちばしの{形|かたち}から{鳥|とり}が{何|なに}を{食|た}べるかがわかること、{羽|はね}と{綿羽|めんう}の{役割|やくわり}、そしてなぜオスとメスの{見|み}た{目|め}がよくちがうのかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'fåglar'],
   factSources=[{'text': 'Näbbens form hänger ihop med vad fågeln äter: krokig hos rovfåglar, spetsig och kraftig hos hackspettar, kort och tjock hos fröätare som domherren och bred och platt hos änder.', 'source': 'Nationalencyklopedin, ”näbb”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Dunet närmast kroppen isolerar. De flesta fåglar ruggar minst en gång om året, och änder och gäss tappar alla vingpennor på en gång och kan inte flyga på några veckor.', 'source': 'Nationalencyklopedin, ”ruggning”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Hos många arter, till exempel gräsand, har hanen praktdräkt, medan honan är brun och svår att se när hon ruvar.', 'source': 'Nationalencyklopedin, ”gräsand”, ”fjäderdräkt”', 'checked': '2026-12-02', 'recheck': 'aldrig'}])
