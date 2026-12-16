import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.diversifiera.1', explanation={
 'sv': 'Att diversifiera betyder att man inte lägger alla pengar på en enda sak. I stället köper man många olika aktier, eller både aktier och räntepapper, gärna från olika länder. Om en placering går dåligt kan de andra gå bra. Ordet kommer från ekonomi, men ett företag kan också diversifiera, alltså börja sälja fler olika varor.',
 'ja': '「diversifiera」は、お{金|かね}を{一|ひと}つのものだけにかけないことです。たくさんの{違|ちが}う{株|かぶ}や、{株|かぶ}と{債券|さいけん}の{両方|りょうほう}を、できれば{違|ちが}う{国|くに}から{買|か}います。{一|ひと}つの{運用先|うんようさき}がうまくいかなくても、{他|ほか}がうまくいくかもしれません。{経済|けいざい}の{言葉|ことば}ですが、{会社|かいしゃ}が{売|う}る{商品|しょうひん}の{種類|しゅるい}を{増|ふ}やすことにも{使|つか}います。'})
fix('s.diversifiering.1', explanation={
 'sv': 'Diversifiering betyder att man sprider sina pengar på många olika saker. Det är motsatsen till att lägga alla pengar i en enda aktie. Diversifiering tar inte bort risken helt, men den gör att en enda dålig placering inte kan förstöra hela sparandet.',
 'ja': '「diversifiering」は、お{金|かね}をたくさんの{違|ちが}うものに{分|わ}けることです。{一|ひと}つの{株|かぶ}にすべてのお{金|かね}を{入|い}れることの{反対|はんたい}です。リスクが{完全|かんぜん}になくなるわけではありませんが、{一|ひと}つの{悪|わる}い{運用先|うんようさき}のせいで{貯蓄|ちょちく}{全体|ぜんたい}がだめになることはなくなります。'})
reading = ('Lägg inte alla ägg i samma korg', [
 'Den som sparar i aktier vill ha en bra avkastning, men ingen kan lova en garanterad avkastning på aktier. Priset på en aktie kan gå upp och ner mycket. Om någon ändå lovar en garanterad hög avkastning ska man vara försiktig, eftersom det kan vara ett bedrägeri.',
 'Ett vanligt råd är därför att diversifiera, alltså sprida pengarna på många olika placeringar. Diversifiering bygger på en enkel tanke: olika placeringar går sällan dåligt samtidigt. Om ett företag får problem kan andra företag gå bra. I vardagen säger man oftare att man ska sprida riskerna. Ett svenskt ordspråk säger samma sak: lägg inte alla ägg i samma korg.',
 'Alla placeringar som en person äger kallas tillsammans hennes portfölj. En bra portfölj innehåller ofta flera tillgångsslag, till exempel aktier, räntepapper och kanske lite guld. Olika tillgångsslag går ofta inte upp och ner samtidigt. Den som inte har så mycket pengar kan köpa en fond. En fond äger många olika aktier, så man får riskspridning även med en liten summa.',
 'Hur stor del av pengarna man ska ha i aktier beror på sparhorisonten, alltså hur länge man tänker spara. På kort sikt kan aktier falla mycket, och då kan det vara dumt att behöva sälja. Om man sparar till en resa nästa år passar därför ett sparkonto bättre.',
 'På lång sikt har aktier ändå oftast gett högre avkastning än sparkonton. Den som sparar till pensionen har kanske trettio år kvar och hinner vänta ut perioder när priserna faller. Därför kan en ung person ha mer i aktier än en person som snart ska gå i pension.'],
 [ch('q1', 'detail', 'Vad kan det vara om någon lovar en garanterad hög avkastning?', ['Ett bedrägeri', 'En fond', 'En portfölj', 'Ett tillgångsslag'],
     'Om någon ändå lovar en garanterad hög avkastning ska man vara försiktig, eftersom det kan vara ett bedrägeri.', '{高|たか}い{利回|りまわ}りを{保証|ほしょう}すると{言|い}われたら、{詐欺|さぎ}かもしれないので{注意|ちゅうい}が{必要|ひつよう}です。'),
  tf('q2', 'detail', 'En fond kan ge riskspridning även till den som sparar en liten summa.', True,
     'En fond äger många olika aktier, så man får riskspridning även med en liten summa.', 'ファンドはたくさんの{株|かぶ}を{持|も}っているので、{少|すこ}しのお{金|かね}でもリスクを{分散|ぶんさん}できます。'),
  ch('q3', 'usage', 'Anna har aktier, räntepapper och lite guld. Vad är aktier, räntepapper och guld?', ['Olika tillgångsslag', 'Olika sparhorisonter', 'Olika portföljer', 'Olika garantier'],
     'En bra portfölj innehåller ofta flera tillgångsslag, till exempel aktier, räntepapper och kanske lite guld.', '{株|かぶ}、{債券|さいけん}、{金|きん}は、それぞれ{違|ちが}う{資産|しさん}の{種類|しゅるい}（tillgångsslag）です。'),
  tf('q4', 'inference', 'Den som behöver pengarna om ett år bör enligt texten ha det mesta i aktier.', False,
     'Om man sparar till en resa nästa år passar därför ett sparkonto bättre.', '{来年|らいねん}の{旅行|りょこう}のために{貯|た}めるなら、{貯蓄口座|ちょちくこうざ}のほうが{向|む}いています。'),
  ch('q5', 'inference', 'Varför kan en ung person ha mer i aktier än en äldre?', ['Hon har en längre sparhorisont', 'Hon har en garanterad avkastning', 'Hon behöver ingen riskspridning', 'Aktier faller aldrig för unga'],
     'Den som sparar till pensionen har kanske trettio år kvar och hinner vänta ut perioder när priserna faller.', '{年金|ねんきん}のために{貯|た}める{人|ひと}には{何十年|なんじゅうねん}もあるので、{値段|ねだん}が{下|さ}がる{時期|じき}を{待|ま}つことができます。')])
conv = ('Ni pratar om sparande och risk.',
 ['Hur sparar man oftast i Japan: på konto, i aktier eller på något annat sätt?', 'Vad betyder ”lägg inte alla ägg i samma korg” för dig, utanför ekonomi?',
  'Vilken sparhorisont har du för dina egna pengar?', 'Skulle du lita på någon som lovade en garanterad avkastning? Varför inte?'])
fd(159, 'diversifiering', 'Diversifiering', '{分散投資|ぶんさんとうし}',
   'Lär dig förklara varför man sprider sina pengar på olika placeringar och hur tiden man tänker spara påverkar hur mycket risk man kan ta.',
   'なぜお{金|かね}をいろいろな{運用先|うんようさき}に{分|わ}けるのか、そして{貯蓄|ちょちく}する{期間|きかん}がとれるリスクの{大|おお}きさにどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'sparande'])
