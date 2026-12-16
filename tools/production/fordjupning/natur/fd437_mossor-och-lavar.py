import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.renbete.1', explanation={'sv': 'Renbete betyder att renarna själva hittar sin mat ute i naturen. På sommaren äter de gräs och blad på fjället, men på vintern lever de mest av lavar som de hittar under snön. Därför är skogar med mycket renlav och skägglav viktiga för dem som har renar. Om lavarna försvinner blir det svårt för renarna att klara vintern.',
  'ja': '「renbete」は、トナカイが{自然|しぜん}の{中|なか}で{自分|じぶん}でえさを{見|み}つけることです。{夏|なつ}は{高原|こうげん}で{草|くさ}や{葉|は}を{食|た}べますが、{冬|ふゆ}はおもに{雪|ゆき}の{下|した}の{地衣類|ちいるい}を{食|た}べて{生|い}きています。そのため、ハナゴケやサルオガセが{多|おお}い{森|もり}は、トナカイを{飼|か}う{人|ひと}たちにとって{大切|たいせつ}です。{地衣類|ちいるい}がなくなると、トナカイが{冬|ふゆ}を{越|こ}すのが{難|むずか}しくなります。'})
reading = ('Små växter som är först på plats', [
 'På en ny sten eller efter en skogsbrand finns det ingen jord alls. Ändå kommer det snart liv. De första som växer på sådan kal mark kallas pionjärväxter. Ofta är det mossor och lavar, som kan växa direkt på sten. När de dör blir de till lite jord, och då kan andra växter komma efter.',
 'I den svenska skogen finns det många sorters mossa. Väggmossan har röda strån och bildar stora mjuka mattor. Förr satte man den mellan stockarna när man byggde hus, så att det inte skulle bli kallt inne. Husmossan får en ny våning varje år, och om man räknar våningarna kan man se hur länge den har växt. Kvastmossan har långa, smala blad som böjer sig åt samma håll, som en liten borste. Björnmossan är en av de största, och den ser ut som en mycket liten skog av granar.',
 'En lav är inte en växt utan ett samarbete mellan en svamp och en alg. Lavar brukar delas in i tre grupper efter hur de växer. En skorplav sitter så hårt fast på stenen att den ser ut som färg. En bladlav ser ut som små platta blad, och man kan lyfta kanterna lite. En busklav har många små grenar och ser ut som ett mycket litet träd.',
 'Den mest kända busklaven i norra Sverige är renlaven. Den växer i stora, ljusa mattor på torr mark i skogen och på fjället. Renlaven växer mycket långsamt, ofta bara några millimeter om året.',
 'På vintern gräver renarna i snön för att komma åt renlaven. Därför är skogar med mycket lav viktiga för renbetet. Om lavarna försvinner, till exempel när man hugger skogen, blir det svårt för renarna att klara vintern.'],
 [ch('q1', 'detail', 'Varför kan mossor och lavar vara pionjärväxter?', ['De kan växa direkt på sten', 'De behöver mycket jord', 'De växer bara i blöta sjöar', 'De har stora rötter'],
     'Ofta är det mossor och lavar, som kan växa direkt på sten.', 'コケや{地衣類|ちいるい}は{石|いし}の{上|うえ}に{直接|ちょくせつ}{生|は}えることができるからです。'),
  ch('q2', 'usage', 'Vilken mossa satte man förr mellan stockarna i husen?', ['Väggmossa', 'Husmossa', 'Kvastmossa', 'Björnmossa'],
     'Förr satte man den mellan stockarna när man byggde hus, så att det inte skulle bli kallt inne.', '{昔|むかし}は{家|いえ}の{丸太|まるた}の{間|あいだ}にタチハイゴケを{詰|つ}めました。'),
  tf('q3', 'inference', 'Man kan se ungefär hur gammal en husmossa är.', True,
     'Husmossan får en ny våning varje år, och om man räknar våningarna kan man se hur länge den har växt.', '{段|だん}を{数|かぞ}えれば、イワダレゴケが{何年|なんねん}{育|そだ}ったかがわかります。'),
  ch('q4', 'detail', 'Hur ser en skorplav ut?', ['Som färg på stenen', 'Som små platta blad', 'Som ett litet träd', 'Som en borste'],
     'En skorplav sitter så hårt fast på stenen att den ser ut som färg.', '{痂状地衣類|かじょうちいるい}は、ペンキのように{石|いし}にしっかりついています。'),
  tf('q5', 'detail', 'Renlaven växer flera centimeter om året.', False,
     'Renlaven växer mycket långsamt, ofta bara några millimeter om året.', 'ハナゴケはとてもゆっくり{育|そだ}ち、1{年|ねん}に{数|すう}ミリしか{伸|の}びません。')])
conv = ('Ni pratar om mossor och lavar i naturen.',
 ['Har du lagt märke till mossor och lavar i skogen? Hur såg de ut?', 'Varför tror du att mossa är så populär i japanska trädgårdar?',
  'Vad kan man göra för att skydda renbetet när man hugger skog?', 'Har du sett renar, i Sverige eller någon annanstans?'])
fd(437, 'mossor-och-lavar', 'Mossor och lavar', 'コケと{地衣類|ちいるい}',
   'Lär dig känna igen några vanliga mossor och lavar i den svenska skogen och förklara varför de är viktiga för ny mark och för renarna.',
   'スウェーデンの{森|もり}によくあるコケや{地衣類|ちいるい}を{見分|みわ}け、それらが{新|あたら}しい{土地|とち}やトナカイにとってなぜ{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
