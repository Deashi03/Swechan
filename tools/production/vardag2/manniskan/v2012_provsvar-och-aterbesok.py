import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.provsvar.1', defSv='Resultatet av ett prov som man har lämnat i vården, till exempel ett prov på blodet.',
    defJa='{医療機関|いりょうきかん}で{受|う}けた{検査|けんさ}の{結果|けっか}。たとえば{血液|けつえき}の{検査|けんさ}。')
fix('s.lugnande.1', examples=[{'sv': 'Det var lugnande att höra att allt var bra.', 'ja': 'すべて{大丈夫|だいじょうぶ}だと{聞|き}いて{安心|あんしん}しました。'}],
    explanation={'sv': 'Något lugnande gör att man slutar vara rädd eller orolig, till exempel ett svar från läkaren. Man kan också säga: Det var lugnande att höra.',
                 'ja': '「lugnande」なもの、たとえば{医者|いしゃ}からの{返事|へんじ}を{聞|き}くと、{怖|こわ}さや{心配|しんぱい}がなくなります。「Det var lugnande att höra（それを{聞|き}いて{安心|あんしん}した）」とも{言|い}えます。'})
fix('s.förbättring.2', defSv='Något som man gör för att en sak ska bli bättre.', defJa='{何|なに}かをよりよくするために{行|おこな}うこと。')

reading = ('Svar från vårdcentralen', [
 'Kenji har varit trött i flera veckor. Förra veckan lämnade han prov på vårdcentralen. I dag ringer läkaren med provsvaren.',
 '– De flesta värden ligger inom normalvärdena, säger hon. Men ditt blodsocker är lite förhöjt. Det är inte oroande än, men vi vill hålla koll på det.',
 'Läkaren föreslår att de gör en vårdplan tillsammans. Kenji ska röra på sig varje dag och äta mindre socker. Om tre månader blir det en uppföljning med nya prover. – Du får en tid för återbesök med posten, säger hon.',
 'Kenji berättar för sin fru Yuki. – Det var lugnande att höra att det inte är något allvarligt, säger han. Yuki föreslår att de går på promenad varje kväll.',
 'Efter tre månader sitter Kenji hos läkaren igen. Hon tittar på de nya provsvaren och ler. – Jag ser en tydlig förbättring, säger hon. Allt ser bra ut.',
 ], [
  ch('q1', 'detail', 'Vilket värde är lite för högt?', ['Blodsockret', 'Blodtrycket', 'Vikten', 'Temperaturen'],
     'Men ditt blodsocker är lite förhöjt.', '{血糖値|けっとうち}が{少|すこ}し{高|たか}めです。'),
  tf('q2', 'usage', 'Läkaren tycker att Kenji ska vara mycket orolig.', False,
     'Det är inte oroande än, men vi vill hålla koll på det.', '{医者|いしゃ}は、まだ{心配|しんぱい}することはないけれど、{様子|ようす}を{見|み}たいと{言|い}っています。'),
  ch('q3', 'detail', 'Vad står det i Kenjis vårdplan?', ['Att röra på sig och äta mindre socker', 'Att ta ny medicin varje dag', 'Att sluta arbeta en tid', 'Att sova mer på dagen'],
     'Kenji ska röra på sig varje dag och äta mindre socker.', 'ケンジは{毎日|まいにち}{体|からだ}を{動|うご}かし、{砂糖|さとう}を{減|へ}らします。'),
  ch('q4', 'inference', 'Varför vill Yuki gå på promenad varje kväll?', ['Hon vill hjälpa Kenji att röra på sig.', 'Hon vill träffa grannarna.', 'Hunden behöver gå ut.', 'Hon har ont i benen.'],
     'Yuki föreslår att de går på promenad varje kväll.', 'ユキは、ケンジが{体|からだ}を{動|うご}かせるように、{毎晩|まいばん}{散歩|さんぽ}しようと{言|い}います。'),
  tf('q5', 'detail', 'Vid återbesöket har Kenjis värden blivit bättre.', True,
     '– Jag ser en tydlig förbättring, säger hon.', '{医者|いしゃ}は「はっきり{改善|かいぜん}しています」と{言|い}っています。'),
 ])
conv = ('Ni pratar om att gå till läkaren och få svar på prover.',
 ['Hur får man svar på prover i Sverige och i Japan?', 'Hur känns det att vänta på provsvar?', 'Vad gör du för att må bra och hålla dig frisk?', 'Har du varit på ett återbesök? Hur gick det?'])
v2(12, 'provsvar-och-aterbesok', 'Provsvar och återbesök', '{検査結果|けんさけっか}と{再診|さいしん}',
   'Lär dig förstå vad läkaren säger om dina provsvar och vad som händer sedan, med plan och nytt besök.',
   '{検査結果|けんさけっか}について{医者|いしゃ}が{言|い}うことと、そのあとの{計画|けいかく}や{再診|さいしん}について{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'vård'])
