import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.grubbel.1', explanation={'sv': 'Grubbel är tankar som går runt och runt om något som oroar en, till exempel vad andra tycker eller vad som kan hända. Grubbel är inte samma sak som att reflektera, eftersom man inte kommer någonstans och oftast mår sämre efteråt. Om man grubblar mycket kan man få hjälp av vården att grubbla mindre.',
 'ja': '「grubbel」は、ほかの{人|ひと}にどう{思|おも}われるか、{何|なに}が{起|お}こるかなど、{心配|しんぱい}なことについて{考|かんが}えがぐるぐる{回|まわ}ることです。どこにもたどり{着|つ}かず、たいていあとで{気分|きぶん}が{悪|わる}くなるので、「reflektera（{振|ふ}り{返|かえ}って{考|かんが}える）」とは{違|ちが}います。くよくよ{考|かんが}えることが{多|おお}い{場合|ばあい}は、{医療機関|いりょうきかん}で{減|へ}らすための{手助|てだす}けを{受|う}けられます。'})
fix('s.framtidsoro.1', usageNote={'sv': 'Framtidsoro är en allmän oro för hur det ska bli längre fram. En orostanke är en enda tanke, och ett bekymmer är ett problem som man har nu.',
 'ja': 'framtidsoro は、{先|さき}のことがどうなるかについての{全体的|ぜんたいてき}な{不安|ふあん}です。orostanke は{一|ひと}つひとつの{心配|しんぱい}な{考|かんが}え、bekymmer は{今|いま}{抱|かか}えている{問題|もんだい}です。'}, synonyms=[{'senseId': 's.bekymra-sig.1', 'relation': 'near'}])

reading = ('Oskar grubblar', [
 'Oskars företag måste spara pengar, och många tror att några kan förlora jobbet. Oskar börjar grubbla. Hans grubbel håller honom vaken på natten.',
 'Han ältar samma saker om och om igen. Tankarna snurrar: Vad händer om jag inte har något jobb? Hur ska vi betala lägenheten?',
 'Oskar har alltid varit en grubblare. Han får lätt orostankar och har mycket framtidsoro. Ibland tänker han att allt ska sluta i en katastrof. Hans vän Simon kallar det katastroftänkande.',
 '– Du har många bekymmer, säger Simon, men du oroar dig kanske i onödan. Ingen har sagt att du ska förlora jobbet. Simon säger att Oskar inte ska oroa sig så mycket.',
 'Oskar försöker tänka positivt. Han minns hur han var som barn: bekymmersfri och sorglös. Han kan inte bli som då, men han kan lära sig att släppa taget lite.'],
 [ch('q1', 'detail', 'Varför börjar Oskar grubbla?', ['Han kan förlora jobbet', 'Han är sjuk', 'Hans flickvän är arg', 'Han har tappat sina nycklar'],
     'Oskars företag måste spara pengar, och många tror att några kan förlora jobbet.', '{会社|かいしゃ}が{経費|けいひ}を{減|へ}らさなければならず、{仕事|しごと}を{失|うしな}う{人|ひと}が{出|で}るかもしれないからです。'),
  tf('q2', 'detail', 'Oskar sover bra på natten.', False,
     'Hans grubbel håller honom vaken på natten.', 'くよくよ{考|かんが}えてしまって、{夜|よる}も{眠|ねむ}れません。'),
  ch('q3', 'usage', 'Vad kallar Simon Oskars sätt att tänka?', ['Katastroftänkande', 'Positivt tänkande', 'Grubbel om barndomen', 'Lugnt tänkande'],
     'Hans vän Simon kallar det katastroftänkande.', 'いつも{最悪|さいあく}のことを{考|かんが}えるので、シモンは「katastroftänkande」と{呼|よ}びます。'),
  ch('q4', 'detail', 'Hur var Oskar som barn?', ['Bekymmersfri och sorglös', 'Orolig och rädd', 'Arg', 'Blyg'],
     'Han minns hur han var som barn: bekymmersfri och sorglös.', '{子|こ}どものころは{心配事|しんぱいごと}がなく、のんきでした。'),
  tf('q5', 'inference', 'Simon tror att Oskar kanske oroar sig i onödan.', True,
     '– Du har många bekymmer, säger Simon, men du oroar dig kanske i onödan.', 'シモンは、オスカルが{必要|ひつよう}のない{心配|しんぱい}をしているかもしれないと{思|おも}っています。'),
 ])
conv = ('Ni pratar om oro och om vad man kan göra när tankarna snurrar.',
 ['Är du en grubblare? Vad grubblar du på?', 'Vad gör du när tankarna snurrar på natten?',
  'Vilka bekymmer har många unga i dag?', 'Hur kan man hjälpa en vän som har mycket framtidsoro?'])
v2(260, 'nar-tankarna-snurrar', 'Oro och grubbel', '{心配|しんぱい}と{思|おも}い{悩|なや}み',
   'Lär dig prata om oro och om tankar som inte vill sluta, och om hur man kan hjälpa sig själv och andra.',
   '{心配|しんぱい}や{止|と}まらない{考|かんが}えについて{話|はな}し、{自分|じぶん}やほかの{人|ひと}をどう{助|たす}けられるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['känslor', 'hälsa', 'oro'])
