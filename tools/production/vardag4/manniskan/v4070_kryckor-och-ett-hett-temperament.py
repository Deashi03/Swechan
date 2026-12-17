import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Oskar på kryckor', [
 'Oskar har alltid haft ett hett temperament. När något inte går som han vill blir han arg på en gång. Hans syster Sara skämtar om att han är den mest hetlevrade människan i hela Göteborg.',
 'I maj ramlade Oskar från en stege när han skulle måla huset. Han stukade foten och skadade axeln. Nu går han med kryckor, har ett stödbandage runt foten och bär armen i en mitella.',
 'Det är inte lätt för någon som Oskar. Han svär när kryckorna glider, och han blir irriterad när han inte kan bära sin kaffekopp. – Hur ska jag kunna jobba? säger han. Chefen kommer att tycka att jag är värdelös.',
 '– Du ska inte bekymra dig i onödan, säger Sara. Din chef har redan sagt att du kan jobba hemifrån. Sara är hänsynsfull och vet när hon ska vara tyst och när hon ska prata. Hon handlar mat åt honom och lagar middag två gånger i veckan.',
 'Sara har också framförhållning. Hon har redan bokat tider för rehabilitering hos en sjukgymnast i juni och juli, så att Oskar inte behöver tänka på det. – Tack, säger han till slut. Utan dig hade jag blivit ännu argare.'],
 [ch('q1', 'detail', 'Hur skadade sig Oskar?', ['Han ramlade från en stege.', 'Han ramlade på isen.', 'Han spelade fotboll.', 'Han körde bil.'],
     'I maj ramlade Oskar från en stege när han skulle måla huset.', 'オスカルは{家|いえ}のペンキを{塗|ぬ}ろうとして、はしごから{落|お}ちました。'),
  ch('q2', 'usage', 'Vad betyder det att Oskar är hetlevrad?', ['Han blir lätt och snabbt arg.', 'Han är ofta varm.', 'Han tycker om mat.', 'Han är mycket lugn.'],
     'När något inte går som han vill blir han arg på en gång.', '「hetlevrad」は、すぐに{怒|おこ}る{性格|せいかく}のことです。'),
  tf('q3', 'detail', 'Oskar bär armen i ett stödbandage.', False,
     'Nu går han med kryckor, har ett stödbandage runt foten och bär armen i en mitella.', 'サポーターは{足|あし}に{巻|ま}いていて、{腕|うで}は{三角巾|さんかくきん}で{吊|つ}っています。'),
  tf('q4', 'inference', 'Oskars chef tycker inte att han är värdelös.', True,
     'Din chef har redan sagt att du kan jobba hemifrån.', '{上司|じょうし}は{在宅勤務|ざいたくきんむ}を{認|みと}めているので、{心配|しんぱい}する{必要|ひつよう}はありません。'),
  ch('q5', 'inference', 'Hur visar Sara att hon har framförhållning?', ['Hon bokar tider för rehabilitering i god tid.', 'Hon köper nya kryckor.', 'Hon ringer Oskars chef.', 'Hon flyttar hem till Oskar.'],
     'Hon har redan bokat tider för rehabilitering hos en sjukgymnast i juni och juli, så att Oskar inte behöver tänka på det.', 'サラは6{月|がつ}と7{月|がつ}のリハビリの{予約|よやく}をもう{入|い}れています。')],
)
conv = ('Ni pratar om temperament och om att hjälpa någon som är skadad.',
 ['Hur skulle du beskriva ditt temperament?', 'Bekymrar du dig ofta i onödan? För vad?',
  'Hur kan man vara hänsynsfull mot någon som är skadad eller sjuk?', 'Har du någon gång gått med kryckor? Hur var det?'])
v4(70, 'kryckor-och-ett-hett-temperament', 'Kryckor och ett hett temperament', '{松葉杖|まつばづえ}と{短気|たんき}な{性格|せいかく}',
   'Lär dig beskriva hur en person reagerar och tar hand om andra, och berätta om hjälpmedel och träning efter en skada.',
   '{人|ひと}の{反応|はんのう}の{仕方|しかた}や{人|ひと}への{気配|きくば}りを{説明|せつめい}し、けがのあとの{補助具|ほじょぐ}やリハビリについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'personlighet', 'hälsa'])
