import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.tangent.1', defSv='I matematik: en rak linje som rör vid en rund form på bara ett ställe.',
    defJa='{数学|すうがく}で、{丸|まる}い{形|かたち}に{一|ひと}つの{点|てん}だけで{接|せっ}する{直線|ちょくせん}。',
    examples=[{'sv': 'Rita en tangent till den runda formen.', 'ja': 'その{丸|まる}い{形|かたち}に{接線|せっせん}を{引|ひ}きなさい。'},
              {'sv': 'En tangent går aldrig in i formen.', 'ja': '{接線|せっせん}は{決|けっ}してその{形|かたち}の{中|なか}に{入|はい}りません。'}])
fix('s.sladdlös.1', explanation={'sv': 'En sladdlös dammsugare har ingen sladd när man använder den. Man kan gå runt med den i hela lägenheten utan att leta efter ett eluttag. Efteråt ställer man den på sin plats, där den får ny el.',
                                 'ja': 'コードレスの{掃除機|そうじき}は、{使|つか}うときにコードがありません。コンセントを{探|さが}さずに、{家|いえ}じゅう{持|も}って{歩|ある}き{回|まわ}れます。{使|つか}ったあとは{決|き}まった{場所|ばしょ}に{置|お}いて{充電|じゅうでん}します。'})
fix('s.tredimensionell.1', defSv='Som inte är platt, utan har djup, som saker i verkligheten.',
    defJa='{平|たい}らではなく、{現実|げんじつ}の{物|もの}のように{奥行|おくゆ}きがある。',
    examples=[{'sv': 'En låda är tredimensionell.', 'ja': '{箱|はこ}は{立体|りったい}です。'}],
    explanation={'sv': 'Något som är tredimensionellt är inte platt. Det är långt, brett och högt på samma gång. En låda och en boll är tredimensionella, men en bild på ett papper är platt. Man säger ofta bara 3D.',
                 'ja': '「tredimensionell（{三次元|さんじげん}の）」なものは{平|たい}らではなく、{長|なが}さと{幅|はば}と{高|たか}さを{同時|どうじ}に{持|も}っています。{箱|はこ}やボールは{立体|りったい}ですが、{紙|かみ}の{絵|え}は{平|たい}らです。よく「3D」とも{言|い}います。'})
reading = ('Ont i armen', [
 'Johan arbetar på ett kontor i Stockholm och skriver på datorn hela dagarna. Han har ett vanligt tangentbord och en gammal mus med sladd. Hans kollega Saki ritar tredimensionella bilder av hus. Hon har en sladdlös mus och en musmatta som är mjuk under handen.',
 'En dag har Johan ont i handen och armen. – Det låter som musarm, säger Saki. Du använder musen för mycket. Du borde köpa en bättre mus och lära dig några kortkommandon.',
 'Saki visar honom hur man gör. I stället för att använda musen och välja Kopiera kan han hålla in en tangent och trycka på C. Det går mycket snabbare.',
 'Sedan skriver Johan ett mejl. Han glömmer mellanslag mellan två ord, och han skriver hela den sista meningen med versaler. – Det ser ut som om du är arg, skrattar Saki.',
 'Efter jobbet köper Johan en ny, sladdlös mus. Men när han kommer hem rör sig inte muspekaren på skärmen. Han ringer support. – Är musen på? frågar kvinnan i telefonen. Under musen finns en liten knapp. Johan trycker på den, och genast rör sig muspekaren.'],
 [ch('q1', 'detail', 'Vad har Saki för mus?', ['En sladdlös mus', 'En gammal mus med sladd', 'Ingen mus alls', 'En mus utan knappar'],
     'Hon har en sladdlös mus och en musmatta som är mjuk under handen.', 'サキはコードレスのマウスと、{手|て}に{柔|やわ}らかいマウスパッドを{使|つか}っています。'),
  ch('q2', 'inference', 'Varför har Johan ont i armen, enligt Saki?', ['Han använder musen för mycket.', 'Han har burit tunga saker.', 'Han har cyklat för långt.', 'Han har sovit dåligt.'],
     'Du använder musen för mycket.', 'マウスを{使|つか}いすぎているからだと、サキは{言|い}っています。'),
  ch('q3', 'usage', 'Vilket är ett kortkommando?', ['Att hålla in en tangent och trycka på C', 'En sladdlös mus', 'Den långa tangenten längst ner', 'Ett kort mejl'],
     'I stället för att använda musen och välja Kopiera kan han hålla in en tangent och trycka på C.', 'あるキーを{押|お}したままCを{押|お}すのが、ショートカットキーです。'),
  tf('q4', 'detail', 'Johan glömmer mellanslag mellan två ord.', True,
     'Han glömmer mellanslag mellan två ord, och han skriver hela den sista meningen med versaler.', 'ヨハンは{単語|たんご}の{間|あいだ}にスペースを{入|い}れ{忘|わす}れます。'),
  tf('q5', 'detail', 'Johans nya mus fungerar direkt när han kommer hem.', False,
     'Men när han kommer hem rör sig inte muspekaren på skärmen.', '{家|いえ}に{帰|かえ}っても、{画面|がめん}のマウスポインターが{動|うご}きません。マウスの{電源|でんげん}が{入|はい}っていなかったからです。')])
conv = ('Ni pratar om hur ni skriver och arbetar vid datorn.',
 ['Använder du mest mus, tangentbord eller pekskärm?', 'Vilka kortkommandon kan du? Vilket använder du mest?',
  'Har du någon gång haft ont i armen eller handen av datorn?', 'Har du ringt support någon gång? Fick du hjälp?'])
vd(93, 'arbeta-vid-datorn', 'Arbeta vid datorn', 'パソコンで{仕事|しごと}をする',
   'Lär dig prata om hur man skriver och styr en dator med tangentbord och mus, och hur man får hjälp när något inte fungerar.',
   'キーボードとマウスでパソコンを{使|つか}う{方法|ほうほう}や、うまく{動|うご}かないときにサポートを{受|う}ける{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'datorer', 'teknik'])
