import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.kiss.1', synonyms=[{'senseId': 's.urin.1', 'relation': 'synonym'}],
    defSv='Vardagligt ord för det som kommer ut när man kissar.', defJa='おしっこをするときに{出|で}るもののくだけた{言|い}い{方|かた}。')
fix('s.urinprov.1', defSv='En liten mängd kiss som man lämnar för att läkaren ska kunna testa den.',
    defJa='{医者|いしゃ}が{検査|けんさ}できるように{出|だ}す{少量|しょうりょう}の{尿|にょう}（おしっこ）。')
fix('s.blåskatarr.1', synonyms=[{'senseId': 's.urinvägsinfektion.1', 'relation': 'synonym'}],
    explanation={'sv': 'Blåskatarr är ett gammalt men vanligt ord för en infektion i urinblåsan. Blåsa syftar på urinblåsan. Förr trodde många att man fick blåskatarr av att frysa eller sitta i våta badkläder, men den kommer av bakterier. Många svenskar känner igen ordet, även om läkare hellre använder ett annat ord.',
                 'ja': '「blåskatarr」は、{膀胱|ぼうこう}の{感染症|かんせんしょう}を{表|あらわ}す{古|ふる}いけれどよく{使|つか}われる{言葉|ことば}です。「blåsa」は{膀胱|ぼうこう}のことです。{昔|むかし}は、{体|からだ}が{冷|ひ}えたり{濡|ぬ}れた{水着|みずぎ}のままでいたりするとなると{考|かんが}える{人|ひと}が{多|おお}かったのですが、{原因|げんいん}は{細菌|さいきん}です。{医者|いしゃ}は{別|べつ}の{言葉|ことば}（urinvägsinfektion）を{使|つか}うほうを{好|この}みますが、{多|おお}くのスウェーデン{人|じん}がこの{言葉|ことば}を{知|し}っています。'})
fix('s.nervsystem.1', defSv='Hjärnan och alla delar i kroppen som skickar signaler till och från den.',
    defJa='{脳|のう}と、{脳|のう}との{間|あいだ}で{信号|しんごう}を{送|おく}る{体|からだ}のすべての{部分|ぶぶん}を{合|あ}わせたもの。')
reading = ('Olles frågor', [
 'Lisa har haft ont i magen i två dagar, och hon är kissnödig hela tiden. När hon går på toaletten kommer det bara lite, och det svider. Hon tror att hon har fått blåskatarr.',
 'Hon ringer vårdcentralen och får komma samma dag. Hennes son Olle, åtta år, följer med. I väntrummet läser han en bok om kroppen. – Mamma, vad är en urinblåsa? frågar han.',
 '– Det är som en liten påse där kisset samlas, säger Lisa. Från njurarna går två urinledare ner till urinblåsan. När man kissar går kisset ut genom urinröret. Olle tycker att det är både konstigt och roligt.',
 'Lisa lämnar ett urinprov, och sköterskan säger att det är en infektion. Lisa får medicin och ska dricka mycket vatten. Olle läser vidare. – Morfar har dialys, säger han. Är det för att hans njurar inte fungerar? – Ja, säger Lisa. En maskin gör det arbete som njurarna inte klarar.',
 'På vägen hem läser Olle om nervsystemet och om ansiktsmusklerna. Han gör roliga miner i bilen för att se hur många muskler han kan röra. Lisa skrattar, och nästan glömmer att hon har ont.'],
 [ch('q1', 'detail', 'Vilka symtom har Lisa?', ['Hon är ofta kissnödig och det svider.', 'Hon har feber och hosta.', 'Hon har ont i huvudet.', 'Hon kan inte sova.'],
     'Lisa har haft ont i magen i två dagar, och hon är kissnödig hela tiden.', 'リサは{二日間|ふつかかん}お{腹|なか}が{痛|いた}く、ずっとトイレに{行|い}きたい{感|かん}じがしています。'),
  ch('q2', 'usage', 'Vad gör urinledarna?', ['De för kisset från njurarna till urinblåsan.', 'De rensar blodet.', 'De rör ansiktet.', 'De skickar signaler till hjärnan.'],
     'Från njurarna går två urinledare ner till urinblåsan.', '{尿管|にょうかん}は{腎臓|じんぞう}から{膀胱|ぼうこう}へおしっこを{運|はこ}びます。'),
  tf('q3', 'detail', 'Lisa får komma till vårdcentralen först nästa vecka.', False,
     'Hon ringer vårdcentralen och får komma samma dag.', 'その{日|ひ}のうちに{行|い}けました。'),
  tf('q4', 'inference', 'Morfars njurar fungerar inte som de ska.', True,
     'En maskin gör det arbete som njurarna inte klarar.', '{透析|とうせき}は、{腎臓|じんぞう}ができない{仕事|しごと}を{機械|きかい}がすることです。'),
  ch('q5', 'inference', 'Varför gör Olle miner i bilen?', ['Han vill se hur ansiktsmusklerna fungerar.', 'Han är arg på Lisa.', 'Han har ont i magen.', 'Han vill sova.'],
     'Han gör roliga miner i bilen för att se hur många muskler han kan röra.', '{顔|かお}の{筋肉|きんにく}をいくつ{動|うご}かせるか{試|ため}しています。')],
)
conv = ('Ni pratar om kroppen och om att gå till vårdcentralen.',
 ['Hur pratar man med barn om kroppen?', 'Vad gör du om du tror att du har en infektion?',
  'Vilka ord om kroppen tycker du är svåra på svenska?', 'Vilka ord använder man i Japan för att prata med barn om att gå på toaletten?'])
v4(79, 'njurar-urinvagar-och-blaskatarr', 'Njurar och urinvägar', '{腎臓|じんぞう}と{尿路|にょうろ}',
   'Lär dig hur njurarna och urinvägarna fungerar, och berätta om en vanlig infektion och ett besök på vårdcentralen.',
   '{腎臓|じんぞう}と{尿路|にょうろ}のしくみを{学|まな}び、よくある{感染症|かんせんしょう}や{診療所|しんりょうじょ}での{受診|じゅしん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kroppen', 'hälsa'])
