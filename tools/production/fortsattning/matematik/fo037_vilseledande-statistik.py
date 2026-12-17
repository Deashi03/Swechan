import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.totalundersökning.1', explanation={
 'sv': 'I en totalundersökning är alla i populationen med. Det är möjligt när gruppen är liten, till exempel alla som arbetar på ett företag. För ett helt land blir det ofta för dyrt och tar för lång tid, och då gör man en urvalsundersökning i stället.',
 'ja': '「totalundersökning（{全数調査|ぜんすうちょうさ}）」では、{母集団|ぼしゅうだん}の{全員|ぜんいん}が{対象|たいしょう}になります。ある{会社|かいしゃ}で{働|はたら}く{人|ひと}{全員|ぜんいん}のように、グループが{小|ちい}さければ{可能|かのう}です。{国|くに}{全体|ぜんたい}では{費用|ひよう}も{時間|じかん}もかかりすぎることが{多|おお}いので、{代|か}わりに{標本調査|ひょうほんちょうさ}を{行|おこな}います。'})
fix('s.bruten-axel.1', explanation={
 'sv': 'En bruten axel börjar inte på noll. Det kan vara rimligt när alla värden är stora och ligger nära varandra, men då ska man visa det tydligt på axeln. Om man inte märker ut det kan diagrammet lura läsaren, eftersom staplarna inte längre visar hur stora värdena verkligen är i förhållande till varandra.',
 'ja': '「bruten axel」は、0 から{始|はじ}まらない{軸|じく}です。すべての{値|あたい}が{大|おお}きくて{互|たが}いに{近|ちか}いときには{妥当|だとう}なこともありますが、そのときは{軸|じく}にはっきり{示|しめ}すべきです。{示|しめ}さないと、{棒|ぼう}の{長|なが}さが{値|あたい}どうしの{本当|ほんとう}の{大|おお}きさの{関係|かんけい}を{表|あらわ}さなくなるので、グラフが{読|よ}む{人|ひと}をだますことになります。'})
fix('s.korrelation.1',
 examples=[{'sv': 'Det finns en korrelation mellan hur mycket glass som säljs och hur många olyckor det blir i vattnet.', 'ja': 'アイスクリームの{売|う}り{上|あ}げと{水|みず}の{事故|じこ}の{数|かず}の{間|あいだ}には{相関|そうかん}があります。'},
  {'sv': 'Att två saker har en stark korrelation betyder inte att den ena orsakar den andra.', 'ja': '{二|ふた}つのものに{強|つよ}い{相関|そうかん}があっても、{一方|いっぽう}がもう{一方|いっぽう}の{原因|げんいん}だとは{限|かぎ}りません。'}],
 explanation={
 'sv': 'Korrelation betyder att två saker hänger ihop i siffrorna: när den ena ändras, ändras ofta den andra också. Men en korrelation är inte samma sak som ett orsakssamband. När det säljs mycket glass blir det också fler olyckor i vattnet, men det är värmen som orsakar båda.',
 'ja': '「korrelation（{相関|そうかん}）」は、{数字|すうじ}の{上|うえ}で{二|ふた}つのものが{結|むす}びついていること、つまり{一方|いっぽう}が{変|か}わるともう{一方|いっぽう}も{変|か}わることが{多|おお}いことです。しかし、{相関|そうかん}は{因果関係|いんがかんけい}と{同|おな}じではありません。アイスがたくさん{売|う}れると{水|みず}の{事故|じこ}も{増|ふ}えますが、{両方|りょうほう}の{原因|げんいん}は{暑|あつ}さです。'})
reading = ('Siffror som lurar', [
 'När man vill veta vad svenskar tycker kan man inte fråga alla. En totalundersökning av hela populationen, alltså alla vuxna i landet, skulle bli alldeles för dyr. I stället tillfrågar man kanske 1 000 personer. Eftersom man bara frågar en del av alla har resultatet alltid en felmarginal.',
 'Om ett parti har 20 procent och felmarginalen är 2 procentenheter, kan det riktiga stödet vara mellan 18 och 22 procent. Om partiet har gått från 20 till 21 procent är ökningen därför inte statistiskt säkerställd. Den kan bero på vilka personer man råkade fråga.',
 'Även diagram kan lura. Ett vanligt knep är en bruten axel. Om axeln börjar på 95 i stället för på 0, ser skillnaden mycket stor ut när värdet går från 96 till 98. Ett annat knep är att plocka russinen ur kakan och bara visa de månader som var bäst.',
 'Procent kan också lura. ”Olyckorna ökade med 50 procent!” låter farligt, men i absoluta tal kanske antalet bara har gått från två till tre.',
 'I ett spridningsdiagram kan man se om två saker hänger ihop. Varje punkt visar två värden, till exempel hur mycket glass som säljs en dag och hur många olyckor det blir i vattnet. Punkterna går uppåt åt höger, så det finns en korrelation. Men glassen orsakar inte olyckorna. Båda ökar när det är varmt.'],
 [ch('q1', 'detail', 'Varför gör man inte en totalundersökning av alla vuxna i landet?', ['Den skulle bli alldeles för dyr', 'Den ger fel svar', 'Ingen vill svara', 'Den har en stor felmarginal'],
     'En totalundersökning av hela populationen, alltså alla vuxna i landet, skulle bli alldeles för dyr.', '{国|くに}の{大人|おとな}{全員|ぜんいん}を{調|しら}べる{全数調査|ぜんすうちょうさ}は、{費用|ひよう}がかかりすぎるからです。'),
  tf('q2', 'inference', 'En ökning från 20 till 21 procent visar säkert att fler stöder partiet.', False,
     'Om partiet har gått från 20 till 21 procent är ökningen därför inte statistiskt säkerställd.', '{誤差|ごさ}が 2 ポイントあるので、1 ポイントの{増加|ぞうか}は{統計的|とうけいてき}に{有意|ゆうい}ではありません。'),
  ch('q3', 'usage', 'Vad gör den som plockar russinen ur kakan?', ['Visar bara de månader som var bäst', 'Låter axeln börja på noll', 'Frågar alla i populationen', 'Räknar i absoluta tal'],
     'Ett annat knep är att plocka russinen ur kakan och bara visa de månader som var bäst.', '{都合|つごう}のいい{月|つき}だけを{見|み}せることです。'),
  ch('q4', 'detail', 'Hur mycket kanske antalet olyckor har ökat i absoluta tal?', ['Från två till tre', 'Från 20 till 21', 'Med 50 olyckor', 'Från 96 till 98'],
     'Procent kan också lura. ”Olyckorna ökade med 50 procent!” låter farligt, men i absoluta tal kanske antalet bara har gått från två till tre.', '50パーセントの{増加|ぞうか}でも、{実際|じっさい}の{数|かず}では 2 から 3 になっただけかもしれません。'),
  tf('q5', 'inference', 'Enligt texten blir det fler olyckor i vattnet för att folk äter glass.', False,
     'Men glassen orsakar inte olyckorna.', 'アイスが{事故|じこ}の{原因|げんいん}ではなく、{両方|りょうほう}とも{暑|あつ}いときに{増|ふ}えます。')])
conv = ('Ni pratar om undersökningar och diagram i nyheterna.',
 ['Har du blivit tillfrågad i en undersökning? Vad handlade den om?', 'Varför tror du att tidningar gärna skriver om ökningar i procent?',
  'Kan du komma på två saker som har en korrelation men inget orsakssamband?', 'Vad skulle du titta på först om du såg ett diagram i en reklam?'])
fo(37, 'vilseledande-statistik', 'Vilseledande statistik', '{誤解|ごかい}を{招|まね}く{統計|とうけい}',
   'Lär dig förklara hur undersökningar görs och varför ett resultat kan vara osäkert, och känna igen vanliga sätt att få siffror och diagram att lura läsaren.',
   '{調査|ちょうさ}がどのように{行|おこな}われ、なぜ{結果|けっか}が{不確|ふたし}かなことがあるのかを{説明|せつめい}し、{数字|すうじ}やグラフで{読|よ}む{人|ひと}をだますよくある{方法|ほうほう}に{気|き}づけるようになります。',
   'C1', reading, conv, tags=['matematik', 'statistik'])
