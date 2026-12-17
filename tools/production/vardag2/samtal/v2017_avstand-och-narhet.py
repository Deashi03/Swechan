import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Hur nära får man stå?', [
 'Aiko har hört ett skämt om Sverige: när svenskar väntar på bussen står de med flera meters avstånd. Det är kanske inte helt sant, men många svenskar behöver mycket personligt utrymme. Många håller avstånd till människor som de inte känner.',
 'En dag i kön på posten står en man bakom Aiko. Han kommer för nära och står tätt intill henne. Hon tycker att han tränger sig på, och hon flyttar på sig. Mannen är påträngande och börjar ställa närgångna frågor om var hon bor.',
 'Med vänner är det annorlunda. Aikos vän Sara tycker om beröring. De kramas när de ses. Men med kollegor har Sara inte mycket kroppskontakt. Där står man på armlängds avstånd.',
 'På jobbet är det också viktigt att inte ta för mycket plats på möten. Chefen ser till att alla kommer till tals, även de som är tysta. Det tycker Aiko om.',
 'Aikos granne säger hej men inget mer. – Han håller sig på sin kant, säger Sara. Det är inte otrevligt, det är bara svenskt. Aiko tycker att det påminner om Japan.',
 ], [
  ch('q1', 'detail', 'Vad gör svenskarna i skämtet när de väntar på bussen?', ['De står långt från varandra.', 'De pratar med varandra.', 'De står tätt intill varandra.', 'De sitter på marken.'],
     'Aiko har hört ett skämt om Sverige: när svenskar väntar på bussen står de med flera meters avstånd.', '{冗談|じょうだん}では、スウェーデン{人|じん}はバスを{待|ま}つとき{何|なん}メートルも{離|はな}れて{立|た}ちます。'),
  ch('q2', 'inference', 'Varför flyttar Aiko på sig i kön?', ['Mannen står för nära.', 'Hon ska gå ut.', 'Det är hennes tur.', 'Hon ser en vän.'],
     'Han kommer för nära och står tätt intill henne.', '{男|おとこ}の{人|ひと}が{近|ちか}づきすぎて、ぴったりくっついて{立|た}っているからです。'),
  tf('q3', 'detail', 'Sara har mycket kroppskontakt med sina kollegor.', False,
     'Men med kollegor har Sara inte mycket kroppskontakt.', 'サラは{同僚|どうりょう}とはあまり{体|からだ}を{触|ふ}れ{合|あ}いません。'),
  ch('q4', 'usage', 'Vad betyder det att grannen håller sig på sin kant?', ['Han vill inte ha så mycket kontakt.', 'Han bor långt från staden.', 'Han är arg på Aiko.', 'Han är rädd för höjder.'],
     '– Han håller sig på sin kant, säger Sara.', '「hålla sig på sin kant」は、{人|ひと}とあまり{関|かか}わらないようにするという{意味|いみ}です。'),
  tf('q5', 'inference', 'Aiko tycker att svenskar och japaner ibland är lika.', True,
     'Aiko tycker att det påminner om Japan.', 'アイコは、それが{日本|にほん}に{似|に}ていると{感|かん}じています。'),
 ])
conv = ('Ni pratar om hur nära man står och hur mycket kontakt man har med andra i Sverige och i Japan.',
 ['Hur nära står du när du pratar med någon som du inte känner?', 'Vad gör du om någon kommer för nära i en kö?',
  'Hälsar du med en kram, med handen eller på något annat sätt?', 'Kommer alla till tals på möten där du arbetar eller studerar?'])
v2(17, 'avstand-och-narhet-till-andra', 'Avstånd och närhet', '{距離|きょり}と{近|ちか}さ',
   'Lär dig prata om hur nära man står andra människor och förstå vad svenskar menar med personligt utrymme.',
   '{人|ひと}とどのくらい{近|ちか}くに{立|た}つかについて{話|はな}し、スウェーデン{人|じん}の{言|い}うパーソナルスペースがわかるようになります。',
   'B2', reading, conv, tags=['kommunikation', 'kroppsspråk'])
