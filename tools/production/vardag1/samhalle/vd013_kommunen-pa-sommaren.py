import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.folkbibliotek.1', defSv='Ett ställe som kommunen har, där alla får komma in och låna böcker gratis.',
    defJa='{市町村|しちょうそん}が{運営|うんえい}していて、{誰|だれ}でも{入|はい}って{無料|むりょう}で{本|ほん}を{借|か}りられる{場所|ばしょ}。')
fix('s.bibliotekskort.1', defSv='Ett kort som man behöver för att låna böcker på folkbiblioteket.',
    defJa='{公共図書館|こうきょうとしょかん}で{本|ほん}を{借|か}りるのに{必要|ひつよう}なカード。')
fix('s.bokbuss.1', defSv='En buss full av böcker från folkbiblioteket. Den åker runt och stannar på platser som ligger långt från staden.',
    defJa='{公共図書館|こうきょうとしょかん}の{本|ほん}をたくさん{積|つ}んだバス。{町|まち}から{遠|とお}い{場所|ばしょ}を{回|まわ}って{止|と}まる。')
fix('s.brandman.1', defSv='En person som har som jobb att stoppa eld när det brinner och att hjälpa människor när något farligt har hänt.',
    defJa='{火事|かじ}のときに{火|ひ}を{止|と}めたり、{危|あぶ}ないことが{起|お}きたときに{人|ひと}を{助|たす}けたりする{仕事|しごと}の{人|ひと}。')
reading = ('Det händer i sommar', [
 'Här kommer nyheter från kommunen. I sommar händer det mycket i staden, både för barn och vuxna.',
 'Simhallen har simskola för barn i juni. Barnen lär sig att simma i den lilla bassängen. En badvakt finns alltid vid vattnet och ser till att alla är säkra. Efter simskolan kan föräldrarna sitta en stund i bastun.',
 'Folkbiblioteket har öppet hela sommaren. På barnavdelningen läser vi sagor för de små varje onsdag. För att låna böcker behöver du ett bibliotekskort. Fråga personalen, så får du ett. Det kostar inget att låna. Bor du långt från staden? Då kommer bokbussen till dig en gång i veckan.',
 'På lördag spelar barnteatern i parken. Scenen står vid sjön. Biljetter köper du i kulturhuset.',
 'I augusti kan barnen träffa brandmän. De berättar om sitt jobb och visar sina stora röda bilar.'],
 [ch('q1', 'detail', 'Var lär sig barnen att simma?', ['I den lilla bassängen', 'I sjön', 'I bastun', 'I den stora bassängen'],
     'Barnen lär sig att simma i den lilla bassängen.', '{子|こ}どもたちは{小|ちい}さいプールで{泳|およ}ぎを{習|なら}います。'),
  ch('q2', 'usage', 'Vad gör en badvakt?', ['Hen ser till att alla är säkra i vattnet.', 'Hen säljer biljetter.', 'Hen läser sagor för barnen.', 'Hen kör bokbussen.'],
     'En badvakt finns alltid vid vattnet och ser till att alla är säkra.', '{監視員|かんしいん}はいつも{水|みず}のそばにいて、みんなが{安全|あんぜん}かどうかを{見守|みまも}ります。'),
  ch('q3', 'detail', 'Vad behöver man för att låna böcker?', ['Ett bibliotekskort', 'En biljett', 'Pengar', 'Ett kort från skolan'],
     'För att låna böcker behöver du ett bibliotekskort.', '{本|ほん}を{借|か}りるには{図書館|としょかん}カードが{必要|ひつよう}です。'),
  tf('q4', 'inference', 'Den som bor långt från staden kan inte låna böcker.', False,
     'Då kommer bokbussen till dig en gång i veckan.', '{町|まち}から{遠|とお}くに{住|す}んでいても、{週|しゅう}に{一回|いっかい}{移動図書館|いどうとしょかん}が{来|く}るので{本|ほん}を{借|か}りられます。'),
  tf('q5', 'detail', 'Barnen kan träffa brandmän i augusti.', True,
     'I augusti kan barnen träffa brandmän.', '8{月|がつ}に、{子|こ}どもたちは{消防士|しょうぼうし}に{会|あ}うことができます。')])
conv = ('Ni pratar om vad kommunen har för barn och vuxna på sommaren.',
 ['Har du gått i simskola? Var och när?', 'Hur ofta går du till biblioteket? Vad lånar du där?',
  'Har du sett en bokbuss? Finns det något liknande i Japan?', 'Vad i texten vill du helst göra i sommar?'])
vd(13, 'kommunen-pa-sommaren', 'Kommunen på sommaren', '{夏|なつ}の{市|し}のイベント',
   'Lär dig förstå ett meddelande från kommunen om vad man kan göra i simhallen, på biblioteket och i staden.',
   '{屋内|おくない}プールや{図書館|としょかん}、{町|まち}でできることについての、{市|し}からのお{知|し}らせが{分|わ}かるようになります。',
   'A2', reading, conv, tags=['samhälle', 'kommunen', 'bibliotek', 'fritid'],
   factSources=[('Det är gratis att låna böcker på folkbiblioteket i Sverige.', 'Bibliotekslagen (2013:801), 9 §', 'årligen')])
