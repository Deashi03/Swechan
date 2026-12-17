import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att studera det minsta med de största maskinerna', [
 'För att förstå de minsta delarna av materia har forskarna byggt några av världens största maskiner. En partikelaccelerator får små partiklar, till exempel protoner, att åka nästan lika fort som ljuset. Den största ligger i en tunnel under marken vid gränsen mellan Schweiz och Frankrike. Den är en ring som är 27 kilometer lång.',
 'I partikelacceleratorn går två partikelstrålar åt olika håll i rör med vakuum. Starka magneter böjer strålarna så att de följer ringen. På några ställen får man strålarna att krocka. Runt de platserna står detektorer som är stora som hus. De visar vilka nya partiklar som bildas vid krocken och vart de tar vägen. På det sättet kan man skapa förhållanden som liknar dem strax efter big bang, när universum var mycket tätt och hett.',
 'I partikelacceleratorer kan man också göra antimateria. För varje sorts partikel finns en tvilling med samma massa men motsatt laddning. Elektronens tvilling heter positron. När en positron möter en elektron, försvinner båda och blir till energi. Ingen vet säkert varför universum nästan bara består av vanlig materia.',
 'Andra partiklar studerar man utan partikelacceleratorer. Neutriner är mycket lätta partiklar som går rakt igenom nästan allt. Varje sekund går miljarder neutriner från solen genom din kropp. För att fånga några av dem har Japan byggt en enorm detektor djupt under ett berg.',
 'En stor forskningsanläggning är för dyr för ett enda universitet, så många länder brukar betala tillsammans. I Lund finns två sådana forskningsanläggningar. Dit kommer forskare från hela världen. En del av dem arbetar med frågor från kvantmekaniken, som sammanflätning, och med att bygga en kvantdator som en dag kan lösa problem som vanliga datorer inte klarar.'],
 [ch('q1', 'detail', 'Hur lång är ringen i världens största partikelaccelerator?', ['27 kilometer', '27 meter', '2,7 kilometer', '270 kilometer'],
     'Den är en ring som är 27 kilometer lång.', '{世界最大|せかいさいだい}の{粒子加速器|りゅうしかそくき}は、{長|なが}さ27キロメートルの{輪|わ}です。'),
  ch('q2', 'usage', 'Vad gör detektorerna i en partikelaccelerator?', ['De visar vilka nya partiklar som bildas', 'De böjer partikelstrålarna', 'De gör partiklarna snabbare', 'De kyler maskinen'],
     'De visar vilka nya partiklar som bildas vid krocken och vart de tar vägen.', '{検出器|けんしゅつき}は、{衝突|しょうとつ}でどんな{新|あたら}しい{粒子|りゅうし}ができ、どこへ{行|い}くかを{示|しめ}します。'),
  tf('q3', 'detail', 'En positron har samma laddning som en elektron.', False,
     'För varje sorts partikel finns en tvilling med samma massa men motsatt laddning.', '{陽電子|ようでんし}は{電子|でんし}と{同|おな}じ{質量|しつりょう}ですが、{電荷|でんか}は{反対|はんたい}です。'),
  tf('q4', 'detail', 'Neutriner från solen går genom vår kropp hela tiden.', True,
     'Varje sekund går miljarder neutriner från solen genom din kropp.', '{毎秒|まいびょう}、{太陽|たいよう}からの{何十億|なんじゅうおく}ものニュートリノが{体|からだ}を{通|とお}りぬけています。'),
  ch('q5', 'inference', 'Varför betalar många länder tillsammans för en forskningsanläggning?', ['Den är för dyr för ett enda universitet', 'Den måste ligga på gränsen mellan två länder', 'Den behöver forskare från ett enda land', 'Den är mycket liten'],
     'En stor forskningsanläggning är för dyr för ett enda universitet, så många länder brukar betala tillsammans.', '{大|おお}きな{研究施設|けんきゅうしせつ}は{一|ひと}つの{大学|だいがく}には{高|たか}すぎるので、{多|おお}くの{国|くに}がいっしょにお{金|かね}を{出|だ}します。')])
conv = ('Ni pratar om stora forskningsprojekt och om partikelfysik.',
 ['Tycker du att det är värt att lägga mycket pengar på partikelfysik? Varför?', 'Har du besökt en stor forskningsanläggning, i Japan eller i Sverige?',
  'Vad skulle du vilja att en kvantdator kunde lösa?', 'Vilken fråga om universum skulle du helst vilja ha svar på?'])
fd(391, 'partikelacceleratorer', 'Partikelacceleratorer', '{粒子加速器|りゅうしかそくき}',
   'Lär dig beskriva hur en partikelaccelerator fungerar och vad forskarna kan lära sig om materia, antimateria och universums början.',
   '{粒子加速器|りゅうしかそくき}のしくみを{説明|せつめい}し、{研究者|けんきゅうしゃ}が{物質|ぶっしつ}、{反物質|はんぶっしつ}、{宇宙|うちゅう}の{始|はじ}まりについて{何|なに}を{学|まな}べるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'partiklar'])
