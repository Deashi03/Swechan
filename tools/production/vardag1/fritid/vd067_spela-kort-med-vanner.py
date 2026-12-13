import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ess.2', defSv='När man servar så bra att motspelaren inte når bollen alls.')
fix('s.giv.1', examples=[
    {'sv': 'Vi spelar en giv till innan vi går hem.', 'ja': '{帰|かえ}る{前|まえ}に、もう{一勝負|ひとしょうぶ}します。'},
    {'sv': 'Efter tre givar hade Sara vunnit två gånger.', 'ja': '3{回|かい}の{勝負|しょうぶ}のうち、サラは2{回|かい}{勝|か}っていました。'}],
    explanation={
    'sv': 'En giv börjar när någon blandar och delar ut korten, och den är slut när alla kort är spelade. Sedan räknar man ihop hur det gick, och nästa spelare delar ut. Ett kortspel består ofta av många givar. ”Det är din giv” betyder att det är du som ska dela ut. Giv är inte samma sak som stick: ett stick är bara de kort som alla lägger på bordet, ett kort var, och en giv innehåller många stick.',
    'ja': '「giv」は、{誰|だれ}かがカードを{切|き}って{配|くば}るところから{始|はじ}まり、すべてのカードを{出|だ}し{終|お}わると{終|お}わります。そのあと{結果|けっか}を{数|かぞ}え、{次|つぎ}の{人|ひと}が{配|くば}ります。トランプのゲームは、たいてい{何回|なんかい}もの「giv」でできています。「Det är din giv」は「あなたが{配|くば}る{番|ばん}です」という{意味|いみ}です。「stick」とは{違|ちが}います。「stick」は{全員|ぜんいん}が1{枚|まい}ずつテーブルに{出|だ}したカードだけのことで、{一|ひと}つの「giv」の{中|なか}に「stick」がいくつもあります。'})
fix('s.giv.2', examples=[{'sv': 'Med den nya chefen blev det en ny giv på jobbet.', 'ja': '{新|あたら}しい{上司|じょうし}が{来|き}て、{職場|しょくば}は{新|あら}たな{局面|きょくめん}を{迎|むか}えました。'}])
fix('s.stick.2', defSv='De kort som alla lägger på bordet, ett kort var i tur och ordning. Den som lägger det högsta kortet får dem.',
    defJa='{全員|ぜんいん}が{順番|じゅんばん}に1{枚|まい}ずつテーブルに{出|だ}したカード。いちばん{強|つよ}いカードを{出|だ}した{人|ひと}がそれをもらう。')
fix('s.stick.1', defSv='Det man känner när något vasst går in i huden, till exempel en nål.')
fix('s.dra-lott.1', defSv='Bestämma något utan att välja själv, till exempel genom att alla tar var sitt papper utan att titta.',
    defJa='{自分|じぶん}たちで{選|えら}ばずに{決|き}める。たとえば{全員|ぜんいん}が{見|み}ないで{紙|かみ}を{一枚|いちまい}ずつ{取|と}るなどする。')
fix('s.spelare.1', examples=[{'sv': 'Ett lag i fotboll har elva spelare på planen.', 'ja': 'サッカーのチームはフィールドに{十一人|じゅういちにん}の{選手|せんしゅ}がいます。'}])
fix('s.spelare.2', defSv='En maskin som spelar upp musik eller film.')
reading = ('Spelkväll med kortlek', [
 'Det är spelkväll hemma hos Aiko och Erik. Kenji och Sara har kommit, och i kväll ska de spela kort. Erik tar fram en gammal kortlek. Men när Kenji räknar korten finns det bara 51. – Leken saknar ett kort, säger han. Till slut hittar de det under soffan. Det är ett ess.',
 'En vanlig kortlek har 52 kort i fyra färger, och det högsta kortet är oftast esset. Ofta finns det också två eller tre jokrar, men i det här spelet använder de inga. Alla drar lott om vem som ska dela ut först, och det blir Erik.',
 'Erik delar ut fem kort till varje spelare. Resten av korten lägger han mitt på bordet med baksidan upp. Kenji sorterar sina kort efter färg. – Tjuvkika inte, Sara! säger han och skrattar.',
 'I det här spelet lägger alla ett kort var. Den som lägger det högsta kortet tar sticket. När korten är slut är given slut, och den som har flest stick vinner.',
 'Efter tre givar plockar Aiko fram en liten låda. – Det här är hanafuda, japanska kort, säger hon. På korten finns inga siffror, bara bilder av blommor och växter. – Vad vackra de är, säger Sara. Kan man lägga patiens med dem? – Det vet jag inte, men jag kan visa ett spel för två, säger Aiko.'],
 [ch('q1', 'detail', 'Var hittade de kortet som saknades?', ['Under soffan', 'I en låda', 'På bordet', 'I köket'],
     'Till slut hittar de det under soffan.', '{最後|さいご}に、なくなっていたカードがソファーの{下|した}で{見|み}つかりました。'),
  ch('q2', 'detail', 'Hur lägger Erik resten av korten mitt på bordet?', ['Med baksidan upp', 'Med bilden upp', 'I fyra högar', 'Efter färg'],
     'Resten av korten lägger han mitt på bordet med baksidan upp.', '{残|のこ}りのカードは{裏|うら}を{上|うえ}にしてテーブルの{真|ま}ん{中|なか}に{置|お}きます。'),
  ch('q3', 'usage', 'Vem tar sticket?', ['Den som lägger det högsta kortet', 'Den som delar ut', 'Den som lägger sitt kort först', 'Den som har flest kort'],
     'Den som lägger det högsta kortet tar sticket.', 'いちばん{強|つよ}いカードを{出|だ}した{人|ひと}がトリックを{取|と}ります。'),
  tf('q4', 'detail', 'På korten i hanafuda finns det siffror.', False,
     'På korten finns inga siffror, bara bilder av blommor och växter.', '{花札|はなふだ}には{数字|すうじ}がなく、{花|はな}や{植物|しょくぶつ}の{絵|え}だけがあります。'),
  ch('q5', 'inference', 'Varför säger Kenji ”Tjuvkika inte”?', ['Han skojar och vill inte att Sara ser hans kort', 'Sara har redan sett alla kort', 'Sara vill lägga patiens', 'Han vill dra lott'],
     '– Tjuvkika inte, Sara! säger han och skrattar.', 'ケンジは{笑|わら}いながら{言|い}っているので、{冗談|じょうだん}です。でも{自分|じぶん}のカードをサラに{見|み}られたくはありません。')])
conv = ('Ni ska spela kort och bestämmer vilket spel ni ska spela.',
 ['Vilka kortspel kan du? Vem lärde dig dem?', 'Hur bestämmer ni vem som ska börja när ni spelar?',
  'Har du spelat hanafuda eller andra japanska kortspel? Berätta.', 'Brukar du lägga patiens, med riktiga kort eller på datorn?'])
vd(67, 'spela-kort-med-vanner', 'Spela kort med vänner', '{友|とも}だちとトランプをする',
   'Lär dig att följa med i ett kortspel: dela ut, ta stick och säga vem som vinner, och att berätta om kortspel du kan.',
   'トランプのゲームに{参加|さんか}できるようになります。カードを{配|くば}る、トリックを{取|と}る、{誰|だれ}が{勝|か}つかを{言|い}うなどの{表現|ひょうげん}を{覚|おぼ}え、{知|し}っているカードゲームについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['spel', 'fritid', 'kortspel'])
