import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Svamp i källaren', [
 'Kenji kommer från Japan och bor nu i Västerås. Han saknar japansk mat, och han har börjat med svampodling i källaren. – Det är lättare än man tror att odla svamp, säger han.',
 'Champinjoner köper de flesta i affären. De odlas på kompost. Kenji odlar i stället ostronskivlingar och shiitakesvamp. Ostronskivlingar växer bra på halm eller kaffesump. Han får kaffesump gratis från ett kafé i närheten.',
 'Shiitakesvampen odlar han på två sätt: i odlingspåsar med sågspån och på en trästock av ek. I stocken borrade han hål och satte in mycel. Substratet måste man ofta sterilisera först, annars kan andra svampar växa där.',
 'Svamparna behöver hög luftfuktighet. Kenji fuktar dem med vatten varje morgon och kväll. Men det får inte vara för blött, för då kan substratet mögla.',
 'Efter två eller tre veckor kan han skörda de första ostronskivlingarna. Shiitakesvampen på stocken tar mycket längre tid, ibland ett år. – Men det är värt att vänta, säger Kenji och ler.'],
 [ch('q1', 'detail', 'Var odlar Kenji svamp?', ['I källaren', 'I trädgården', 'På balkongen', 'I skogen'],
     'Han saknar japansk mat, och han har börjat med svampodling i källaren.', '{地下室|ちかしつ}で{栽培|さいばい}しています。'),
  ch('q2', 'detail', 'Var får Kenji kaffesump ifrån?', ['Från ett kafé', 'Från affären', 'Från sin kollega', 'Från Japan'],
     'Han får kaffesump gratis från ett kafé i närheten.', '{近|ちか}くのカフェからもらっています。'),
  ch('q3', 'usage', 'Varför steriliserar man ofta substratet?', ['Annars kan andra svampar växa där', 'För att svampen ska bli större', 'För att det ska lukta gott', 'För att det ska bli torrt'],
     'Substratet måste man ofta sterilisera först, annars kan andra svampar växa där.', '{他|ほか}の{菌|きん}が{育|そだ}たないようにするためです。'),
  tf('q4', 'detail', 'Svamparna mår bra av att vara mycket blöta.', False,
     'Men det får inte vara för blött, för då kan substratet mögla.', '{水|みず}が{多|おお}すぎると{培地|ばいち}にカビが{生|は}えます。'),
  tf('q5', 'inference', 'Kenji får vänta längre på shiitakesvampen på stocken än på ostronskivlingarna.', True,
     'Shiitakesvampen på stocken tar mycket längre tid, ibland ett år.', '{丸太|まるた}のシイタケはヒラタケよりずっと{時間|じかん}がかかるので、{長|なが}く{待|ま}たなければなりません。')])
conv = ('Ni pratar om att odla svamp hemma.',
 ['Skulle du vilja odla svamp hemma? Vilken svamp?', 'Vilka svampar odlar man i Japan?', 'Vad kan man göra med kaffesump och andra rester?', 'Vad är svårt med att odla något själv?'])
v4(75, 'svampodling', 'Svampodling', 'きのこ{栽培|さいばい}',
   'Lär dig hur man kan odla svamp hemma, vilka svampar som passar och vad svamparna behöver för att växa.',
   '{家|いえ}できのこを{栽培|さいばい}する{方法|ほうほう}、{栽培|さいばい}に{向|む}いているきのこ、そしてきのこが{育|そだ}つために{何|なに}が{必要|ひつよう}かを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'svampar'],
   factSources=[('Champinjoner odlas kommersiellt på kompost, ofta baserad på halm och hästgödsel.', 'Nationalencyklopedin, ”champinjon”', 'aldrig'), ('Ostronskivling kan odlas på halm, kaffesump och trä; de första fruktkropparna kommer ofta efter 2–4 veckor.', 'Nationalencyklopedin, ”ostronskivling”', 'aldrig'), ('Shiitake odlas på stockar av lövträd, till exempel ek, eller på block av sågspån; på stock kan det ta 6–12 månader innan den första skörden.', 'Nationalencyklopedin, ”shiitake”', 'aldrig')])
