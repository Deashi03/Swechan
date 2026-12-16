import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.vinbergssnäcka.1', defSv='Ett stort, mjukt djur som kryper på land och bär ett runt, ljusbrunt hus på ryggen.',
    defJa='{陸|りく}をはう{大|おお}きくてやわらかい{生|い}き{物|もの}で、{背中|せなか}に{丸|まる}くて{薄|うす}い{茶色|ちゃいろ}の{殻|から}をもつ。')
fix('s.snigel.1', defSv='Ett mjukt djur som kryper långsamt på marken. Det liknar en vinbergssnäcka, men det har inget hus.',
    defJa='{地面|じめん}をゆっくりはう、やわらかい{生|い}き{物|もの}。リンゴマイマイに{似|に}ているが、{殻|から}がない。')
fix('s.slemspår.1', defSv='Ett blankt, slemmigt spår som en snigel lämnar efter sig.',
    defJa='ナメクジが{残|のこ}していく、つやつやしたぬるぬるの{跡|あと}。')
fix('s.tvåkönad.1', explanation={'sv': 'Ett tvåkönat djur är både hane och hona. Det kan alltså både ge och ta emot det som behövs för att få ungar. Daggmaskar och sniglar är tvåkönade, men de behöver ändå oftast en partner. Även de flesta blommor är tvåkönade.',
    'ja': '「tvåkönad」な{動物|どうぶつ}は、オスでもありメスでもあります。つまり、{子|こ}どもをつくるために{必要|ひつよう}なものを、{与|あた}えることも{受|う}け{取|と}ることもできます。ミミズやナメクジは{雌雄同体|しゆうどうたい}ですが、それでもたいてい{相手|あいて}が{必要|ひつよう}です。{多|おお}くの{花|はな}も{雌雄同体|しゆうどうたい}です。'})

reading = ('Efter regnet', [
 'Efter regnet går Nils och hans mamma Anna ut i trädgården. Gräset är fuktigt, och överallt kryper maskar och sniglar. – Daggmaskarna är viktiga, säger mamma. De gräver gångar och luckrar upp jorden, så att luft och vatten kommer ner till rötterna.',
 'På trappan sitter en vinbergssnäcka. Den bär sitt runda hus på ryggen och drar in sig i det när Nils rör vid den. Sniglarna har inget hus. De är mjuka och lämnar ett blankt slemspår efter sig. – Både daggmaskar och sniglar är tvåkönade, berättar mamma. Varje djur är både hane och hona.',
 'När solen kommer fram flyger fjärilar till blommorna och dricker nektar. Nils springer efter dem med sin håv, men de är för snabba.',
 'Under en sten hittar han en svart skalbagge. Den lyfter sina täckvingar, och under dem kommer två tunna vingar fram. Sedan flyger den iväg.',
 'På kvällen öppnar mamma garderoben och ser små hål i sin bästa tröja. – Det har kommit mal, säger hon. Av alla små djur i dag är det den hon tycker minst om.',
 ], [
  ch('q1', 'detail', 'Vad gör daggmaskarna med jorden?', ['De luckrar upp den.', 'De gör den hård.', 'De torkar den.', 'De äter upp rötterna.'],
     'De gräver gångar och luckrar upp jorden, så att luft och vatten kommer ner till rötterna.', '{土|つち}をほぐしてやわらかくします。'),
  ch('q2', 'usage', 'Vad är skillnaden mellan en snigel och en vinbergssnäcka?', ['Snigeln har inget hus.', 'Snigeln har ett större hus.', 'Snigeln lever i vatten.', 'Snigeln har vingar.'],
     'Sniglarna har inget hus.', 'ナメクジには{殻|から}がありません。'),
  tf('q3', 'detail', 'Fjärilarna dricker nektar från blommorna.', True,
     'När solen kommer fram flyger fjärilar till blommorna och dricker nektar.', 'チョウは{花|はな}の{蜜|みつ}を{吸|す}います。'),
  ch('q4', 'usage', 'Vad gör skalbaggen innan den flyger?', ['Den lyfter täckvingarna.', 'Den gräver en gång.', 'Den drar in sig i sitt hus.', 'Den dricker nektar.'],
     'Den lyfter sina täckvingar, och under dem kommer två tunna vingar fram.', '{甲虫|こうちゅう}は{硬|かた}い{前|まえ}ばねを{持|も}ち{上|あ}げて、{下|した}の{薄|うす}い{羽|はね}で{飛|と}びます。'),
  tf('q5', 'inference', 'Mamma är glad över malen i garderoben.', False,
     'Av alla små djur i dag är det den hon tycker minst om.', '{衣蛾|いが}がセーターに{穴|あな}をあけたので、{母|はは}はいやがっています。'),
 ])
conv = ('Ni pratar om små djur i trädgården och i naturen.',
 ['Har du sett många sniglar eller vinbergssnäckor där du bor?', 'Fångade du fjärilar eller skalbaggar när du var liten?', 'Vad gör man om det kommer mal i garderoben?', 'Vilka små djur tycker du om, och vilka tycker du inte om?'])
v2(238, 'sma-djur-i-tradgarden', 'Små djur i trädgården', '{庭|にわ}の{小|ちい}さな{生|い}き{物|もの}',
   'Lär dig berätta om maskar, sniglar och insekter i trädgården: vad de gör, hur de ser ut och vad som skiljer dem åt.',
   '{庭|にわ}にいるミミズやナメクジ、{虫|むし}について、{何|なに}をするのか、どんな{姿|すがた}か、どう{違|ちが}うのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'djur'],
   factSources=[('Daggmaskar gräver gångar som luckrar upp och luftar jorden.', 'Nationalencyklopedin, ”daggmaskar”', 'aldrig'),
                ('Daggmaskar och landlevande sniglar är tvåkönade (hermafroditer) men parar sig oftast med en partner.', 'Nationalencyklopedin, ”hermafroditism”', 'aldrig')])
