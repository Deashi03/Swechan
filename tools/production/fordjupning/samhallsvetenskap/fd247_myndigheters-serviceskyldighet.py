import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad kan man kräva av en myndighet?', [
 'Enligt förvaltningslagen har alla myndigheter en serviceskyldighet. Det betyder att de ska hjälpa människor så att de kan ta tillvara sina rättigheter. En myndighet ska svara på frågor, förklara regler och ge vägledning, till exempel om hur man fyller i en blankett. Hjälpen ska ges utan dröjsmål, alltså så snart det går. Men myndigheten behöver inte göra allt arbete åt en.',
 'Det är lätt att vända sig till fel ställe. Då ska myndigheten hänvisa en till rätt myndighet. En förälder som har frågor om vårdnad efter en skilsmässa ska till exempel inte vända sig till Skatteverket, utan till familjerätten i kommunen. Många kommuner har också ett kontor där man kan få service med alla sorters frågor.',
 'Alla ska kunna lita på att besluten fattas sakligt. Därför finns det regler om jäv. Om en handläggare är släkt eller vän med den som söker, eller själv har något att vinna på beslutet, får hen inte handlägga ärendet. En annan person måste då ta över.',
 'Ibland vet man inte ens vilken myndighet man ska fråga. Karin har problem med störningar från en granne som spelar hög musik varje natt. Hon ringer kommunen, men där hänvisar man henne till hyresvärden, som har ansvar för att det är lugnt i huset.',
 'Samma vecka får Karins badrum en vattenskada. Hon kontaktar sitt försäkringsbolag, eftersom hennes hemförsäkring kan betala för skador i hemmet. Ett försäkringsbolag är ingen myndighet, men även där är god service viktig. Karin får betala självrisken själv, och försäkringen betalar resten.'],
 [ch('q1', 'detail', 'Vad måste en myndighet göra om man har vänt sig till fel ställe?', ['Hänvisa en till rätt myndighet', 'Fatta beslutet ändå', 'Skicka ärendet till domstol', 'Ta betalt för hjälpen'],
     'Då ska myndigheten hänvisa en till rätt myndighet.', 'その{場合|ばあい}、{役所|やくしょ}は{正|ただ}しい{役所|やくしょ}を{案内|あんない}しなければなりません。'),
  tf('q2', 'detail', 'Serviceskyldigheten betyder att myndigheten ska göra allt arbete åt en.', False,
     'Men myndigheten behöver inte göra allt arbete åt en.', 'しかし、{役所|やくしょ}がすべての{作業|さぎょう}を{代|か}わりにする{必要|ひつよう}はありません。'),
  ch('q3', 'usage', 'En handläggare ska besluta om sin kusins ansökan. Vad finns det då?', ['Jäv', 'Självrisk', 'Störning', 'Vägledning'],
     'Om en handläggare är släkt eller vän med den som söker, eller själv har något att vinna på beslutet, får hen inte handlägga ärendet.', '{担当者|たんとうしゃ}が{申請者|しんせいしゃ}の{親戚|しんせき}なら、{利害関係|りがいかんけい}があるので{担当|たんとう}できません。'),
  tf('q4', 'inference', 'Karins försäkring betalar inte hela kostnaden för skadan.', True,
     'Karin får betala självrisken själv, och försäkringen betalar resten.', 'カーリンは{自己負担額|じこふたんがく}を{自分|じぶん}で{払|はら}い、{残|のこ}りを{保険|ほけん}が{払|はら}います。'),
  ch('q5', 'inference', 'Varför hänvisar kommunen Karin till hyresvärden?', ['Hyresvärden har ansvar för att det är lugnt i huset', 'Kommunen har jäv', 'Hyresvärden är en myndighet', 'Karin har ingen hemförsäkring'],
     'Hon ringer kommunen, men där hänvisar man henne till hyresvärden, som har ansvar för att det är lugnt i huset.', '{建物|たてもの}の{静|しず}けさに{責任|せきにん}を{持|も}っているのは{大家|おおや}なので、{市|し}はカーリンを{大家|おおや}に{案内|あんない}しました。')])
conv = ('Ni pratar om kontakter med myndigheter och om god service.',
 ['Har du fått bra eller dålig service från en myndighet? Berätta.', 'Varför tror du att reglerna om jäv är viktiga?',
  'Vad skulle du göra om en granne störde dig varje natt?', 'Hur skiljer sig kontakten med myndigheter i Sverige och i Japan?'])
fd(247, 'myndigheters-serviceskyldighet', 'Myndigheters serviceskyldighet', '{役所|やくしょ}のサービス{提供義務|ていきょうぎむ}',
   'Lär dig förstå vilken hjälp du har rätt till från en svensk myndighet och vart du ska vända dig med olika vardagliga problem.',
   'スウェーデンの{役所|やくしょ}からどんな{助|たす}けを{受|う}ける{権利|けんり}があるか、そして{日常|にちじょう}のさまざまな{問題|もんだい}をどこに{相談|そうだん}すればよいかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'myndigheter'])
