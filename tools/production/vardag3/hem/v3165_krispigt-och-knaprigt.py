import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Ljudet av god mat', [
 'Det är fredag kväll hemma hos Aiko och Erik. Familjen sitter i soffan och tittar på film. På bordet står en stor skål med chips. Många familjer i Sverige äter chips och godis på fredagskvällen.',
 'Leo tar en handfull chips. Det krasar högt när han tuggar. – Tyst, vi hör inte filmen! säger Mia. – Men det är ju ljudet som gör chips goda, svarar Leo. Erik skrattar. – Han har rätt. Krispig mat smakar bättre när man hör den.',
 'Mia vill göra ett test. Hon hämtar en gammal påse som har stått öppen i en vecka. Chipsen i den är mjuka och låter inte alls. – Usch, säger Leo. Nu har de inga ljud kvar.',
 'Aiko tar fram ett kex och lite ost. Kexet är tunt och sprött och går sönder direkt. Erik knaprar på rostade nötter, som är knapriga och salta.',
 'Till sist kommer Aiko med en paj från i går. Den hade en frasig botten när den var ny, men i kylskåpet har den förlorat sin frasighet. – Vi värmer den i ugnen, säger hon. Efter tio minuter är den frasig igen, och alla vill ha en bit.'],
 [ch('q1', 'detail', 'Vad står på bordet framför soffan?', ['En stor skål med chips', 'En paj', 'Ett kex med ost', 'En skål med nötter'],
     'På bordet står en stor skål med chips.', 'テーブルにはポテトチップスの{大|おお}きなボウルがあります。'),
  ch('q2', 'usage', 'Vad betyder det att det ”krasar” när Leo tuggar?', ['Det låter högt.', 'Det smakar salt.', 'Det är mjukt.', 'Det är varmt.'],
     'Det krasar högt när han tuggar.', '「krasa」は、{固|かた}いものが{割|わ}れて{大|おお}きな{音|おと}がすることです。'),
  tf('q3', 'detail', 'Chipsen i den gamla påsen är fortfarande krispiga.', False,
     'Chipsen i den är mjuka och låter inte alls.', '{古|ふる}い{袋|ふくろ}のポテトチップスはやわらかく、{音|おと}がしません。'),
  ch('q4', 'inference', 'Varför värmer Aiko pajen i ugnen?', ['Så att den blir frasig igen.', 'Så att den blir mjuk.', 'Den är frusen.', 'Leo vill ha den varm.'],
     'Den hade en frasig botten när den var ny, men i kylskåpet har den förlorat sin frasighet.', '{冷蔵庫|れいぞうこ}でサクサク{感|かん}がなくなったので、オーブンで{温|あたた}めてまたサクサクにします。'),
  tf('q5', 'inference', 'Erik håller med Leo om ljudet.', True,
     '– Han har rätt.', 'エリックは「{彼|かれ}の{言|い}うとおりだ」と{言|い}っているので、レオに{賛成|さんせい}しています。')])
conv = ('Ni pratar om mat som är krispig, knaprig eller frasig.',
 ['Vilken krispig mat tycker du bäst om?', 'Äter du något särskilt på fredagskvällen?', 'Finns det japanska ord för hur mat låter när man äter den? Ge exempel.', 'Vad gör du med bröd eller kex som har blivit mjukt?'])
v3(165, 'krispigt-och-knaprigt', 'Krispigt och knaprigt', 'パリパリとカリカリ',
   'Lär dig beskriva hur mat känns och låter när man äter den, och säga när den har blivit mjuk och tråkig.',
   '{食|た}べ{物|もの}を{食|た}べるときの{食感|しょっかん}や{音|おと}を{説明|せつめい}し、しけっておいしくなくなったときにそう{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'konsistens'])
