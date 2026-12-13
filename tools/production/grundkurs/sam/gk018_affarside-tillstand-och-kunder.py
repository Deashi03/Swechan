import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.registrera.1', explanation={
    'sv': 'Att registrera något betyder att skriva in det hos en myndighet eller i ett system, så att det finns med där. När man startar eget registrerar man sitt företag hos Skatteverket.',
    'ja': '{登録|とうろく}するとは、{役所|やくしょ}やシステムに{記入|きにゅう}して、そこに{記録|きろく}が{残|のこ}るようにすることです。{独立|どくりつ}して{起業|きぎょう}するときは、{自分|じぶん}の{会社|かいしゃ}をスウェーデン{税務庁|ぜいむちょう}に{登録|とうろく}します。'})
fix('s.tillstånd.1', explanation={
    'sv': 'Tillstånd betyder att någon som bestämmer, till exempel en myndighet eller den som äger huset, har sagt ja till att man får göra något. Man behöver ofta tillstånd för att bygga om eller hyra ut.',
    'ja': '「tillstånd」は、{役所|やくしょ}や{家|いえ}の{持|も}ち{主|ぬし}など{決|き}める{立場|たちば}の{人|ひと}が、{何|なに}かをしてよいと{認|みと}めることです。{改築|かいちく}や{又貸|またが}しにはよく{許可|きょか}が{必要|ひつよう}です。'})
fix('s.inkomst.1', examples=[{'sv': 'För de flesta blir inkomsten lägre när de slutar arbeta.', 'ja': 'ほとんどの{人|ひと}は、{仕事|しごと}をやめると{収入|しゅうにゅう}が{少|すく}なくなります。'}],
    explanation={'sv': 'Inkomst är alla pengar som man får in, till exempel lön, hyra eller pengar som man får när man har slutat arbeta. Man talar om hög eller låg inkomst.',
                 'ja': '「inkomst」は、{給料|きゅうりょう}や{家賃|やちん}、{仕事|しごと}をやめた{後|あと}にもらうお{金|かね}など、{入|はい}ってくるお{金|かね}すべてのことです。{収入|しゅうにゅう}が{高|たか}い・{低|ひく}いと{言|い}います。'})
fix('s.målgrupp.1', explanation={
    'sv': 'Målgruppen är de människor som man vill nå med det man säljer eller berättar, till exempel unga föräldrar eller äldre människor. Man väljer målgrupp för att veta hur man ska göra reklam.',
    'ja': 'ターゲット{層|そう}とは、{売|う}るものや{伝|つた}えたいことを{届|とど}けたい{人|ひと}たちのことで、たとえば{若|わか}い{親|おや}やお{年寄|としよ}りです。どう{宣伝|せんでん}するかを{決|き}めるために、ターゲット{層|そう}を{選|えら}びます。'})

reading = ('Från idé till kunder', [
 'Allt företagande börjar med en affärsidé. En affärsidé säger vad företaget ska sälja, till vem och varför kunderna ska välja just det företaget. Daniel lagar cyklar. Hans affärsidé är att hämta cykeln hemma hos kunden, laga den och lämna tillbaka den samma dag.',
 'Daniel tänkte noga på sin målgrupp. Det är människor som använder cykeln varje dag men inte har tid att gå till en verkstad, till exempel föräldrar med små barn. Han fick gratis rådgivning av kommunen. Där lärde han sig att man ska känna sin målgrupp väl innan man börjar sälja.',
 'Sedan måste Daniel göra några saker som alla nya företagare gör. Han registrerade sitt företag hos Skatteverket och ansökte om F-skatt. Med F-skatt betalar han själv skatten för företaget. Han hyrde också en liten lokal där han kan ha verktyg och delar. Om han vill ställa cyklar på gatan utanför behöver han tillstånd.',
 'I början var inkomsten låg. Daniel hade bara några få kunder. Men de var nöjda och berättade för sina vänner. Efter ett år hade han en kundkrets på över hundra personer, och många av dem kommer tillbaka varje vår.',
 'Daniel tycker att det viktigaste är att lyssna på kunderna. När en kund inte var nöjd lagade han cykeln igen gratis. – En glad kund är den bästa reklamen, säger han.'],
 [ch('q1', 'detail', 'Vad är Daniels affärsidé?', ['Att hämta och laga cyklar hos kunderna samma dag', 'Att sälja nya cyklar', 'Att hyra ut cyklar till turister', 'Att lära barn att cykla'],
     'Hans affärsidé är att hämta cykeln hemma hos kunden, laga den och lämna tillbaka den samma dag.', 'ダニエルのビジネスアイデアは、お{客|きゃく}さんの{家|いえ}で{自転車|じてんしゃ}を{受|う}け{取|と}り、{修理|しゅうり}して、その{日|ひ}のうちに{返|かえ}すことです。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Föräldrar med små barn hör till Daniels …”', ['målgrupp', 'lokal', 'inkomst', 'F-skatt'],
     'Det är människor som använder cykeln varje dag men inte har tid att gå till en verkstad, till exempel föräldrar med små barn.', '{小|ちい}さな{子|こ}どもがいる{親|おや}は、ダニエルが{売|う}りたい{相手|あいて}、つまり「målgrupp（ターゲット{層|そう}）」です。'),
  tf('q3', 'detail', 'Med F-skatt betalar Daniel själv skatten för företaget.', True,
     'Med F-skatt betalar han själv skatten för företaget.', 'Fスキャットがあると、ダニエルは{会社|かいしゃ}の{税金|ぜいきん}を{自分|じぶん}で{払|はら}います。'),
  ch('q4', 'inference', 'Varför växte Daniels kundkrets?', ['Nöjda kunder berättade för sina vänner', 'Han gjorde mycket reklam på tv', 'Han sänkte priset', 'Kommunen skickade kunder till honom'],
     'Men de var nöjda och berättade för sina vänner.', '{満足|まんぞく}したお{客|きゃく}さんが{友|とも}だちに{話|はな}したからです。'),
  tf('q5', 'inference', 'Daniel fick mycket pengar redan från början.', False,
     'I början var inkomsten låg.', '{最初|さいしょ}は{収入|しゅうにゅう}が{少|すく}なかったです。')])
conv = ('Ni pratar om affärsidéer och om hur ett litet företag får kunder.',
 ['Har du en affärsidé? Vem skulle vara din målgrupp?', 'Varför kommer du tillbaka till en butik eller ett kafé?',
  'Vad ska ett företag göra när en kund inte är nöjd?', 'Vilka tillstånd behöver man för att öppna ett kafé, tror du?'])
gk(18, 'affarside-tillstand-och-kunder', 'Affärsidé, tillstånd och kunder', 'ビジネスアイデア、{許可|きょか}、{顧客|こきゃく}',
   'Lär dig vad som behövs när ett litet företag kommer i gång: en tydlig idé, rätt papper hos myndigheterna och kunder som kommer tillbaka.',
   '{小|ちい}さな{会社|かいしゃ}が{動|うご}き{出|だ}すときに{必要|ひつよう}なこと、つまりはっきりしたアイデア、{役所|やくしょ}での{正|ただ}しい{手続|てつづ}き、そしてまた{来|き}てくれるお{客|きゃく}さんについて{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande'],
   factSources=[('Med F-skatt betalar företaget själv sin preliminära skatt och sina avgifter.', 'Skatteverket, skatteverket.se: F-skatt', 'årligen'),
                ('För att använda offentlig plats, till exempel en gata, krävs tillstånd från Polismyndigheten.', 'Ordningslagen (1993:1617) 3 kap. 1 §', 'årligen')])
