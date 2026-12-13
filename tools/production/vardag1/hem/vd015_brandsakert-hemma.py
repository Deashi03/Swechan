import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.brandvarnare.1', defSv='En liten sak i taket som piper högt när det kommer rök.')
fix('s.larm.1', defSv='Ett högt ljud som säger att det finns en fara.',
    examples=[{'sv': 'Larmet går när Erik steker fisk.', 'ja': 'エリックが{魚|さかな}を{焼|や}くと{警報|けいほう}が{鳴|な}ります。'}])
fix('s.brandsläckare.1', defSv='En sak som man använder för att stoppa en brand.')
fix('s.brandfilt.1', defSv='En filt som man lägger över en liten eld, så att den slutar brinna.',
    usageNote={'sv': 'Häll aldrig vatten på fett som brinner!', 'ja': '{燃|も}えている{油|あぶら}には{絶対|ぜったい}に{水|みず}をかけないでください！'})
fix('s.spisvakt.1', defSv='En sak som stänger av spisen om den har varit på för länge.')
reading = ('Ett säkert hem', [
 'Det är den första december. Många i Sverige testar sin brandvarnare den dagen, och Anna gör det också. Hon trycker på knappen, och brandvarnaren piper högt. Den fungerar.',
 'Förra året hade Anna en liten olycka i köket. Hon stekte kött, och plötsligt började det brinna i pannan. Larmet gick direkt. Anna tog brandfilten och lade den över pannan. Efter några sekunder var elden borta.',
 '– Det kunde ha blivit en stor brand, tänkte hon efteråt. Sedan dess har hon en brandsläckare i hallen också. Hon vet var den står och hur man använder den.',
 'Annas pappa är åttio år och bor ensam. Ibland glömmer han att stänga av spisen. Därför har han en spisvakt nu. Den stänger av spisen om den har varit på för länge.',
 'När Annas brorson hälsar på tänker hon på säkerheten för barn. Diskmedel och andra giftiga saker står högt upp i ett skåp, där han inte kommer åt dem.'],
 [ch('q1', 'detail', 'Vad gör Anna den första december?', ['Hon testar sin brandvarnare.', 'Hon köper en brandsläckare.', 'Hon hälsar på sin pappa.', 'Hon lagar mat åt sin brorson.'],
     'Många i Sverige testar sin brandvarnare den dagen, och Anna gör det också.', '12{月|がつ}1{日|ついたち}に、アンナは{火災報知器|かさいほうちき}を{点検|てんけん}します。'),
  tf('q2', 'detail', 'Anna hällde vatten på pannan när det brann.', False,
     'Anna tog brandfilten och lade den över pannan.', 'アンナは{水|みず}ではなく、{消火|しょうか}ブランケットをフライパンにかぶせました。'),
  ch('q3', 'inference', 'Varför har Anna en brandsläckare i hallen nu?', ['Olyckan i köket gjorde henne rädd för en brand.', 'Hennes pappa gav den till henne.', 'Den fanns redan när hon flyttade in.', 'Brandvarnaren fungerar inte.'],
     '– Det kunde ha blivit en stor brand, tänkte hon efteråt.', '{台所|だいどころ}の{事故|じこ}のあと、{大|おお}きな{火事|かじ}になったかもしれないと{思|おも}ったからです。'),
  ch('q4', 'usage', 'Vad gör en spisvakt?', ['Den stänger av spisen om den har varit på för länge.', 'Den piper när det kommer rök.', 'Den stoppar eld i en panna.', 'Den gör maten varm.'],
     'Den stänger av spisen om den har varit på för länge.', 'コンロの{自動消火装置|じどうしょうかそうち}は、コンロが{長|なが}くついているとそれを{切|き}ります。'),
  tf('q5', 'inference', 'Anna vill inte att brorsonen ska kunna ta de giftiga sakerna.', True,
     'Diskmedel och andra giftiga saker står högt upp i ett skåp, där han inte kommer åt dem.', '{食器用洗剤|しょっきようせんざい}などの{有毒|ゆうどく}なものは、{甥|おい}の{手|て}が{届|とど}かない{高|たか}い{戸棚|とだな}に{置|お}いてあります。')])
conv = ('Ni pratar om säkerhet hemma och vad man gör om det börjar brinna.',
 ['Har du en brandvarnare hemma? Hur ofta testar du den?', 'Vad gör man om det börjar brinna i en panna?',
  'Vilka giftiga saker finns i ett vanligt hem?', 'Hur tänker man på säkerhet hemma i Japan, till exempel vid jordbävningar?'])
vd(15, 'brandsakert-hemma', 'Brandsäkert hemma', '{家|いえ}の{火災対策|かさいたいさく}',
   'Lär dig prata om säkerhet hemma och berätta vad man gör om det börjar brinna i köket.',
   '{家|いえ}の{安全|あんぜん}について{話|はな}し、{台所|だいどころ}で{火|ひ}が{出|で}たときにどうするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hemmet', 'säkerhet'],
   factSources=[('Den första december testar många svenskar sin brandvarnare.', 'MSB, Brandvarnarens dag (msb.se)', 'aldrig')])
