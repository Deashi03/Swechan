import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.begriplig.1', explanation={'sv': 'Begriplig betyder att man kan förstå något. Ordet är lite formellt, och i vardagen säger man ofta lätt att förstå. Enligt språklagen ska språket hos myndigheter vara vårdat, enkelt och begripligt. Motsatsen är obegriplig, alltså omöjlig att förstå.',
    'ja': '「begriplig」は{理解|りかい}できるという{意味|いみ}です。{少|すこ}しかたい{言葉|ことば}で、ふだんは「lätt att förstå（わかりやすい）」とよく{言|い}います。{言語法|げんごほう}（språklagen）によれば、{役所|やくしょ}の{言葉|ことば}は{丁寧|ていねい}で、{簡単|かんたん}で、わかりやすくなければなりません。{反対|はんたい}は「obegriplig（まったく{理解|りかい}できない）」です。'})
fix('s.liknelse.1', defSv='Ett sätt att förklara något genom att säga att det är som något annat, till exempel att hjärtat är som en motor.',
    defJa='「{心臓|しんぞう}はエンジンのようだ」のように、ほかのものにたとえて{何|なに}かを{説明|せつめい}する{方法|ほうほう}。')
fix('s.kamratrespons.1', defSv='Respons som elever ger varandra när de läser varandras arbeten.',
    defJa='{生徒|せいと}{同士|どうし}がお{互|たが}いの{作品|さくひん}を{読|よ}んで{伝|つた}え{合|あ}うコメント。')

reading = ('Att förklara så att alla förstår', [
 'Hur förklarar en lärare så att alla förstår? Det första rådet är att göra det abstrakta konkret. En lärare kan använda en liknelse: hjärtat är som en pump, och cellen är som en liten fabrik. Liknelsen kopplar ihop något nytt med något som eleverna redan känner till.',
 'Det andra rådet är att visa, inte bara berätta. I kemi kan läraren demonstrera ett försök, och i matte kan hon tänka högt medan hon löser ett tal. Då ser eleverna hur man tänker, inte bara vilket svar som är rätt. En förklaring blir mer begriplig när man både ser och hör.',
 'Sedan behöver läraren veta om eleverna har förstått. Då ställer hon kontrollfrågor. En sluten fråga, som ”Vad heter planeten närmast solen?”, har bara ett rätt svar och passar när man vill kontrollera fakta. En öppen fråga, som ”Varför är det kallt på vintern?”, får eleverna att tänka mer. Efter frågan ger en bra lärare betänketid, så att alla hinner tänka och inte bara de snabbaste.',
 'Till sist behöver eleverna respons på det de gör. Läraren kan skriva vad som är bra i en text och vad som kan bli bättre. Ett annat sätt är kamratrespons: två elever byter text och ger varandra råd. Man lär sig både av att få respons och av att läsa någon annans text.',
 'I en klass i Göteborg går just nu Kenji, en elev från Japan som bor hos en värdfamilj under ett år. Han säger att kamratrespons var nytt för honom. – I början var det svårt att säga vad som kunde bli bättre i en kamrats text. Nu tycker jag att det hjälper mig mest av allt.',
 ], [
 ch('q1', 'usage', 'Vilken mening är en liknelse?', ['Hjärtat är som en pump', 'Hjärtat slår snabbt', 'Hjärtat är viktigt', 'Hjärtat är stort'],
    'En lärare kan använda en liknelse: hjärtat är som en pump, och cellen är som en liten fabrik.',
    '「〜のようだ」と{別|べつ}のものにたとえる{文|ぶん}が「liknelse」です。'),
 ch('q2', 'detail', 'Varför tänker läraren högt när hon löser ett tal?', ['Så att eleverna ser hur man tänker', 'Så att hon själv kommer ihåg svaret', 'Så att det blir tyst i klassen', 'Så att eleverna slipper räkna'],
    'Då ser eleverna hur man tänker, inte bara vilket svar som är rätt.',
    '{答|こた}えだけでなく、{考|かんが}え{方|かた}を{生徒|せいと}に{見|み}せるためです。'),
 tf('q3', 'usage', 'En sluten fråga passar bäst när man vill att eleverna ska tänka och prata mycket.', False,
    'En öppen fråga, som ”Varför är det kallt på vintern?”, får eleverna att tänka mer.',
    'よく{考|かんが}えさせたいときは、{閉|と}じた{質問|しつもん}ではなく{開|ひら}いた{質問|しつもん}が{向|む}いています。'),
 tf('q4', 'inference', 'Utan betänketid är det ofta bara de snabbaste eleverna som svarar.', True,
    'Efter frågan ger en bra lärare betänketid, så att alla hinner tänka och inte bara de snabbaste.',
    '{考|かんが}える{時間|じかん}がないと、{速|はや}い{生徒|せいと}だけが{答|こた}えることになりがちです。'),
 ch('q5', 'detail', 'Vad tycker Kenji om kamratrespons nu?', ['Att det hjälper honom mest av allt', 'Att det är för svårt', 'Att det är tråkigt', 'Att bara läraren borde ge respons'],
    'Nu tycker jag att det hjälper mig mest av allt.',
    '{今|いま}では、いちばん{役|やく}に{立|た}つと{思|おも}っています。'),
 ])
conv = ('Ni pratar om bra förklaringar och respons.', ['Vilken lärare förklarade bäst när du gick i skolan? Hur gjorde hen?', 'Vilken liknelse har hjälpt dig att förstå något svårt?', 'Hur vill du helst få respons på det du gör?', 'Är det lätt eller svårt att ge en kamrat respons? Varför?'])
fo(174, 'forklara-fraga-och-ge-respons', 'Förklara, fråga och ge respons', '{説明|せつめい}・{質問|しつもん}・フィードバック',
   'Du lär dig beskriva hur en lärare gör en förklaring begriplig, vilka frågor som passar för olika syften och hur elever kan ge varandra respons.',
   '{先生|せんせい}がどのように{説明|せつめい}をわかりやすくするか、{目的|もくてき}に{合|あ}った{質問|しつもん}の{種類|しゅるい}、そして{生徒|せいと}{同士|どうし}でコメントし{合|あ}う{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['utbildning', 'pedagogik', 'återkoppling'])
