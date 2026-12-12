import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.datera.1', examples=[
    {'sv': 'Arkeologerna daterade skelettet till bronsåldern.', 'ja': '{考古学者|こうこがくしゃ}たちは、その{骨格|こっかく}を{青銅器時代|せいどうきじだい}のものと{判定|はんてい}しました。'},
    {'sv': 'Med moderna metoder kan man datera ben och trä.', 'ja': '{現代|げんだい}の{方法|ほうほう}で、{骨|ほね}や{木|き}の{年代|ねんだい}を{測定|そくてい}できます。'}],
    explanation={'sv': 'Att datera ett fynd betyder att bestämma när det gjordes eller hur gammalt det är. Man kan datera fynd genom jordlagren, genom att jämföra med andra fynd eller med naturvetenskapliga metoder.',
                 'ja': '{出土品|しゅつどひん}を「datera」するとは、それがいつ{作|つく}られたか、どのくらい{古|ふる}いかを{決|き}めることです。{地層|ちそう}を{使|つか}ったり、ほかの{出土品|しゅつどひん}と{比|くら}べたり、{自然科学|しぜんかがく}の{方法|ほうほう}を{使|つか}ったりします。'})
fix('s.runsten.1', defSv='En stor sten med gamla bokstäver från Norden, som man satte upp för att minnas en död person.',
    explanation={'sv': 'De flesta runstenar sattes upp för omkring 1 000 år sedan. Texten är skriven med gamla tecken från Norden. Ofta står det vem som lät göra stenen och vem den är till minne av. Sverige har fler runstenar än något annat land.',
                 'ja': 'ルーン{石碑|せきひ}の{多|おお}くは、{約|やく}1000{年前|ねんまえ}に{立|た}てられました。{文字|もじ}は、{北欧|ほくおう}の{古|ふる}い{文字|もじ}であるルーン{文字|もじ}で{書|か}かれています。{多|おお}くの{場合|ばあい}、{誰|だれ}が{石|いし}を{作|つく}らせたか、{誰|だれ}を{記念|きねん}しているかが{書|か}かれています。スウェーデンには、ほかのどの{国|くに}よりも{多|おお}くのルーン{石碑|せきひ}があります。'})
fix('s.borgmästare.1', explanation={
    'sv': 'Under medeltiden styrdes en svensk stad av borgmästare och ett råd. De bestämde över handeln och dömde i stadens domstol. I många andra länder heter den som styr en stad fortfarande borgmästare, men i Sverige finns inte längre någon borgmästare.',
    'ja': '{中世|ちゅうせい}のスウェーデンの{町|まち}は、{市長|しちょう}と{参事会|さんじかい}によって{治|おさ}められていました。{彼|かれ}らは{商売|しょうばい}について{決|き}め、{町|まち}の{裁判所|さいばんしょ}で{裁|さば}きを{行|おこな}いました。{多|おお}くの{国|くに}では{今|いま}も{町|まち}を{治|おさ}める{人|ひと}を「borgmästare（{市長|しちょう}）」と{呼|よ}びますが、スウェーデンには{今|いま}はもう「borgmästare」はいません。'})
fix('s.borgmästare.2', defSv='I många andra länder: den person som styr en stad eller kommun.')
fix('s.skrå.1', defSv='Förr: en förening för alla som hade samma hantverk i en stad, som bestämde reglerna för arbetet.',
    examples=[{'sv': 'Smederna i staden hade ett eget skrå.', 'ja': '{町|まち}の{鍛冶屋|かじや}たちには{独自|どくじ}のギルドがありました。'},
              {'sv': 'Den som inte var med i skrået fick inte arbeta i yrket.', 'ja': 'ギルドに{入|はい}っていない{人|ひと}は、その{仕事|しごと}をすることができませんでした。'}],
    explanation={'sv': 'Ett skrå var en förening för till exempel alla smeder i en stad. Skrået bestämde hur många som fick arbeta i yrket, vilka priser som gällde och hur bra arbetet skulle vara. Den som ville arbeta i yrket måste först lära sig det under många år. I Sverige försvann skråna år 1846.',
                 'ja': '「skrå」は、たとえば{町|まち}のすべての{鍛冶屋|かじや}が{入|はい}る{団体|だんたい}でした。ギルドは、その{仕事|しごと}をしてよい{人数|にんずう}、{値段|ねだん}、{仕事|しごと}の{質|しつ}を{決|き}めていました。その{仕事|しごと}をしたい{人|ひと}は、まず{何年|なんねん}もかけて{仕事|しごと}を{学|まな}ばなければなりませんでした。スウェーデンでは1846{年|ねん}にギルドが{廃止|はいし}されました。'})
fix('s.lärling.1', examples=[{'sv': 'Han började som lärling hos en smed.', 'ja': '{彼|かれ}は{鍛冶屋|かじや}の{見習|みなら}いとして{働|はたら}き{始|はじ}めました。'}])

reading = ('Spår av livet i en medeltida stad', [
 'Arkeologer gräver inte bara på platser från förhistorisk tid. De gräver också i gamla städer, ofta innan man bygger nya hus. Där kan jorden vara full av spår från medeltiden.',
 'Det vanligaste fyndet är skärvor av lerkärl och glas. En skärva är en liten bit av något som har gått sönder. Vid en gammal kyrka hittar man ofta gravar. Om ett skelett är väl bevarat, kan forskarna se hur gammal personen var och om den hade varit sjuk.',
 'Arkeologerna måste också datera fynden, alltså ta reda på hur gamla de är. Jordlagren hjälper dem. Ibland hittar man en runsten. De flesta runstenar sattes upp för omkring 1 000 år sedan, och därför kan de visa ungefär hur gammalt ett jordlager är.',
 'Från den senare delen av medeltiden finns det också skrivna texter. De berättar att staden styrdes av borgmästare och ett råd. De som hade samma hantverk, till exempel smederna, hade ett skrå som bestämde reglerna för arbetet. En ung person som ville lära sig yrket började som lärling.',
 'Med hjälp av både fynden och texterna kan forskarna rekonstruera hur staden såg ut. På ett museum kan man sedan se en modell av gatorna och husen.'],
 [ch('q1', 'detail', 'Vilket fynd är vanligast i en gammal stad, enligt texten?', ['Skärvor av lerkärl och glas', 'Skelett', 'Runstenar', 'Hela hus'],
     'Det vanligaste fyndet är skärvor av lerkärl och glas.', 'もっとも{多|おお}い{出土品|しゅつどひん}は、{土器|どき}やガラスのかけらです。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Forskarna ska … fyndet, alltså ta reda på hur gammalt det är.”', ['datera', 'rekonstruera', 'gräva', 'skydda'],
     'Arkeologerna måste också datera fynden, alltså ta reda på hur gamla de är.', '{古|ふる}さを{調|しら}べることを「datera（{年代|ねんだい}を{測定|そくてい}する）」と{言|い}います。'),
  tf('q3', 'inference', 'Ett skelett som är dåligt bevarat berättar lika mycket som ett väl bevarat skelett.', False,
     'Om ett skelett är väl bevarat, kan forskarna se hur gammal personen var och om den hade varit sjuk.', '{骨格|こっかく}がよく{保存|ほぞん}されていれば、その{人|ひと}の{年齢|ねんれい}や{病気|びょうき}があったかどうかがわかります。'),
  tf('q4', 'detail', 'Staden styrdes av borgmästare och ett råd.', True,
     'De berättar att staden styrdes av borgmästare och ett råd.', '{記録|きろく}によると、{町|まち}は{市長|しちょう}と{参事会|さんじかい}によって{治|おさ}められていました。'),
  ch('q5', 'inference', 'Varför använder forskarna både fynd och texter?', ['För att kunna rekonstruera hur staden såg ut', 'För att kunna sälja fynden', 'För att texterna är äldre än fynden', 'För att det inte finns några jordlager'],
     'Med hjälp av både fynden och texterna kan forskarna rekonstruera hur staden såg ut.', '{出土品|しゅつどひん}と{記録|きろく}の{両方|りょうほう}を{使|つか}うことで、{町|まち}の{姿|すがた}を{復元|ふくげん}できるからです。')])
conv = ('Ni pratar om vad vi kan lära oss av gamla städer.',
 ['Vilken gammal stad i ditt land skulle du vilja se rekonstruerad? Varför?', 'Vad tror du att en lärling fick göra under sin första tid?',
  'Finns det något som liknar ett skrå i dag?', 'Vad är bra med att arkeologer gräver innan man bygger nytt i en gammal stad?'])
gk(63, 'spar-av-livet-i-en-medeltida-stad', 'Spår av livet i en medeltida stad', '{中世|ちゅうせい}の{町|まち}の{暮|く}らしの{跡|あと}',
   'Lär dig hur arkeologer undersöker gamla städer, hur de tar reda på hur gamla fynden är och hur fynd och skrivna texter tillsammans visar livet i en stad på medeltiden.',
   '{考古学者|こうこがくしゃ}が{古|ふる}い{町|まち}をどのように{調|しら}べ、{出土品|しゅつどひん}の{古|ふる}さをどう{明|あき}らかにするか、そして{出土品|しゅつどひん}と{書|か}かれた{記録|きろく}が{合|あ}わさって{中世|ちゅうせい}の{町|まち}の{暮|く}らしをどう{示|しめ}すかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'arkeologi', 'medeltiden'],
   factSources=[('De flesta runstenar i Sverige restes under vikingatiden och tidig medeltid, omkring 1000-talet.', 'Riksantikvarieämbetet (raa.se), ”Runstenar”', 'aldrig'),
                ('Svenska medeltida städer styrdes enligt stadslagen av borgmästare och råd; hantverkarna var organiserade i skrån.', 'Nationalencyklopedin, ”borgmästare”, ”skrå”', 'aldrig')])
