import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.diod.1', defSv='En liten del i elektriska saker som bara låter ström gå åt ett håll.',
    examples=[{'sv': 'Dioden skyddar maskinen om man sätter i batterierna fel.', 'ja': '{電池|でんち}を{逆|ぎゃく}に{入|い}れても、ダイオードが{機械|きかい}を{守|まも}ります。'},
              {'sv': 'Om man vänder dioden fel, går det ingen ström.', 'ja': 'ダイオードを{逆|ぎゃく}につなぐと、{電流|でんりゅう}は{流|なが}れません。'}],
    explanation={
    'sv': 'En diod fungerar som en gata där man bara får köra åt ett håll: åt ena hållet går strömmen igenom, åt andra hållet stoppas den. Därför används dioder i saker som ska klara att batterierna sätts i fel. En lysdiod är en särskild sorts diod som dessutom lyser när ström går igenom.',
    'ja': 'ダイオードは{電流|でんりゅう}の{一方通行|いっぽうつうこう}の{道|みち}のようなものです。{一方|いっぽう}の{向|む}きには{電流|でんりゅう}が{通|とお}り、{反対|はんたい}の{向|む}きでは{止|と}められます。そのため、{電池|でんち}を{逆|ぎゃく}に{入|い}れても{壊|こわ}れないようにした{機械|きかい}に{使|つか}われます。{発光|はっこう}ダイオード（lysdiod）は、{電流|でんりゅう}が{流|なが}れると{光|ひか}る{特別|とくべつ}なダイオードです。'})
fix('s.lysdiod.1', examples=[
    {'sv': 'Lysdioden på laddaren lyser grönt när mobilen är full.', 'ja': 'スマートフォンの{充電|じゅうでん}が{終|お}わると、{充電器|じゅうでんき}のLEDが{緑|みどり}に{光|ひか}ります。'},
    {'sv': 'Lysdioderna i ljusen på julgranen drar nästan ingen el.', 'ja': 'クリスマスツリーの{明|あ}かりのLEDは、ほとんど{電気|でんき}を{使|つか}いません。'}])
fix('s.halvledare.1', defSv='Ett material som leder el bättre än plast men sämre än metall.',
    defJa='プラスチックよりは{電気|でんき}を{通|とお}すが、{金属|きんぞく}ほどはよく{通|とお}さない{物質|ぶっしつ}。',
    explanation={
    'sv': 'Halvledare är mycket viktiga i datorer, mobiler och bilar. Man kan styra hur mycket el de leder. Därför kan de fungera som mycket små knappar som slår på och stänger av strömmen väldigt många gånger varje sekund.',
    'ja': '{半導体|はんどうたい}は、コンピューターやスマートフォン、{自動車|じどうしゃ}にとってとても{重要|じゅうよう}です。どれくらい{電気|でんき}を{通|とお}すかを{制御|せいぎょ}できるので、{一秒|いちびょう}に{非常|ひじょう}に{多|おお}くの{回数|かいすう}、{電流|でんりゅう}をオン・オフする、とても{小|ちい}さなスイッチとしてはたらきます。'})
fix('s.släppa-igenom.2', examples=[{'sv': 'Mannen vid dörren släppte igenom oss utan att titta på biljetterna.', 'ja': '{入|い}り{口|ぐち}の{男性|だんせい}は、チケットを{見|み}ないで{私|わたし}たちを{通|とお}してくれました。'}])
fix('s.likriktare.1', defSv='En del som gör om växelström till likström, till exempel när man ska ladda en mobil.',
    defJa='スマホを{充電|じゅうでん}するときなどに、{交流|こうりゅう}を{直流|ちょくりゅう}に{変|か}える{部分|ぶぶん}。',
    explanation={
    'sv': 'Uttaget i väggen ger växelström, men mobilen och datorn behöver likström. Därför sitter en likriktare mellan uttaget och mobilen: oftast fyra dioder som gör att strömmen bara går åt ett håll. Ordet är svårt, och i vardagen talar man bara om det man sätter i uttaget när man laddar mobilen. En likriktare ändrar strömmens riktning, inte hur hög spänningen är.',
    'ja': '{壁|かべ}のコンセントは{交流|こうりゅう}ですが、スマホやパソコンには{直流|ちょくりゅう}が{必要|ひつよう}です。そのためコンセントとスマホの{間|あいだ}に{整流器|せいりゅうき}があります。たいていは{四|よっ}つのダイオードで、{電流|でんりゅう}が{一方向|いちほうこう}にだけ{流|なが}れるようにします。{専門的|せんもんてき}な{言葉|ことば}で、ふだんはスマホを{充電|じゅうでん}するときにコンセントに{差|さ}すもの、としか{言|い}いません。{整流器|せいりゅうき}が{変|か}えるのは{電流|でんりゅう}の{向|む}きで、{電圧|でんあつ}の{高|たか}さではありません。'})
fix('s.likström.1', explanation={
    'sv': 'Likström går alltid åt samma håll. Elektronerna rör sig från minus till plus. Batterier ger likström. I vägguttaget finns växelström, så laddaren gör om växelströmmen till likström åt mobilen.',
    'ja': '{直流|ちょくりゅう}はいつも{同|おな}じ{方向|ほうこう}に{流|なが}れます。{電子|でんし}はマイナスからプラスへ{動|うご}きます。{電池|でんち}は{直流|ちょくりゅう}を{出|だ}します。コンセントは{交流|こうりゅう}なので、{充電器|じゅうでんき}が{交流|こうりゅう}を{直流|ちょくりゅう}に{変|か}えてスマートフォンに{送|おく}ります。'})
fix('s.LED-lampa.1', examples=[{'sv': 'Vi har bytt alla gamla lampor mot LED-lampor.', 'ja': '{古|ふる}い{電球|でんきゅう}をすべてLED{電球|でんきゅう}に{替|か}えました。'}])

reading = ('Ström åt ett håll', [
 'En diod är en liten del som bara släpper igenom ström åt ett håll. Åt det andra hållet stoppas strömmen, ungefär som på en gata där man bara får köra åt ett håll. Dioder är gjorda av en halvledare. Det är ett material som leder el bättre än plast men sämre än metall.',
 'Ett batteri ger likström, alltså ström som hela tiden går åt samma håll. I uttaget i väggen finns i stället växelström, som byter riktning många gånger varje sekund. En mobil behöver likström. Därför sitter det en likriktare i laddaren. Den består ofta av fyra dioder, som gör att strömmen bara kan gå åt ett håll.',
 'En lysdiod är en diod som lyser när ström går igenom den. En LED-lampa har flera lysdioder. Den ger lika mycket ljus som en glödlampa men använder bara en liten del av elen.',
 'I en glödlampa blir det mesta av energin värme. En lysdiod blir däremot nästan inte varm och håller många år. LED-lampan är alltså mycket mer energisnål. Därför har de flesta hem i dag bytt ut sina glödlampor.',
 'Man måste vända en lysdiod rätt för att den ska lysa. Om man vänder den fel går det ingen ström, och den förblir mörk.'],
 [ch('q1', 'detail', 'Vad är en halvledare?', ['Ett material som leder el bättre än plast men sämre än metall', 'En lampa som blir mycket varm', 'En sorts batteri', 'En sladd utan metall'],
     'Det är ett material som leder el bättre än plast men sämre än metall.', '{半導体|はんどうたい}は、プラスチックよりは{電気|でんき}を{通|とお}すが、{金属|きんぞく}ほどは{通|とお}さない{物質|ぶっしつ}です。'),
  tf('q2', 'detail', 'I uttaget i väggen finns likström.', False,
     'I uttaget i väggen finns i stället växelström, som byter riktning många gånger varje sekund.', 'コンセントに{来|き}ているのは{直流|ちょくりゅう}ではなく{交流|こうりゅう}です。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Vår nya … lampa använder bara lite el.”', ['energisnåla', 'strömförande', 'livsfarliga', 'trådlösa'],
     'LED-lampan är alltså mycket mer energisnål.', 'LED{電球|でんきゅう}は{電気|でんき}をあまり{使|つか}わない、{省|しょう}エネの{電球|でんきゅう}です。'),
  tf('q4', 'inference', 'Utan en likriktare kunde man inte ladda mobilen från uttaget i väggen.', True,
     'En mobil behöver likström. Därför sitter det en likriktare i laddaren.', 'スマホには{直流|ちょくりゅう}が{必要|ひつよう}なので、{交流|こうりゅう}を{直流|ちょくりゅう}に{変|か}える{整流器|せいりゅうき}がないと{充電|じゅうでん}できません。'),
  ch('q5', 'inference', 'Varför lyser inte en lysdiod som man har vänt fel?', ['Den släpper bara igenom ström åt ett håll', 'Den har ingen glödtråd', 'Den är för energisnål', 'Den behöver växelström'],
     'Om man vänder den fel går det ingen ström, och den förblir mörk.', 'ダイオードは{一方向|いちほうこう}にしか{電流|でんりゅう}を{通|とお}さないので、{逆|ぎゃく}につなぐと{電流|でんりゅう}が{流|なが}れず、{光|ひか}りません。')])
conv = ('Ni pratar om lampor och laddare hemma.',
 ['Har du LED-lampor eller glödlampor hemma? Märker du någon skillnad?', 'Hur många laddare har du? Vilka saker laddar du varje dag?',
  'Vad gör du för att använda mindre el hemma?', 'Vilka saker i ditt hem har små lysdioder som lyser?'])
gk(209, 'dioder', 'Dioder', 'ダイオード',
   'Lär dig förklara hur en diod styr strömmens riktning, varför en mobil behöver en laddare och varför moderna lampor använder lite el.',
   'ダイオードが{電流|でんりゅう}の{向|む}きをどう{決|き}めるか、スマホになぜ{充電器|じゅうでんき}が{必要|ひつよう}か、そして{今|いま}のランプがなぜ{電気|でんき}をあまり{使|つか}わないかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'elektronik', 'energi'])
