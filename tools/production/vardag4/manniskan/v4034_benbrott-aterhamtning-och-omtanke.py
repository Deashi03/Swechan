import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.benskörhet.1', usageNote={'sv': 'Benskörhet är en sjukdom i själva benet, som blir tunt och lätt går sönder. Benmärg är den mjuka massan inne i benen, där blodet bildas.',
    'ja': '「benskörhet」は{骨|ほね}そのものが{薄|うす}く{壊|こわ}れやすくなる{病気|びょうき}です。「benmärg」は{骨|ほね}の{中|なか}のやわらかい{部分|ぶぶん}で、そこで{血液|けつえき}がつくられます。'},
    explanation={'sv': 'Benskörhet betyder att benen blir tunna och lätta att bryta. Det är vanligt hos äldre, särskilt kvinnor. Sverige är ett av de länder där flest bryter höften på grund av benskörhet. Man kan skydda benen genom att röra på sig, äta mat med kalcium och vara ute i solen, något som många svenskar får för lite av på vintern.',
                 'ja': '「benskörhet」は、{骨|ほね}が{薄|うす}くなり、{折|お}れやすくなることです。{高齢者|こうれいしゃ}、{特|とく}に{女性|じょせい}に{多|おお}く{見|み}られます。スウェーデンは、{骨粗|こつそ}しょう{症|しょう}で{股関節|こかんせつ}を{骨折|こっせつ}する{人|ひと}がもっとも{多|おお}い{国|くに}の{一|ひと}つです。{体|からだ}を{動|うご}かし、カルシウムの{多|おお}い{食事|しょくじ}をとり、{冬|ふゆ}に{不足|ふそく}しがちな{日光|にっこう}を{浴|あ}びることで{骨|ほね}を{守|まも}れます。'})
reading = ('Ett kort till Lena', [
 'I februari halkade Elsa på isen och bröt skenbenet. Hon är 68 år, och på sjukhuset fick hon veta att hon har benskörhet. – Därför gick benet av så lätt, sa läkaren.',
 'Läkaren förklarade att benen inte är döda. De förändras hela livet, och inne i dem finns benmärgen, där blodet bildas. – Med rörelse och rätt mat kan du göra benen starkare, sa hon.',
 'Elsas vän Lena kom och hälsade på flera gånger. Hon tog med mat och satt kvar och pratade. Lena hade själv brutit armen för några år sedan, så hon kände med Elsa. Hon visste hur tråkigt det är att inte kunna gå ut.',
 'Efter gipset började Elsa träna med en sjukgymnast. De arbetade med balans och koordination, och hon fick öva reaktionsförmågan genom att fånga en boll. – Din motorik är bra, sa sjukgymnasten, men återhämtningen tar tid. Kom ihåg att stretcha varje kväll.',
 'Nu är det maj, och Elsa går långa promenader igen. I dag skriver hon ett tackkort till Lena. ”Tack för all mat och alla samtal. Utan dig hade vintern varit mycket längre.”'],
 [ch('q1', 'detail', 'Vad hände med Elsa i februari?', ['Hon bröt skenbenet.', 'Hon bröt armen.', 'Hon fick blodbrist.', 'Hon flyttade.'],
     'I februari halkade Elsa på isen och bröt skenbenet.', '2{月|がつ}にエルサは{氷|こおり}の{上|うえ}ですべって、すねの{骨|ほね}を{折|お}りました。'),
  tf('q2', 'detail', 'Läkaren säger att man inte kan göra något åt benskörhet.', False,
     '– Med rörelse och rätt mat kan du göra benen starkare, sa hon.', '{運動|うんどう}と{正|ただ}しい{食事|しょくじ}で{骨|ほね}を{強|つよ}くできると{言|い}っています。'),
  ch('q3', 'usage', 'Varför kände Lena med Elsa?', ['Hon hade själv brutit armen.', 'Hon är läkare.', 'Hon har också benskörhet.', 'Hon bor i samma hus.'],
     'Lena hade själv brutit armen för några år sedan, så hon kände med Elsa.', 'レーナも{以前|いぜん}{腕|うで}を{骨折|こっせつ}したので、エルサの{気持|きも}ちが{分|わ}かりました。'),
  ch('q4', 'detail', 'Hur övade Elsa reaktionsförmågan?', ['Hon fångade en boll.', 'Hon gick i trappor.', 'Hon simmade.', 'Hon stretchade.'],
     'De arbetade med balans och koordination, och hon fick öva reaktionsförmågan genom att fånga en boll.', 'ボールを{取|と}る{練習|れんしゅう}で{反応速度|はんのうそくど}を{鍛|きた}えました。'),
  tf('q5', 'inference', 'Elsa är tacksam för att Lena var en bra vän under vintern.', True,
     '”Tack för all mat och alla samtal.', '{食事|しょくじ}と{会話|かいわ}へのお{礼|れい}をカードに{書|か}いています。')])
conv = ('Ni pratar om att bli skadad och om att stötta en vän.',
 ['Har du någon gång brutit något? Hur lång tid tog återhämtningen?', 'Hur visar du att du känner med en vän som har det svårt?',
  'Skriver du tackkort? När?', 'Vad kan man göra för att få starka ben när man blir äldre?'])
v4(34, 'benbrott-aterhamtning-och-omtanke', 'Benbrott, återhämtning och omtanke', '{骨折|こっせつ}、{回復|かいふく}、そして{思|おも}いやり',
   'Lär dig berätta om ett benbrott och träningen efteråt, och om hur man visar omtanke och tackar en vän som har hjälpt till.',
   '{骨折|こっせつ}とその{後|ご}のリハビリについて{話|はな}し、{助|たす}けてくれた{友|とも}だちへの{思|おも}いやりや{感謝|かんしゃ}の{伝|つた}え{方|かた}が{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'vänskap'],
   factSources=[('Benskörhet är vanligt hos äldre kvinnor, och rörelse och mat med kalcium hjälper benen.', '1177: Benskörhet', 'årligen')])
