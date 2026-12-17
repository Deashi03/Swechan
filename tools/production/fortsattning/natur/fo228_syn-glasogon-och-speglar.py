import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.spegelvänd.1', examples=[
 {'sv': 'På bilden från telefonens kamera var texten spegelvänd.', 'ja': 'スマートフォンのカメラの{写真|しゃしん}では、{文字|もじ}が{左右反転|さゆうはんてん}していました。'},
 {'sv': 'På ambulansens framsida står ordet spegelvänt, så att bilförare kan läsa det i backspegeln.', 'ja': '{救急車|きゅうきゅうしゃ}の{前|まえ}には、{運転手|うんてんしゅ}がバックミラーで{読|よ}めるように、{文字|もじ}が{左右反転|さゆうはんてん}して{書|か}かれています。'}])
fix('s.elektromagnetisk-våg.1', defSv='En våg av energi som kan gå också genom vakuum, till exempel ljus.',
 defJa='{光|ひかり}のように、{真空|しんくう}の{中|なか}も{進|すす}むことができるエネルギーの{波|なみ}。',
 explanation={'sv': 'En elektromagnetisk våg är en våg som inte behöver luft eller vatten för att komma fram. Den kan gå genom tomma rymden, och i vakuum går alla elektromagnetiska vågor med ljusets hastighet. Radiovågor, mikrovågor och det ljus som vi ser är alla elektromagnetiska vågor. Skillnaden är hur långa vågorna är.',
  'ja': '「elektromagnetisk våg（{電磁波|でんじは}）」は{電気|でんき}と{磁気|じき}の{波|なみ}で、{進|すす}むのに{空気|くうき}や{水|みず}を{必要|ひつよう}としません。{何|なに}もない{宇宙|うちゅう}も{進|すす}むことができ、{真空|しんくう}ではすべての{電磁波|でんじは}が{光|ひかり}の{速|はや}さで{進|すす}みます。{電波|でんぱ}、マイクロ{波|は}、そして{目|め}に{見|み}える{光|ひかり}はすべて{電磁波|でんじは}です。{違|ちが}いは{波|なみ}の{長|なが}さです。'})
reading = ('Ögon, glasögon och speglar', [
 'Ljus är en elektromagnetisk våg, precis som radiovågor och mikrovågor. Det ljus som vi kan se med ögonen är bara en liten del av alla elektromagnetiska vågor. När ljuset kommer in i ögat, samlar linsen i ögat ljuset så att det blir en skarp bild längst bak i ögat.',
 'Hos många människor blir bilden inte skarp. Den som är närsynt ser bra på nära håll, men suddigt långt bort. Ögat samlar ljuset lite för tidigt, framför den plats där bilden ska bli skarp. Den som är långsynt ser i stället bra långt bort, men har svårt att se skarpt när hon läser.',
 'En optiker testar synen och säljer glasögon och kontaktlinser. Glasögon sitter i en ram framför ögonen, medan kontaktlinser är små tunna linser som man sätter direkt på ögat. Många som spelar fotboll eller åker skidor väljer hellre kontaktlinser.',
 'Speglar visar också bilder. I en vanlig spegel blir bilden spegelvänd: höger och vänster har bytt plats. Därför står ordet AMBULANS spegelvänt på ambulansens framsida, så att bilförare kan läsa det rätt i backspegeln.',
 'Vid ett hörn där man inte kan se runt, sitter det ofta en trafikspegel. Den buktar utåt, så att man ser mycket av gatan på en gång. Men spegeln förminskar allt, och bilarna ser mindre ut och verkar längre bort än de är.'],
 [ch('q1', 'detail', 'Vad är det ljus som vi kan se?', ['En liten del av alla elektromagnetiska vågor', 'Alla elektromagnetiska vågor', 'En sorts ljudvåg', 'En sorts radiovåg'],
     'Det ljus som vi kan se med ögonen är bara en liten del av alla elektromagnetiska vågor.', '{目|め}に{見|み}える{光|ひかり}は、{電磁波|でんじは}{全体|ぜんたい}のごく{一部|いちぶ}です。'),
  tf('q2', 'usage', 'Den som är närsynt ser bra långt bort.', False,
     'Den som är närsynt ser bra på nära håll, men suddigt långt bort.', '{近視|きんし}の{人|ひと}は{近|ちか}くはよく{見|み}えますが、{遠|とお}くはぼやけて{見|み}えます。'),
  ch('q3', 'detail', 'Vad gör en optiker?', ['Testar synen och säljer glasögon', 'Lagar bilar', 'Sätter upp trafikspeglar', 'Kör ambulans'],
     'En optiker testar synen och säljer glasögon och kontaktlinser.', '{眼鏡店|めがねてん}では{視力|しりょく}を{測|はか}り、{眼鏡|めがね}やコンタクトレンズを{売|う}っています。'),
  tf('q4', 'inference', 'Om man tittar direkt på ambulansens framsida, utan spegel, är ordet svårt att läsa.', True,
     'Därför står ordet AMBULANS spegelvänt på ambulansens framsida, så att bilförare kan läsa det rätt i backspegeln.', '{文字|もじ}は{左右反転|さゆうはんてん}して{書|か}かれているので、{直接|ちょくせつ}{見|み}ると{読|よ}みにくいです。'),
  ch('q5', 'detail', 'Hur ser bilarna ut i en trafikspegel?', ['Mindre och längre bort än de är', 'Större än de är', 'Upp och ner', 'Precis som de är'],
     'Men spegeln förminskar allt, och bilarna ser mindre ut och verkar längre bort än de är.', 'カーブミラーではすべてが{小|ちい}さく{映|うつ}り、{車|くるま}は{実際|じっさい}より{遠|とお}くにあるように{見|み}えます。')])
conv = ('Ni pratar om syn, glasögon och speglar i trafiken.',
 ['Har du glasögon eller kontaktlinser? Varför valde du dem?', 'Hur ofta går du till en optiker?',
  'Finns det många trafikspeglar där du bor i Japan?', 'Vad tycker du om att se dig själv spegelvänd på bild?'])
fo(228, 'syn-glasogon-och-speglar', 'Syn, glasögon och speglar', '{視力|しりょく}、{眼鏡|めがね}、{鏡|かがみ}',
   'Lär dig förklara varför man kan behöva glasögon och hur olika speglar visar världen omkring oss.',
   'なぜ{眼鏡|めがね}が{必要|ひつよう}になることがあるのか、そしてさまざまな{鏡|かがみ}が{周|まわ}りの{世界|せかい}をどう{映|うつ}すかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'fysik', 'optik'])
