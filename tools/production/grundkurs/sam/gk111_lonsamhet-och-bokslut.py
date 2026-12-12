import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.vinstmarginal.1', explanation={
    'sv': 'Vinstmarginal visar hur mycket av varje krona som företaget får behålla som vinst. Om en vara kostar 100 kronor och vinsten är 10 kronor, är vinstmarginalen 10 procent. Matbutiker har ofta låg vinstmarginal, men säljer mycket. Mycket dyra saker, till exempel fina klockor, kan ha hög vinstmarginal.',
    'ja': '「vinstmarginal」は、1クローナのうちどれだけが{利益|りえき}として{会社|かいしゃ}に{残|のこ}るかを{示|しめ}します。100クローナの{商品|しょうひん}で{利益|りえき}が10クローナなら、{利益率|りえきりつ}は10パーセントです。スーパーは{利益率|りえきりつ}が{低|ひく}いことが{多|おお}いですが、たくさん{売|う}ります。{高級|こうきゅう}な{時計|とけい}のようなとても{高|たか}い{品物|しなもの}は、{利益率|りえきりつ}が{高|たか}いことがあります。'})
fix('s.årsredovisning.1', explanation={
    'sv': 'En förening som äger ett hus med lägenheter måste varje år skriva en årsredovisning. Där står hur mycket pengar den har, hur stora lånen är och vad som har lagats. Den som ska köpa en lägenhet där bör läsa den noga.',
    'ja': 'マンションを{持|も}つ{管理組合|かんりくみあい}は、{毎年|まいとし}「årsredovisning」を{作|つく}らなければなりません。お{金|かね}がいくらあるか、{借|か}り{入|い}れがどれくらいか、{何|なに}を{修理|しゅうり}したかが{書|か}いてあります。そこの{部屋|へや}を{買|か}う{人|ひと}はよく{読|よ}むべきです。'})

reading = ('Lönar det sig?', [
 'Ali har en liten restaurang i Örebro. Varje år i februari gör han bokslut för förra året. Då räknar han ut om restaurangen har gått med vinst eller med förlust. Han skriver också en årsredovisning, som visar hur ekonomin har varit under året.',
 'Restaurangen gick runt de första åren. Pengarna räckte till hyran, lönerna och maten, men inte till mycket mer. Ett år blev det sämre: restaurangen gick med förlust, eftersom priset på mat och el blev mycket högre.',
 'Ali tittade noga på vad som var lönsamt och vad som var olönsamt. Vinstmarginalen på lunch var låg, men på kaffe och kakor var den hög. Han började sälja mer kaffe och kakor. Han ville också spara in på el, så han köpte en ny ugn som använder mindre el.',
 'Förra året fick restaurangen för första gången ett överskott. Ali tog inte ut alla pengar själv. Han återinvesterade en stor del i restaurangen, till exempel i fler bord så att fler kunder kan sitta där.',
 '– Ett företag måste tänka på framtiden, säger Ali. Om man tar ut alla pengar, blir det svårt när ett dåligt år kommer.'],
 [ch('q1', 'detail', 'När gör Ali bokslut?', ['I februari', 'I december', 'Varje månad', 'På sommaren'],
     'Varje år i februari gör han bokslut för förra året.', 'アリは{毎年|まいとし}2{月|がつ}に{前|まえ}の{年|とし}の{決算|けっさん}をします。'),
  ch('q2', 'usage', 'Vilket uttryck passar? ”Pengarna räckte till alla kostnader, men inte till mycket mer. Restaurangen …”', ['gick runt', 'gick med förlust', 'var olönsam', 'fick ett överskott'],
     'Restaurangen gick runt de första åren.', 'お{金|かね}がすべての{費用|ひよう}にちょうど{足|た}りることを「gå runt」と{言|い}います。'),
  tf('q3', 'detail', 'Vinstmarginalen på lunch var högre än på kaffe.', False,
     'Vinstmarginalen på lunch var låg, men på kaffe och kakor var den hög.', 'ランチの{利益率|りえきりつ}は{低|ひく}く、コーヒーとお{菓子|かし}の{利益率|りえきりつ}は{高|たか}かったです。'),
  ch('q4', 'inference', 'Varför köpte Ali en ny ugn?', ['För att spara in på el', 'För att laga mer mat', 'För att den gamla var för liten', 'För att kunderna ville det'],
     'Han ville också spara in på el, så han köpte en ny ugn som använder mindre el.', '{電気|でんき}をあまり{使|つか}わない{新|あたら}しいオーブンを{買|か}って、{電気代|でんきだい}を{節約|せつやく}しました。'),
  tf('q5', 'inference', 'Ali vill ha pengar kvar i företaget om ett dåligt år kommer.', True,
     'Om man tar ut alla pengar, blir det svårt när ett dåligt år kommer.', 'お{金|かね}を{全部|ぜんぶ}{引|ひ}き{出|だ}すと、{悪|わる}い{年|とし}が{来|き}たときに{困|こま}るからです。')])
conv = ('Ni pratar om hur ett litet företag kan bli lönsamt.',
 ['Vad skulle du göra om ditt företag gick med förlust?', 'Vad är bättre: att ta ut vinsten själv eller att återinvestera den?',
  'Hur kan man spara in på kostnaderna hemma?', 'Vilka varor tror du har hög vinstmarginal?'])
gk(111, 'lonsamhet-och-bokslut', 'Lönsamhet och bokslut', '{採算|さいさん}と{決算|けっさん}',
   'Lär dig hur ett företag räknar ut om det har gått bra, vad det kan göra när det går dåligt och vad det gör med pengarna när det går bra.',
   '{会社|かいしゃ}がうまくいったかどうかをどう{計算|けいさん}するのか、うまくいかないときに{何|なに}ができるのか、そしてうまくいったときにお{金|かね}をどう{使|つか}うのかを{学|まな}びます。',
   'B2', reading, conv, tags=['ekonomi', 'företagande'])
