import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Sommarjobb vid spåret', [
 'Johan har ett sommarjobb på ett företag som tar hand om järnvägen. Första dagen går han längs spåret med sin chef Karin. – Här ser du rälsen, säger hon. Den ligger på sliprar av betong, och under sliprarna ligger makadam.',
 'Makadamen är små, skarpa stenar som håller sliprarna på plats. Hela spåret ligger på en banvall, så att regnet kan rinna bort. – Spårvidden är hur långt det är mellan de två rälsen, förklarar Karin. I Sverige är den 1 435 millimeter, precis som för snabbtågen i Japan.',
 'Här är det enkelspår, och det är mycket tågtrafik. Alla tåg måste vänta på varandra, och då blir tågen lätt sena. Nära staden är det dubbelspår, ett spår för varje håll.',
 'Det är en het sommar. På eftermiddagen ringer Karins telefon: rälsen har böjt sig i värmen, och nu finns det en solkurva norr om staden. – Om ett tåg kör för fort där kan det spåra ur, säger Karin. Inga tåg får köra förrän felet är borta.',
 'På vintern är det tvärtom. När det är mycket kallt kan rälsen gå sönder, och då blir det ett rälsbrott. På väg tillbaka visar Karin en gammal banvall i skogen. Där har det inte gått några persontåg på länge, och nu kan man cykla på den gamla banvallen. – I nyheterna pratar man om nya stambanor för snabba tåg, säger Johan. – Ja, men de kostar mycket pengar, svarar Karin.'],
 [ch('q1', 'detail', 'Vad ligger under sliprarna?', ['Makadam', 'Betong', 'Snö', 'Trä'],
     'Den ligger på sliprar av betong, och under sliprarna ligger makadam.', '{枕木|まくらぎ}の{下|した}にはバラスト（{砕石|さいせき}）があります。'),
  ch('q2', 'usage', 'Vad är spårvidd?', ['Avståndet mellan de två rälsen', 'Hur långt ett spår är', 'Hur många spår det finns', 'Hur fort tågen får köra'],
     '– Spårvidden är hur långt det är mellan de två rälsen, förklarar Karin.', '{軌間|きかん}とは、{二本|にほん}のレールの{間|あいだ}の{距離|きょり}です。'),
  ch('q3', 'inference', 'Varför blir tågen lätt sena på enkelspår?', ['De måste vänta på varandra', 'Rälsen är för gammal', 'Det finns för få tåg', 'Spårvidden är för smal'],
     'Alla tåg måste vänta på varandra, och då blir tågen lätt sena.', '{単線|たんせん}では{列車|れっしゃ}が{互|たが}いに{待|ま}たなければならないからです。'),
  tf('q4', 'inference', 'Solkurvan kom av att det var mycket kallt.', False,
     'På eftermiddagen ringer Karins telefon: rälsen har böjt sig i värmen, och nu finns det en solkurva norr om staden.', 'レールのゆがみは{寒|さむ}さではなく、{暑|あつ}さで{起|お}きました。'),
  tf('q5', 'detail', 'Man kan cykla på den gamla banvallen i skogen.', True,
     'Där har det inte gått några persontåg på länge, och nu kan man cykla på den gamla banvallen.', '{使|つか}われなくなった{古|ふる}い{盛|も}り{土|ど}は、{自転車|じてんしゃ}で{走|はし}れる{道|みち}になっています。')])
conv = ('Ni pratar om järnvägen där ni bor och om tåg i värme och kyla.',
 ['Finns det enkelspår eller dubbelspår där du bor?', 'Har du varit med om att ett tåg blev sent på grund av värme eller kyla?',
  'Vet du om en gammal banvall som nu är en väg för cykel eller promenad?', 'Tycker du att man ska bygga nya stambanor för snabbtåg? Varför eller varför inte?'])
fd(369, 'jarnvagsspar', 'Järnvägsspår', '{鉄道|てつどう}の{線路|せんろ}',
   'Du lär dig att berätta hur ett järnvägsspår är byggt, från rälsen ner till marken, och att förstå nyheter om fel på spåret när det är mycket varmt eller kallt.',
   '{線路|せんろ}がレールから{地面|じめん}までどのように{造|つく}られているかを{説明|せつめい}し、とても{暑|あつ}いときや{寒|さむ}いときの{線路|せんろ}の{故障|こしょう}についてのニュースを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['järnväg', 'teknik'])
