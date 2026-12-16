import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Fem smaker', [
 'Aiko och Erik går på en kurs om smak. Läraren säger att tungan känner fem grundsmaker: sött, surt, salt, beskt och umami.',
 '– Umami är ett japanskt ord, säger läraren. Aiko blir glad. – Umami finns i buljong, soja och ost, säger hon.',
 'De får smaka på olika saker. Honung har mycket sötma. Citron har mycket syra. Ost har sälta. Mörk choklad och kaffe är beska. – Kaffet är bittert, säger Erik och tar socker.',
 'Efter det blundar de och luktar. – Mycket av det vi tror är smak är egentligen lukt, säger läraren. Kanel har en söt lukt, och färskt bröd luktar gott.',
 'Sedan får de smaka på wasabi och pepparrot. Båda är starka och känns i näsan. – Pepparrot liknar wasabi, säger Aiko, men den är vit och inte grön.',
 'Till sist får de lukta på en gammal ost. – Usch, vilken lukt! säger Erik. Men när han smakar på den är den god.'],
 [ch('q1', 'detail', 'Hur många grundsmaker känner tungan, enligt läraren?', ['Fem', 'Tre', 'Fyra', 'Sex'],
     'Läraren säger att tungan känner fem grundsmaker: sött, surt, salt, beskt och umami.', '{先生|せんせい}によると、{舌|した}は5つの{基本味|きほんみ}を{感|かん}じます。'),
  tf('q2', 'inference', 'Aiko blir glad för att ett ord från hennes eget språk används i kursen.', True,
     '– Umami är ett japanskt ord, säger läraren.', 'umami は{日本語|にほんご}から{来|き}た{言葉|ことば}なので、アイコはうれしくなります。'),
  tf('q3', 'detail', 'Citron har mycket sötma.', False,
     'Citron har mycket syra.', '{甘|あま}いのははちみつで、レモンは{酸味|さんみ}が{強|つよ}いです。'),
  ch('q4', 'usage', 'Varför säger Erik att kaffet är bittert?', ['Det smakar beskt på ett sätt som han inte tycker om.', 'Det är för sött.', 'Det är för salt.', 'Det har för mycket umami.'],
     '– Kaffet är bittert, säger Erik och tar socker.', '「bitter」は、いやな{感|かん}じに{苦|にが}いという{意味|いみ}です。だからエリックは{砂糖|さとう}を{入|い}れます。'),
  ch('q5', 'detail', 'Hur är pepparrot olik wasabi, enligt Aiko?', ['Den är vit och inte grön.', 'Den är söt.', 'Den känns inte i näsan.', 'Den har ingen smak.'],
     '– Pepparrot liknar wasabi, säger Aiko, men den är vit och inte grön.', 'アイコによると、ホースラディッシュはわさびに{似|に}ていますが、{緑|みどり}ではなく{白|しろ}です。')])
conv = ('Ni pratar om smak och lukt: de fem grundsmakerna, umami i japansk mat, och vilka smaker och lukter du tycker om eller inte tål.',
 ['Vilken grundsmak tycker du mest om?', 'Vilka japanska livsmedel har mycket umami?', 'Finns det någon mat som luktar illa men smakar gott?', 'Har du ätit pepparrot? Vad tyckte du?'])
v3(57, 'grundsmaker-och-dofter', 'Grundsmaker och dofter', '{基本|きほん}の{味|あじ}と{香|かお}り',
   'Lär dig beskriva vad tungan och näsan känner när man äter, med ord för de fem grundsmakerna, starka kryddor och goda och dåliga lukter.',
   '{食|た}べるときに{舌|した}と{鼻|はな}が{感|かん}じることを、5つの{基本味|きほんみ}、{辛|から}い{薬味|やくみ}、よいにおい・いやなにおいを{表|あらわ}す{言葉|ことば}で{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat'],
   factSources=[{'text': 'Man räknar med fem grundsmaker: sött, surt, salt, beskt och umami. Umami beskrevs 1908 av den japanske kemisten Kikunae Ikeda.', 'source': 'Kurihara, K., ”Glutamate: from discovery as a food flavor to role as a basic taste (umami)”, American Journal of Clinical Nutrition 2009', 'checked': '2026-11-28', 'recheck': 'aldrig'}])
