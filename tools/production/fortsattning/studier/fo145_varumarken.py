import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.piratkopia.2', defSv='En film eller ett spel som någon har kopierat och sprider utan lov.',
 defJa='{許可|きょか}なくコピーされて{広|ひろ}められた{映画|えいが}やゲーム。')
fix('s.märkeslojal.1', explanation={'sv': 'En märkeslojal kund väljer samma märke igen och igen, även när det finns billigare eller nya alternativ. Det kan handla om allt från kaffe och tandkräm till mobiler och bilar. Företag gör mycket för att kunderna ska bli märkeslojala, till exempel med kundklubbar och rabatter.',
 'ja': '「märkeslojal」な{客|きゃく}は、もっと{安|やす}いものや{新|あたら}しいものがあっても、{何度|なんど}も{同|おな}じブランドを{選|えら}びます。コーヒーや{歯|は}みがき{粉|こ}から、スマホや{車|くるま}まで、いろいろなものについて{言|い}えます。{会社|かいしゃ}は、{会員|かいいん}クラブや{割引|わりびき}などで、{客|きゃく}がブランドに{忠実|ちゅうじつ}になるよう{努力|どりょく}します。'})
fix('s.statussymbol.1', explanation={'sv': 'En statussymbol är något som man inte bara köper för att använda det, utan också för att andra ska se det. Det kan vara en dyr bil, en klocka, en väska från ett lyxmärke eller den nyaste mobilen. Vad som är en statussymbol skiljer sig mellan länder, grupper och tider. Reklam för lyxmärken spelar ofta på att varan visar att man är viktig.',
 'ja': '「statussymbol」は、{使|つか}うためだけでなく、ほかの{人|ひと}に{見|み}せるために{買|か}うものです。{高級車|こうきゅうしゃ}、{時計|とけい}、{高級|こうきゅう}ブランドのバッグ、{最新|さいしん}のスマホなどです。{何|なに}がステータスシンボルになるかは、{国|くに}、グループ、{時代|じだい}によって{違|ちが}います。{高級|こうきゅう}ブランドの{広告|こうこく}は、その{商品|しょうひん}を{持|も}つと{自分|じぶん}が{重要|じゅうよう}な{人|ひと}に{見|み}える、という{気持|きも}ちをよく{利用|りよう}します。'})
fix('s.retorik.1', examples=[
 {'sv': 'Politiker och reklambyråer lär sig mycket om retorik.', 'ja': '{政治家|せいじか}や{広告代理店|こうこくだいりてん}は、レトリックについて{多|おお}くを{学|まな}びます。'},
 {'sv': 'Hon gick en kurs i retorik för att våga tala inför många människor.', 'ja': '{彼女|かのじょ}は、{大勢|おおぜい}の{人|ひと}の{前|まえ}で{話|はな}す{勇気|ゆうき}を{持|も}つために、レトリックの{講座|こうざ}を{受|う}けました。'}])
reading = ('Vad är ett varumärke värt?', [
 'Ett varumärke är mer än ett namn och en logotyp. Det är också den bild som människor har av företaget, alltså dess image. När vi köper en märkesvara betalar vi därför inte bara för själva varan. Vi betalar också för det som vi förknippar märket med, till exempel kvalitet, trygghet eller glädje.',
 'Företag arbetar hårt för att bygga upp den bilden. Ett sätt är att använda en maskot, ofta ett djur, som både barn och vuxna lätt känner igen. Ett annat sätt är reklam. Reklam bygger på retorik, konsten att tala och skriva så att andra håller med. Den använder många knep: ett pris som slutar på 99, en glad familj i bilden eller orden ”bara i dag”.',
 'Målet är att få märkeslojala kunder. En sådan kund väljer samma märke igen och igen, även när det finns billigare alternativ. Det gäller allt från kaffe och tandkräm till bilar.',
 'Ett lyxmärke gör mycket dyra varor, som väskor och klockor. Här köper många inte bara en sak som de ska använda. De köper en statussymbol, något som visar andra att de har pengar. Vad som räknas som en statussymbol skiljer sig mellan länder och tider.',
 'Eftersom kända märken är värda så mycket finns det också piratkopior. De ser ut som äkta varor men är gjorda av någon annan, utan lov och oftast av sämre kvalitet. Det är förbjudet att sälja dem, och tullen stoppar varje år många paket med sådana kopior.'],
 [ch('q1', 'detail', 'Vad betalar vi för när vi köper en märkesvara, enligt texten?', ['Både för varan och för det vi förknippar märket med', 'Bara för själva varan', 'Bara för reklamen', 'Bara för förpackningen'],
     'Vi betalar också för det som vi förknippar märket med, till exempel kvalitet, trygghet eller glädje.', '{品質|ひんしつ}、{安心|あんしん}、{喜|よろこ}びなど、そのブランドから{連想|れんそう}するものにもお{金|かね}を{払|はら}っています。'),
  ch('q2', 'usage', 'Vilket är ett exempel på ett knep i reklam?', ['Ett pris som slutar på 99', 'En dyr väska', 'En äkta klocka', 'Ett billigt alternativ'],
     'Den använder många knep: ett pris som slutar på 99, en glad familj i bilden eller orden ”bara i dag”.', '99で{終|お}わる{値段|ねだん}、{写真|しゃしん}の{中|なか}の{楽|たの}しそうな{家族|かぞく}、「{今日|きょう}だけ」という{言葉|ことば}などが{手口|てぐち}の{例|れい}です。'),
  tf('q3', 'detail', 'En märkeslojal kund byter märke så fort det finns ett billigare alternativ.', False,
     'En sådan kund väljer samma märke igen och igen, även när det finns billigare alternativ.', 'ブランドに{忠実|ちゅうじつ}な{客|きゃく}は、{安|やす}いものがあっても{同|おな}じブランドを{選|えら}び{続|つづ}けます。'),
  tf('q4', 'inference', 'Samma sak kan vara en statussymbol i ett land men inte i ett annat.', True,
     'Vad som räknas som en statussymbol skiljer sig mellan länder och tider.', '{何|なに}がステータスシンボルになるかは{国|くに}や{時代|じだい}によって{違|ちが}います。'),
  ch('q5', 'detail', 'Vad är sant om piratkopior?', ['De är oftast av sämre kvalitet', 'De är gjorda av samma företag', 'Det är tillåtet att sälja dem', 'De kostar mer än äkta varor'],
     'De ser ut som äkta varor men är gjorda av någon annan, utan lov och oftast av sämre kvalitet.', '{偽物|にせもの}は{本物|ほんもの}のように{見|み}えますが、{別|べつ}の{人|ひと}が{許可|きょか}なく{作|つく}ったもので、たいてい{品質|ひんしつ}が{悪|わる}いです。')])
conv = ('Ni pratar om märken, reklam och vad ni själva köper.',
 ['Är du märkeslojal när det gäller någon vara? Vilken?', 'Vad förknippar du med ett känt svenskt eller japanskt märke?',
  'Vad är en statussymbol i Japan i dag? Är det samma i Sverige?', 'Har du sett en piratkopia någon gång? Hur märkte du det?'])
fo(145, 'varumarken', 'Varumärken', 'ブランド',
   'Lär dig förklara varför folk betalar mer för kända märken och hur företag bygger bilden av sitt märke.',
   '{人|ひと}がなぜ{有名|ゆうめい}なブランドに{多|おお}くのお{金|かね}を{払|はら}うのか、そして{会社|かいしゃ}が{自分|じぶん}たちのブランドのイメージをどのように{作|つく}るのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['studier', 'marknadsföring', 'varumärken'])
