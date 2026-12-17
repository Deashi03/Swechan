import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Battle på fritidsgården', [
 'Omar är femton år och dansar streetdance på fritidsgården i förorten varje kväll. Han började med breakdance när han var tolv, men nu provar han fler dansstilar. ”Det är det bästa med gatukultur”, säger han. ”Man får vara kreativ.”',
 'På lördag är det battle på fritidsgården. Publiken står i en ring, och mitt i ringen dansar två dansare mot varandra. De turas om: först dansar den ena i en minut, sedan utmanar den andra med sina bästa steg. Tre domare sitter vid ett bord och väljer vem som går vidare.',
 'Omar är nervös. Hans motståndare snurrar på huvudet, och publiken skriker. Sedan är det Omars tur. Han snurrar inte på huvudet, men han dansar exakt i takt med musiken och lägger in små, roliga rörelser. Domarna ler.',
 'Omar vinner inte tävlingen, men han kommer bland de fyra bästa. Efteråt tar de två dansarna i hand och kramas. ”I streetdance handlar det om respekt”, förklarar Omars ledare Daniel. ”Man dansar mot varandra, men man lär sig av varandra.”',
 'Battlen har gett Omar mer självförtroende. ”Förr vågade jag inte dansa när någon tittade”, säger han. Nästa vecka följer han med sin storasyster på en kurs i salsa. Där är han inte lika säker: han trampar på tårna på henne flera gånger. ”Det här är svårare än breakdance”, skrattar han.'],
 [ch('q1', 'detail', 'Var dansar Omar varje kväll?', ['På fritidsgården', 'På en balettskola', 'På en nattklubb', 'Hemma i köket'],
     'Omar är femton år och dansar streetdance på fritidsgården i förorten varje kväll.', '{毎晩|まいばん}、ユースセンターで{踊|おど}っています。'),
  ch('q2', 'usage', 'Vad gör domarna i en battle?', ['De väljer vem som går vidare', 'De spelar musiken', 'De dansar mot varandra', 'De säljer biljetter'],
     'Tre domare sitter vid ett bord och väljer vem som går vidare.', '{審査員|しんさいん}は{次|つぎ}に{進|すす}む{人|ひと}を{選|えら}びます。'),
  ch('q3', 'inference', 'Varför tycker domarna om Omars dans?', ['Han dansar exakt i takt och har roliga idéer', 'Han snurrar på huvudet', 'Han dansar längst', 'Han har de finaste kläderna'],
     '… han dansar exakt i takt med musiken och lägger in små, roliga rörelser. Domarna ler.', 'リズムにぴったり{合|あ}わせて、{楽|たの}しい{小|ちい}さな{動|うご}きを{入|い}れたからです。'),
  tf('q4', 'detail', 'Omar vinner hela tävlingen.', False,
     'Omar vinner inte tävlingen, men han kommer bland de fyra bästa.', '{優勝|ゆうしょう}はしませんでしたが、ベスト4まで{進|すす}みました。'),
  tf('q5', 'detail', 'Omar har fått mer självförtroende efter battlen.', True,
     'Battlen har gett Omar mer självförtroende.', 'バトルのおかげで、オマルは{前|まえ}より{自信|じしん}がつきました。')])
conv = ('Ni pratar om streetdance och gatukultur.',
 ['Har du sett en battle, på riktigt eller på nätet?', 'Varför tror du att streetdance är så populärt bland unga?', 'Vad betyder respekt i en tävling, tycker du?', 'Hur ser gatukulturen ut i Japan, till exempel i Tokyo eller Osaka?'])
v4(108, 'streetdance', 'Streetdance', 'ストリートダンス',
   'Hur man talar om streetdance och gatukultur: olika dansstilar, hur en battle går till med domare och publik i en ring, och vad tävling, respekt och självförtroende betyder för unga dansare.',
   'ストリートダンスとストリートカルチャーについて{話|はな}すための{言葉|ことば}：さまざまなダンスのスタイル、{審査員|しんさいん}と{観客|かんきゃく}の{輪|わ}があるバトルの{流|なが}れ、{若|わか}いダンサーにとっての{競争|きょうそう}、{敬意|けいい}、{自信|じしん}の{意味|いみ}を{学|まな}びます。',
   'B1', reading, conv, tags=['dans', 'kultur', 'fritid'])
