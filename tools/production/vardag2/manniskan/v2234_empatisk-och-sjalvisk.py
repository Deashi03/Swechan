import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.hänsynslös.1', synonyms=[{'senseId': 's.okänslig.1', 'relation': 'near'}], usageNote={'sv': 'Hänsynslös är starkare än likgiltig: man gör något som stör eller skadar andra, och bryr sig inte.',
 'ja': 'hänsynslös は likgiltig より{強|つよ}い{言葉|ことば}で、ほかの{人|ひと}の{迷惑|めいわく}になったり{傷|きず}つけたりすることをして、{気|き}にしないことです。'})

reading = ('Två grannar', [
 'I Aikos hus bor två grannar som är mycket olika. Karin är empatisk. Hon har lätt att sätta sig in i hur andra känner sig. Hon visar empati i allt hon gör.',
 'När den gamla grannen Olle blev sjuk handlade Karin mat åt honom varje vecka. Hon är omtänksam och osjälvisk. Hon bryr sig om andra. Hon är också givmild och bjuder ofta på kaffe.',
 'Per är tvärtom. Han är självisk och tänker mest på sig själv. När Olle bad om hjälp att bära en låda, sa Per att han inte hade tid. Han verkar likgiltig inför andras problem.',
 'Per kan också vara hänsynslös. Han spelar hög musik sent på kvällen och parkerar på Olles plats. Han är egoistisk och lite girig: han vill aldrig dela med sig.',
 'Karin försöker visa medkänsla även för Per. – Han är kanske inte så dum som vi tror, säger hon. Kanske mår han dåligt. Aiko tycker att Karin är ovanligt hänsynsfull.'],
 [ch('q1', 'detail', 'Vad gjorde Karin när Olle blev sjuk?', ['Hon handlade mat åt honom', 'Hon ringde polisen', 'Hon flyttade', 'Hon gjorde ingenting'],
     'När den gamla grannen Olle blev sjuk handlade Karin mat åt honom varje vecka.', 'オッレが{病気|びょうき}になったとき、カーリンは{毎週|まいしゅう}{彼|かれ}のために{買|か}い{物|もの}をしました。'),
  tf('q2', 'detail', 'Per hjälpte Olle att bära en låda.', False,
     'När Olle bad om hjälp att bära en låda, sa Per att han inte hade tid.', 'ペールは{時間|じかん}がないと{言|い}って、{手伝|てつだ}いませんでした。'),
  ch('q3', 'usage', 'Varför kan man säga att Per är hänsynslös?', ['Han spelar hög musik sent och parkerar på Olles plats', 'Han bjuder på kaffe', 'Han handlar mat åt Olle', 'Han lyssnar på andra'],
     'Han spelar hög musik sent på kvällen och parkerar på Olles plats.', '{夜遅|よるおそ}く{大|おお}きな{音|おと}で{音楽|おんがく}をかけ、オッレの{場所|ばしょ}に{車|くるま}を{止|と}めるので、{思|おも}いやりがありません。'),
  ch('q4', 'detail', 'Hur är Per med sina saker?', ['Lite girig', 'Mycket givmild', 'Omtänksam', 'Osjälvisk'],
     'Han är egoistisk och lite girig: han vill aldrig dela med sig.', 'ペールは{少|すこ}し{欲深|よくぶか}く、{決|けっ}して{人|ひと}と{分|わ}けようとしません。'),
  tf('q5', 'inference', 'Karin försöker förstå Per.', True,
     'Karin försöker visa medkänsla även för Per.', 'カーリンはペールにも{同情|どうじょう}を{示|しめ}そうとしています。'),
 ])
conv = ('Ni pratar om människor som tänker på andra och människor som mest tänker på sig själva.',
 ['Känner du någon som är mycket omtänksam?', 'Vad gör man om en granne är hänsynslös?',
  'Är det viktigt att vara givmild? Varför?', 'Hur lär sig barn empati?'])
v2(234, 'omtanksam-eller-sjalvisk', 'Empatisk och självisk', '{思|おも}いやりと{自分勝手|じぶんかって}',
   'Lär dig beskriva människor som tänker på andra och människor som mest tänker på sig själva.',
   'ほかの{人|ひと}のことを{考|かんが}える{人|ひと}と、{自分|じぶん}のことばかり{考|かんが}える{人|ひと}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['personlighet', 'grannar', 'relationer'])
