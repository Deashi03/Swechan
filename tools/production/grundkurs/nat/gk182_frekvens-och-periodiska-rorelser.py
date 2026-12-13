import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.periodisk.1', defSv='Som händer på samma sätt efter lika lång tid, igen och igen.')
fix('s.hertz.1',
    examples=[{'sv': 'Elen hemma i Sverige har frekvensen 50 hertz.', 'ja': 'スウェーデンの{家庭|かてい}の{電気|でんき}の{周波数|しゅうはすう}は50ヘルツです。'},
              {'sv': 'Människor kan inte höra ljud över ungefär 20 000 hertz.', 'ja': '{人|ひと}は、およそ20 000ヘルツより{高|たか}い{音|おと}を{聞|き}くことができません。'}],
    explanation={'sv': 'Hertz är enheten för frekvens. Människor hör ljud mellan ungefär 20 och 20 000 hertz. På en radio ser man också större enheter, till exempel kilohertz, som är tusen hertz. I Sverige har elen hemma 50 hertz; i Japan har östra delen 50 och västra delen 60 hertz.',
                 'ja': '「hertz」（Hz）は{振動数|しんどうすう}の{単位|たんい}です。{人|ひと}が{聞|き}こえる{音|おと}は、およそ20〜20 000ヘルツです。ラジオでは、もっと{大|おお}きな{単位|たんい}も{見|み}かけます。たとえばキロヘルツは1000ヘルツです。スウェーデンの{家庭|かてい}の{電気|でんき}は50ヘルツです。{日本|にほん}では{東|ひがし}が50ヘルツ、{西|にし}が60ヘルツです。'})
fix('s.omvänt-proportionell.1', explanation={
    'sv': 'Två storheter är omvänt proportionella när den ena halveras om den andra fördubblas. Om två personer målar ett staket på sex timmar, tar det tre timmar för fyra personer. Om man ritar dem i ett diagram, blir det inte en rak linje utan en böjd linje som närmar sig axlarna.',
    'ja': '{一方|いっぽう}が 2 {倍|ばい}になるともう{一方|いっぽう}が{半分|はんぶん}になるとき、{二|ふた}つの{量|りょう}は「omvänt proportionella（{反比例|はんぴれい}している）」と{言|い}います。{二人|ふたり}で 6 {時間|じかん}かかってフェンスを{塗|ぬ}るなら、{四人|よにん}なら 3 {時間|じかん}です。グラフに{描|か}くと{直線|ちょくせん}ではなく、{軸|じく}に{近|ちか}づいていく{曲線|きょくせん}になります。'})
fix('s.periodisk.1', examples=[
    {'sv': 'En pendel gör en periodisk rörelse.', 'ja': '{振|ふ}り{子|こ}は{周期的|しゅうきてき}な{運動|うんどう}をします。'},
    {'sv': 'Tidvattnet är periodiskt och kommer tillbaka ungefär två gånger per dag.', 'ja': '{潮|しお}の{満|み}ち{引|ひ}きは{周期的|しゅうきてき}で、1{日|にち}におよそ2{回|かい}くり{返|かえ}されます。'}])
fix('s.metronom.1', defSv='En liten maskin som ger ett kort ljud i jämn takt och hjälper den som spelar musik att hålla tempot.')
fix('s.vingslag.1', examples=[
    {'sv': 'Myggans snabba vingslag ger ett ljust, surrande ljud.', 'ja': '{蚊|か}の{速|はや}い{羽|は}ばたきが、{高|たか}いブーンという{音|おと}を{出|だ}します。'},
    {'sv': 'Den stora fågeln flyger högt med långsamma vingslag.', 'ja': 'その{大|おお}きな{鳥|とり}は、ゆっくり{羽|は}ばたいて{高|たか}く{飛|と}びます。'}])
fix('s.växelström.1',
    defSv='Elektrisk ström som hela tiden byter riktning fram och tillbaka, som elen hemma.',
    defJa='{家|いえ}の{電気|でんき}のように、{向|む}きがたえず{行|い}ったり{来|き}たりする{電流|でんりゅう}。',
    examples=[{'sv': 'Elen hemma är växelström.', 'ja': '{家|いえ}の{電気|でんき}は{交流|こうりゅう}です。'},
              {'sv': 'Mobilen behöver likström, så växelströmmen måste göras om.', 'ja': 'スマートフォンには{直流|ちょくりゅう}が{必要|ひつよう}なので、{交流|こうりゅう}を{変換|へんかん}しなければなりません。'}],
    explanation={'sv': 'Växelströmmen i Sverige svänger fram och tillbaka 50 gånger i sekunden. Motsatsen är likström, som i ett batteri, där strömmen alltid går åt samma håll.',
                 'ja': 'スウェーデンの{交流|こうりゅう}は、1{秒|びょう}に50{回|かい}{行|い}ったり{来|き}たりします。{反対|はんたい}は{直流|ちょくりゅう}（likström）で、{電池|でんち}のように{電流|でんりゅう}がいつも{同|おな}じ{向|む}きに{流|なが}れます。'})
reading = ('Hur ofta händer det?', [
 'Många saker i naturen och tekniken upprepar sig med jämna mellanrum. Sådana rörelser kallas periodiska. Frekvensen säger hur många gånger något upprepar sig på en sekund, och den mäts i hertz. En hertz betyder en svängning per sekund.',
 'Periodtid och frekvens är omvänt proportionella: när den ena blir dubbelt så stor, blir den andra hälften så stor. En pendel med periodtiden två sekunder har alltså frekvensen en halv hertz.',
 'Hjärtat slår regelbundet. I vila gör det ungefär 70 hjärtslag i minuten, alltså 70 slag per minut. En metronom slår också i jämn takt. Den hjälper den som spelar musik att hålla tempot.',
 'En mygga gör flera hundra vingslag per sekund. Frekvensen är så hög att vi hör vingslagen som ett ljust ljud. Stora fåglar gör långsamma vingslag, och dem hör vi nästan inte.',
 'Elen hemma är växelström. Den byter riktning fram och tillbaka, och i Sverige är frekvensen 50 hertz. I Japan är det 50 hertz i öst och 60 hertz i väst. Även saker som roterar har en frekvens, men då räknar man ofta varv per minut.'],
 [ch('q1', 'detail', 'Vad betyder en hertz?', ['En svängning per sekund', 'Ett slag per minut', 'Ett varv per timme', 'En sekund per svängning'],
     'En hertz betyder en svängning per sekund.', '1ヘルツは{一秒間|いちびょうかん}に{一回|いっかい}の{振動|しんどう}です。'),
  tf('q2', 'inference', 'En pendel med periodtiden fyra sekunder har högre frekvens än en pendel med periodtiden två sekunder.', False,
     'Periodtid och frekvens är omvänt proportionella: när den ena blir dubbelt så stor, blir den andra hälften så stor.', '{周期|しゅうき}が2{倍|ばい}になると、{振動数|しんどうすう}は{半分|はんぶん}になります。'),
  ch('q3', 'usage', 'Vilket uttryck passar? ”I vila slår hjärtat ungefär 70 …”', ['slag per minut', 'hertz', 'vingslag', 'varv'],
     'I vila gör det ungefär 70 hjärtslag i minuten, alltså 70 slag per minut.', '{心拍数|しんぱくすう}は「slag per minut（{毎分|まいふん}の{拍数|はくすう}）」で{表|あらわ}します。'),
  ch('q4', 'detail', 'Varför kan vi höra en mygga?', ['Vingslagen har så hög frekvens att de blir ett ljud', 'Myggan sjunger', 'Myggan är mycket stor', 'Vingslagen är långsamma'],
     'Frekvensen är så hög att vi hör vingslagen som ett ljust ljud.', '{羽|は}ばたきの{振動数|しんどうすう}がとても{高|たか}いので、{音|おと}として{聞|き}こえます。'),
  tf('q5', 'detail', 'Elen i västra Japan har en annan frekvens än elen i Sverige.', True,
     'I Japan är det 50 hertz i öst och 60 hertz i väst.', '{西日本|にしにほん}は60ヘルツなので、スウェーデンの50ヘルツとは{違|ちが}います。')])
conv = ('Ni pratar om saker som upprepar sig regelbundet.',
 ['Har du någon gång mätt din puls? Hur många slag per minut var det?', 'Har du spelat musik med en metronom?',
  'Visste du att östra och västra Japan har olika frekvens på elen? Vad betyder det i vardagen?', 'Vilka saker i ditt liv händer regelbundet varje dag eller varje vecka?'])
facts = [
 {'text': 'Elnätet har frekvensen 50 Hz i Sverige. I Japan är det 50 Hz i östra delen och 60 Hz i västra delen.', 'source': 'Svenska kraftnät; 資源エネルギー庁 (Japans energimyndighet)', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 {'text': 'En vuxen människas puls i vila ligger ofta omkring 60–80 slag per minut.', 'source': '1177 Vårdguiden, om puls', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 {'text': 'Myggor slår med vingarna flera hundra gånger per sekund, och det ger det ljusa surrandet.', 'source': 'Nationalencyklopedin, uppslaget ”myggor”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
]
gk(182, 'frekvens-och-periodiska-rorelser', 'Frekvens och periodiska rörelser', '{振動数|しんどうすう}と{周期的|しゅうきてき}な{運動|うんどう}',
   'Lär dig hur man beskriver rörelser som upprepar sig, hur frekvens och periodtid hänger ihop, och var man möter frekvenser i kroppen, i naturen och i elen.',
   'くり{返|かえ}される{運動|うんどう}の{表|あらわ}し{方|かた}、{振動数|しんどうすう}と{周期|しゅうき}の{関係|かんけい}、そして{体|からだ}・{自然|しぜん}・{電気|でんき}の{中|なか}の{振動数|しんどうすう}について{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'vågor', 'svängningar'], factSources=facts)
