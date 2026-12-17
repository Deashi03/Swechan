import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.yxa.1', defSv='Ett redskap med ett långt handtag och en tung, vass del. Man använder det när man ska ta ner träd eller dela trä.',
    examples=[{'sv': 'Med yxan tog han ner ett stort träd.', 'ja': '{彼|かれ}は{斧|おの}で{大|おお}きな{木|き}を{切|き}り{倒|たお}しました。'}])
fix('s.skaft.1', examples=[
    {'sv': 'Yxan hade ett skaft av trä.', 'ja': 'その{斧|おの}には{木|き}の{柄|え}がついていました。'},
    {'sv': 'Skaftet på yxan gick av när han slog för hårt.', 'ja': '{強|つよ}くたたきすぎて、{斧|おの}の{柄|え}が{折|お}れました。'}],
    explanation={'sv': 'Skaftet är den del av ett redskap som man håller i, till exempel på en yxa, en kniv eller en sked. På stenåldern band man fast en vass sten på ett skaft av trä. Då kunde man slå hårdare.',
                 'ja': '「skaft」は、{斧|おの}、ナイフ、スプーンなどの{道具|どうぐ}の、{手|て}で{持|も}つ{部分|ぶぶん}です。{石器時代|せっきじだい}には、{鋭|するど}い{石|いし}を{木|き}の{柄|え}にしばりつけました。そうすると、より{強|つよ}くたたくことができました。'})
fix('s.skaft.2', defSv='Den del av en hög sko som sitter runt benet.', defJa='{長|なが}い{靴|くつ}の、{足|あし}のまわりをおおう{部分|ぶぶん}。',
    examples=[{'sv': 'Skorna har höga skaft.', 'ja': 'その{靴|くつ}は{筒|つつ}が{長|なが}いです。'}])
fix('s.slipa.2', defSv='Göra något bättre, lite i taget, i uttrycket slipa på något.', defJa='{少|すこ}しずつ{直|なお}してよりよくする。')
fix('s.båge.1', defSv='Ett redskap som man skjuter pilar med, för jakt eller i krig.', defJa='{狩|か}りや{戦争|せんそう}で{矢|や}を{射|い}るための{道具|どうぐ}。')
fix('s.horn.1', examples=[{'sv': 'Av hornet gjorde de en sked.', 'ja': '{彼|かれ}らは{角|つの}でスプーンを{作|つく}りました。'}])

reading = ('Redskap av sten, ben och horn', [
 'Ett redskap är en sak som man använder när man gör ett arbete. På stenåldern gjorde människorna sina redskap av sten, ben, horn och trä. Många av dem har man hittat i marken, och de visar hur människorna levde.',
 'Den viktigaste stenen var flinta. Flinta är mycket hård, och när den går sönder får bitarna vassa kanter. Av bitarna kunde man göra knivar och pilspetsar. I Skåne fanns det mycket flinta.',
 'För att jaga använde man pil och båge. En pilspets av flinta satt längst fram på pilen. Med en båge kunde jägaren träffa ett djur som stod långt bort.',
 'Under den senare delen av stenåldern började man slipa yxor av sten. Man drog stenen mot en annan, hård sten tills den blev slät och vass. Yxan satt på ett skaft av trä. Med den kunde bönderna ta ner träd och röja mark för nya åkrar.',
 'Av ben och horn gjorde man andra redskap. För att fiska använde man till exempel harpuner. En harpun är ett slags spjut med en spets som sitter fast i fisken när man har träffat den.'],
 [ch('q1', 'detail', 'Var fanns det mycket flinta, enligt texten?', ['I Skåne', 'I Mellanöstern', 'På Grönland', 'I Japan'],
     'I Skåne fanns det mycket flinta.', 'スコーネにはフリントがたくさんありました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Yxan satt på ett … av trä.”', ['skaft', 'horn', 'flinta', 'pil'],
     'Yxan satt på ett skaft av trä.', '{道具|どうぐ}の、{手|て}で{持|も}つ{長|なが}い{部分|ぶぶん}は「skaft（{柄|え}）」です。'),
  tf('q3', 'detail', 'Pilspetsen satt längst bak på pilen.', False,
     'En pilspets av flinta satt längst fram på pilen.', 'フリントの{矢尻|やじり}は{矢|や}のいちばん{前|まえ}についていました。'),
  ch('q4', 'inference', 'Varför var flinta bra för att göra knivar?', ['Bitarna fick vassa kanter', 'Den var mjuk och lätt', 'Den fanns i varje skog', 'Den kunde brinna länge'],
     'Flinta är mycket hård, och när den går sönder får bitarna vassa kanter.', 'フリントはとても{硬|かた}く、{割|わ}れると{破片|はへん}に{鋭|するど}い{角|かど}ができるからです。'),
  tf('q5', 'inference', 'En yxa som man hade slipat var både slät och vass.', True,
     'Man drog stenen mot en annan, hård sten tills den blev slät och vass.', '{石|いし}をほかの{硬|かた}い{石|いし}にこすりつけて、なめらかで{鋭|するど}くなるまで{研|と}ぎました。')])
conv = ('Ni pratar om redskap, förr och i dag.',
 ['Vilket redskap från stenåldern tror du var viktigast? Varför?', 'Vilka redskap använder du varje dag?',
  'Har du sett redskap från stenåldern på ett museum? Vad tänkte du?', 'Vad skulle du behöva lära dig om du måste leva utan moderna redskap?'])
gk(32, 'redskap-av-sten-ben-och-horn', 'Redskap av sten, ben och horn', '{石|いし}・{骨|ほね}・{角|つの}の{道具|どうぐ}',
   'Lär dig vilka redskap människorna gjorde på stenåldern, vilka material de använde och vad redskapen användes till.',
   '{石器時代|せっきじだい}の{人々|ひとびと}がどんな{道具|どうぐ}を{作|つく}り、どんな{材料|ざいりょう}を{使|つか}い、それらの{道具|どうぐ}を{何|なに}に{使|つか}ったかを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'förhistoria', 'stenåldern'],
   factSources=[('Flinta finns naturligt i Skåne och var stenålderns viktigaste material för knivar och pilspetsar i Sydskandinavien.', 'Statens historiska museer (historiska.se), ”Stenåldern”', 'aldrig'),
                ('Under yngre stenåldern (bondestenåldern) slipade man yxor av flinta och bergarter; harpuner gjordes av ben och horn.', 'Nationalencyklopedin, ”stenåldern”', 'aldrig')])
