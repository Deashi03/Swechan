import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kampen för lika rättigheter', [
 'Feminism är en idéströmning som vill att kvinnor och män ska ha samma rättigheter och möjligheter. Den som är för feminism kallas feminist. Det finns många sorters feminism, men målet är jämställdhet.',
 'Redan på 1700-talet skrev några personer att kvinnor och män borde ha samma rättigheter. Under 1800-talet växte kvinnorörelsen fram. I Sverige beslutade riksdagen om rösträtt för kvinnor 1919, och kvinnor röstade för första gången i ett riksdagsval 1921.',
 'Många feminister talar om patriarkatet, alltså ett samhälle där män har mer makt än kvinnor. De menar att det inte alltid syns. Det kan finnas i könsroller och normer, till exempel i idéer om att kvinnor ska ta hand om hemmet och barnen.',
 'I Sverige är det förbjudet att diskriminera någon på grund av kön. Ändå finns det fortfarande löneskillnader mellan kvinnor och män, och många kräver lika lön för lika arbete. Vissa yrken är mansdominerade, medan andra har mest kvinnor. En del vill ha särskilda regler för att få fler kvinnor på de högsta posterna i stora företag, medan andra menar att det är fel väg.',
 'Många feminister i dag menar att kön inte är det enda som påverkar ens möjligheter. En kvinna med en annan etnisk bakgrund kan till exempel möta både diskriminering för att hon är kvinna och främlingsfientlighet. Därför försöker de se hur olika sorters orättvisor hänger ihop.'],
 [ch('q1', 'detail', 'Vad är målet för feminismen enligt texten?', ['Jämställdhet', 'Att män ska ha mer makt', 'Att staten ska äga företagen', 'Att bevara gamla traditioner'],
     'Det finns många sorters feminism, men målet är jämställdhet.', '{目標|もくひょう}は{男女平等|だんじょびょうどう}です。'),
  ch('q2', 'detail', 'När röstade kvinnor för första gången i ett riksdagsval i Sverige?', ['1921', '1809', '1866', '1975'],
     'I Sverige beslutade riksdagen om rösträtt för kvinnor 1919, och kvinnor röstade för första gången i ett riksdagsval 1921.', '1921{年|ねん}です。'),
  ch('q3', 'usage', 'Vilket ord passar? Ett samhälle där män har mer makt än kvinnor kallas ett …', ['patriarkat', 'kvinnorörelse', 'idéströmning', 'feminism'],
     'Många feminister talar om patriarkatet, alltså ett samhälle där män har mer makt än kvinnor.', '{男性|だんせい}が{女性|じょせい}より{力|ちから}を{持|も}つ{社会|しゃかい}を「patriarkat（{家父長制|かふちょうせい}）」と{言|い}います。'),
  tf('q4', 'detail', 'I Sverige är det tillåtet att diskriminera någon på grund av kön.', False,
     'I Sverige är det förbjudet att diskriminera någon på grund av kön.', 'スウェーデンでは{性別|せいべつ}による{差別|さべつ}は{禁止|きんし}されています。'),
  tf('q5', 'inference', 'Enligt många feminister i dag kan en kvinna möta mer än en sorts orättvisa på samma gång.', True,
     'En kvinna med en annan etnisk bakgrund kan till exempel möta både diskriminering för att hon är kvinna och främlingsfientlighet.', 'たとえば{民族的|みんぞくてき}な{背景|はいけい}が{違|ちが}う{女性|じょせい}は、{女性|じょせい}としての{差別|さべつ}と{外国人|がいこくじん}への{反感|はんかん}の{両方|りょうほう}を{受|う}けることがあります。')])
conv = ('Ni pratar om jämställdhet och om feminismens historia.',
 ['Vad betyder feminism för dig?', 'Finns det mansdominerade yrken i Japan? Vilka?',
  'Vilka könsroller fanns i din familj när du var liten?', 'Vad tycker du om särskilda regler för att få fler kvinnor till de högsta posterna?'])
fd(95, 'feminism-som-idestromning', 'Feminism som idéströmning', '{思想|しそう}の{潮流|ちょうりゅう}としてのフェミニズム',
   'Lär dig förklara hur feminismen och kvinnorörelsen har förändrat Sverige och hur man i dag pratar om makt, lön och olika sorters orättvisor.',
   'フェミニズムと{女性運動|じょせいうんどう}がスウェーデンをどう{変|か}えてきたか、そして{今日|こんにち}、{権力|けんりょく}、{給料|きゅうりょう}、さまざまな{不公平|ふこうへい}についてどう{話|はな}すかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'ideologi'])
