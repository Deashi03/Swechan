import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.spelkonsol.1', defSv='En liten dator som man bara spelar spel på. Man kopplar den ofta till en tv.')
fix('s.ritplatta.1', defSv='En platt sak som man ritar på med en penna. Det man ritar syns på skärmen i datorn.')
fix('s.digital.2', explanation={
    'sv': 'Digital betyder att något finns som information i en dator, i stället för på papper eller som en sak. Man talar om digitala bilder, digitala böcker och digitala möten. Om en klocka betyder digital att den visar tiden med siffror.',
    'ja': '「digital」は、{紙|かみ}や{物|もの}としてではなく、コンピューターの{中|なか}の{情報|じょうほう}としてあるという{意味|いみ}です。「digitala bilder（デジタル{画像|がぞう}）」「digitala möten（オンライン{会議|かいぎ}）」のように{使|つか}います。{時計|とけい}について{言|い}うときは、{数字|すうじ}で{時刻|じこく}を{表示|ひょうじ}するという{意味|いみ}です。'})
reading = ('Ett grafikkort till Hiroshi', [
 'Hiroshi är 16 år och bor i Linköping. Han älskar datorspel. Oftast spelar han på en spelkonsol med handkontroll, men nu vill han spela på datorn i stället. Hans pappa Takeshi förstår inte varför.',
 '– Datorn är ju ny, säger Takeshi. – Ja, men den har inget bra grafikkort, svarar Hiroshi. Grafikkortet skapar alla bilder i spelet. Med ett dåligt grafikkort hackar spelet, och den tredimensionella världen ser inte bra ut.',
 'Hiroshi vill också börja med e-sport. Han spelar med sina vänner på nätet och pratar med dem samtidigt. Då behövs också en snabb uppkoppling.',
 'Takeshi är grafisk formgivare och arbetar med digitala bilder hela dagarna. Han ritar på en ritplatta och håller ibland på med videoredigering. – Mitt grafikkort är ganska bra, säger han. Hiroshi drömmer om att bli spelutvecklare. Han har redan provat VR-glasögon hos en kompis.',
 'Till slut bestämmer de sig. Hiroshi köper ett grafikkort som en kompis har använt i ett år. Det är billigare än ett nytt, och Takeshi hjälper honom att sätta in det i datorn.'],
 [ch('q1', 'detail', 'Var spelar Hiroshi oftast?', ['På en spelkonsol', 'På mobilen', 'På en dator i skolan', 'Hos en kompis'],
     'Oftast spelar han på en spelkonsol med handkontroll, men nu vill han spela på datorn i stället.', 'たいていはゲーム{機|き}とコントローラーで{遊|あそ}びます。'),
  ch('q2', 'inference', 'Varför ser spelet inte bra ut på Hiroshis dator?', ['Datorn har inget bra grafikkort.', 'Datorn är för gammal.', 'Handkontrollen är trasig.', 'Uppkopplingen är för långsam.'],
     'Med ett dåligt grafikkort hackar spelet, och den tredimensionella världen ser inte bra ut.', 'よいグラフィックボードがないので、ゲームがかくかくして、{立体|りったい}の{世界|せかい}がきれいに{見|み}えないからです。'),
  ch('q3', 'usage', 'Takeshi är grafisk formgivare. Vad gör han på jobbet?', ['Han arbetar med bilder och färger.', 'Han gör datorspel.', 'Han säljer datorer.', 'Han spelar e-sport.'],
     'Takeshi är grafisk formgivare och arbetar med digitala bilder hela dagarna.', 'タケシはグラフィックデザイナーで、{一日中|いちにちじゅう}デジタルの{画像|がぞう}を{扱|あつか}っています。'),
  tf('q4', 'detail', 'Hiroshi har provat VR-glasögon.', True,
     'Han har redan provat VR-glasögon hos en kompis.', '{友|とも}だちの{家|いえ}でVRゴーグルを{試|ため}したことがあります。'),
  tf('q5', 'inference', 'Hiroshi köper ett helt nytt grafikkort.', False,
     'Hiroshi köper ett grafikkort som en kompis har använt i ett år.', '{友|とも}だちが1{年|ねん}{使|つか}ったグラフィックボードを{買|か}うので、{新品|しんぴん}ではありません。')])
conv = ('Ni pratar om spel, bilder och film på datorn.',
 ['Spelar du datorspel? Vilka?', 'Vad tycker du om e-sport? Är det en riktig sport?',
  'Har du provat VR-glasögon? Hur kändes det?', 'Skulle du köpa en dator som någon annan redan har använt? Varför eller varför inte?'])
vd(110, 'grafikkort', 'Grafikkort', 'グラフィックボード',
   'Lär dig prata om datorspel och e-sport, om vad som gör att bilderna i ett spel ser bra ut och om yrken där man arbetar med bilder på datorn.',
   'コンピューターゲームやeスポーツについて、ゲームの{画像|がぞう}がきれいに{見|み}える{理由|りゆう}について、そしてパソコンで{画像|がぞう}を{扱|あつか}う{仕事|しごと}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'datorer', 'teknik', 'spel'],
   factSources=[('Grafikkortet räknar fram de bilder som visas på skärmen, och spel med tredimensionell grafik kräver ofta ett kraftfullt grafikkort.', 'Nationalencyklopedin, uppslaget ”grafikkort”', 'aldrig'),
                ('Många av Sveriges spelföretag och spelutvecklare finns i Stockholmsområdet.', 'Dataspelsbranschen, Spelutvecklarindex (årlig rapport)', 'årligen')])
