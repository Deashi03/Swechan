import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.klar.2', defSv='Om en vätska: ren, så att man kan se igenom den.',
    defJa='{液体|えきたい}について：にごりがなく、{向|む}こうが{見|み}える。')
fix('s.klar.3', defSv='Färdig med något, eller färdig att börja.',
    defJa='{何|なに}かを{終|お}えた、または{始|はじ}める{準備|じゅんび}ができた。')
fix('s.klar.4', defSv='Lätt att se eller förstå, så att man är helt säker.',
    defJa='{見|み}てすぐわかり、{理解|りかい}しやすいので、{迷|まよ}うことがない。')
fix('s.klar.5', defSv='Om ljud eller röst: ren och tydlig, så att man hör den bra.',
    defJa='{音|おと}や{声|こえ}について：にごりがなく、はっきり{聞|き}こえる。')
reading = ('En vinterveckas väder', [
 'Kenji bor i Uppsala sedan i höstas. Hans syster Yuki i Japan frågar hur vädret är i Sverige på vintern. Kenji skriver ett långt meddelande till henne.',
 '”Hej Yuki! På måndagen var det mulet hela dagen. Molnen var grå och tjocka, och solen syntes inte alls. Sådant väder kallas gråväder. I november och december är det ofta gråväder i flera veckor.',
 'På tisdagen var det molnigt, men efter lunch såg jag att solen tittade fram en stund. På onsdagen var det halvklart, alltså lite sol och lite moln. Det var en ganska fin dag.',
 'På torsdagen var himlen helt klar. Det var vackert, men det var också hundkallt: minus tjugo grader! När himlen är klar på vintern blir det ofta mycket kallt, eftersom inga moln håller kvar värmen. Vid sjön blåste en isande vind, så jag gick snabbt hem.',
 'I Japan går man gärna i skuggan på sommaren, när solen är för stark. Här är det tvärtom. På vintern vill alla stå i solen, även om det bara är en liten stund. Hälsningar från Kenji”'],
 [ch('q1', 'detail', 'Hur var vädret på måndagen?', ['Mulet hela dagen', 'Klart och kallt', 'Halvklart', 'Varmt och soligt'],
     'På måndagen var det mulet hela dagen.', '{月曜日|げつようび}は{一日中|いちにちじゅう}どんよりと{曇|くも}っていました。'),
  ch('q2', 'usage', 'Vad betyder det att solen tittade fram?', ['Solen syntes en stund mellan molnen', 'Solen gick ner', 'Solen var för stark', 'Solen syntes inte alls'],
     'På tisdagen var det molnigt, men efter lunch såg jag att solen tittade fram en stund.', '{雲|くも}の{間|あいだ}から{太陽|たいよう}がしばらく{顔|かお}を{出|だ}した、という{意味|いみ}です。'),
  ch('q3', 'inference', 'Varför blir det ofta mycket kallt när himlen är klar på vintern?', ['Inga moln håller kvar värmen', 'Solen är för stark', 'Det blåser från sjön', 'Det snöar mycket'],
     'När himlen är klar på vintern blir det ofta mycket kallt, eftersom inga moln håller kvar värmen.', '{雲|くも}がないと{暖|あたた}かさが{逃|に}げてしまうので、{冬|ふゆ}の{晴|は}れた{日|ひ}はとても{寒|さむ}くなります。'),
  tf('q4', 'detail', 'Kenji stannade länge vid sjön på torsdagen.', False,
     'Vid sjön blåste en isande vind, så jag gick snabbt hem.', '{湖|みずうみ}のそばでは{身|み}を{切|き}るような{風|かぜ}が{吹|ふ}いていたので、ケンジはすぐに{家|いえ}に{帰|かえ}りました。'),
  tf('q5', 'inference', 'I Sverige vill man gärna stå i solen på vintern.', True,
     'På vintern vill alla stå i solen, även om det bara är en liten stund.', 'スウェーデンでは、{冬|ふゆ}は{少|すこ}しの{時間|じかん}でもみんな{日|ひ}なたにいたいと{思|おも}います。')])
conv = ('Ni pratar om vädret i Sverige och i Japan.',
 ['Vilket väder tycker du bäst om: klart, halvklart eller mulet?', 'Hur mår du efter många dagar med gråväder?',
  'Har du varit ute när det var hundkallt? Vad hade du på dig?', 'När söker du skugga, och när vill du stå i solen?'])
vd(127, 'moln-sol-och-kalla-dagar', 'Moln, sol och kalla dagar', '{雲|くも}、{太陽|たいよう}、{寒|さむ}い{日|ひ}',
   'Lär dig berätta hur himlen ser ut, från klart till mulet, och säga att det är mycket kallt ute.',
   '{晴|は}れから{曇|くも}りまで{空|そら}の{様子|ようす}を{伝|つた}え、{外|そと}がとても{寒|さむ}いことを{言|い}えるようになります。',
   'B1', reading, conv, tags=['natur', 'väder'])
