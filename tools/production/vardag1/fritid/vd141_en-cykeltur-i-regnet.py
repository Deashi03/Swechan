import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ihållande.1',
    examples=[{'sv': 'Det var ihållande regn hela helgen.', 'ja': '{週末|しゅうまつ}はずっと{雨|あめ}が{降|ふ}り{続|つづ}きました。'},
              {'sv': 'Om hostan är ihållande i flera veckor ska du kontakta vården.', 'ja': '{咳|せき}が{何週間|なんしゅうかん}も{続|つづ}くなら、{医療機関|いりょうきかん}に{連絡|れんらく}してください。'}],
    explanation={
    'sv': 'Ihållande betyder att något pågår länge och inte går över. Man säger till exempel ihållande hosta eller ihållande regn. I råd från vården står det ofta att man ska söka hjälp om ett symtom är ihållande, alltså inte blir bättre efter några dagar.',
    'ja': '「ihållande」は、{何|なに}かが{長|なが}く{続|つづ}いておさまらないことです。「{続|つづ}く{咳|せき}」「{降|ふ}り{続|つづ}く{雨|あめ}」のように{使|つか}います。{医療|いりょう}のアドバイスには、{症状|しょうじょう}が「ihållande」、つまり{数日|すうじつ}たってもよくならないときは{受診|じゅしん}するように、とよく{書|か}かれています。'},
    usageNote={
    'sv': 'Något som är ihållande finns där hela tiden. Om det försvinner en stund och sedan kommer tillbaka, säger man i stället att det kommer och går.',
    'ja': '「ihållande」なものはずっと{続|つづ}いています。しばらく{消|き}えてまた{戻|もど}ってくるものには、「komma och gå」と{言|い}います。'})
reading = ('En cykeltur i regnet', [
 'Sara och Jonas har bestämt att de ska cykla till en sjö utanför stan på lördagen. Men på fredag kväll läser Sara om vädret i mobilen. – Det blir regnväder i morgon, säger hon. Ihållande regn hela förmiddagen.',
 '– Vi cyklar ändå, säger Jonas. Lite regn är inte farligt. På lördag morgon duggar det bara. Det är ett lätt duggregn som nästan inte känns. De tar på sig regnjackorna och cyklar iväg.',
 'Men efter en halvtimme börjar det ösregna. Vattnet rinner på vägen, och de har inget ställe att stå under. När de kommer fram till sjön är de genomblöta. – Du sa att lite regn inte är farligt, säger Sara.',
 'De ställer sig under ett stort träd och äter sin lunch. Efter en stund blir det uppehåll, och solen tittar fram. Jonas lägger sin jacka på en sten i solen.',
 'På vägen hem börjar det regna igen. – Det har varit en regnig sommar, säger Jonas. – Ja, säger Sara och skrattar. Nästa gång stannar vi hemma när det ska regna.'],
 [ch('q1', 'detail', 'Hur var vädret när Sara och Jonas cyklade iväg?', ['Det duggade', 'Det ösregnade', 'Det var uppehåll', 'Det snöade'],
     'På lördag morgon duggar det bara.', '{土曜日|どようび}の{朝|あさ}は、{小雨|こさめ}がぱらついているだけでした。'),
  ch('q2', 'usage', 'Vad betyder det att det börjar ösregna?', ['Det börjar regna mycket och hårt', 'Det börjar regna lite', 'Det slutar regna', 'Det börjar snöa'],
     'Men efter en halvtimme börjar det ösregna.', '「ösregna」は、{雨|あめ}がたくさん{激|はげ}しく{降|ふ}ることです。'),
  ch('q3', 'inference', 'Varför var de genomblöta när de kom fram till sjön?', ['De hade inget ställe att stå under', 'De hade badat i sjön', 'De hade inga regnjackor', 'Det hade duggat hela dagen'],
     'Vattnet rinner på vägen, och de har inget ställe att stå under.', '{雨宿|あまやど}りできる{場所|ばしょ}がなかったので、びしょぬれになりました。'),
  tf('q4', 'detail', 'Vid sjön blev det en stund utan regn.', True,
     'Efter en stund blir det uppehåll, och solen tittar fram.', 'しばらくすると{雨|あめ}がやみ、{太陽|たいよう}が{顔|かお}を{出|だ}しました。'),
  tf('q5', 'inference', 'Sara tyckte att Jonas hade rätt om regnet.', False,
     '– Du sa att lite regn inte är farligt, säger Sara.', 'サラは{皮肉|ひにく}を{言|い}っています。ヨナスが{正|ただ}しかったとは{思|おも}っていません。')])
conv = ('Ni pratar om regn och om vad man gör när det regnar.',
 ['Vad gör du hellre när det regnar: stannar inne eller går ut ändå?', 'Har du kommit hem genomblöt någon gång? Vad hände?',
  'Regnar det mer i Sverige eller i Japan, tycker du?', 'Vad tar du med dig när det duggar, och när det ösregnar?'])
vd(141, 'en-cykeltur-i-regnet', 'En cykeltur i regnet', '{雨|あめ}の{中|なか}のサイクリング',
   'Lär dig att beskriva olika sorters regn, från lätt till mycket hårt, och berätta vad som händer när man blir ute i regnväder.',
   '{弱|よわ}い{雨|あめ}から{激|はげ}しい{雨|あめ}まで、いろいろな{雨|あめ}を{説明|せつめい}し、{雨|あめ}の{日|ひ}に{外|そと}にいるとどうなるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'väder'])
