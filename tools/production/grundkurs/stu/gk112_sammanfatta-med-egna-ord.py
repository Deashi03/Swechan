import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.med-egna-ord.1', explanation={
 'sv': 'När man säger något med egna ord visar man att man har förstått. I ett svårt samtal kan man säga vad den andra personen tänker med egna ord, för att kontrollera att man har förstått rätt.',
 'ja': '{自分|じぶん}の{言葉|ことば}で{言|い}うと、{理解|りかい}したことが{伝|つた}わります。{難|むずか}しい{話|はな}し{合|あ}いでは、{相手|あいて}の{考|かんが}えを{自分|じぶん}の{言葉|ことば}で{言|い}い{直|なお}して、{正|ただ}しく{理解|りかい}できたかを{確|たし}かめることができます。'})
fix('s.punktlista.1',
 defSv='En lista där varje sak står på en egen rad och börjar med en liten prick.',
 defJa='{一|ひと}つずつ{別|べつ}の{行|ぎょう}に{書|か}かれ、{小|ちい}さな{点|てん}で{始|はじ}まるリスト。',
 explanation={'sv': 'En punktlista är en lista där varje rad börjar med en liten prick eller ett streck. Den gör en text lätt att läsa snabbt. Man använder den ofta i listor över saker som man ska göra.',
              'ja': '「punktlista」は、{各行|かくぎょう}が{小|ちい}さな{点|てん}や{線|せん}で{始|はじ}まるリストです。{文章|ぶんしょう}をさっと{読|よ}みやすくします。やることリストによく{使|つか}います。'})
fix('s.huvudpoäng.1', examples=[
 {'sv': 'Vad är textens huvudpoäng?', 'ja': 'この{文章|ぶんしょう}の{要点|ようてん}は{何|なん}ですか。'},
 {'sv': 'Han pratade länge, men jag förstod inte huvudpoängen.', 'ja': '{彼|かれ}は{長|なが}く{話|はな}しましたが、{私|わたし}には{要点|ようてん}がわかりませんでした。'}])
fix('s.lässtrategi.1',
 examples=[{'sv': 'Att först läsa snabbt genom hela texten är en bra lässtrategi.', 'ja': 'まず{文章|ぶんしょう}{全体|ぜんたい}をざっと{読|よ}むのは、よい{読|よ}み{方|かた}の{工夫|くふう}です。'},
           {'sv': 'Vilken lässtrategi använder du när du läser en tidtabell?', 'ja': '{時刻表|じこくひょう}を{読|よ}むとき、どんな{読|よ}み{方|かた}をしますか。'}],
 explanation={'sv': 'En lässtrategi är ett medvetet sätt att läsa. Man väljer hur man läser efter vad man vill ha ut av texten: man kan läsa snabbt för att få en överblick, sökläsa för att hitta en uppgift eller närläsa för att förstå allt. Den som har flera lässtrategier kan läsa både snabbare och bättre.',
              'ja': '「lässtrategi」は、{意識|いしき}して{選|えら}ぶ{読|よ}み{方|かた}のことです。{文章|ぶんしょう}から{何|なに}を{得|え}たいかによって{読|よ}み{方|かた}を{変|か}えます。{全体|ぜんたい}をつかむために{速|はや}く{読|よ}んだり、{情報|じょうほう}を{探|さが}すために「sökläsa（{探|さが}し{読|よ}み）」をしたり、すべてを{理解|りかい}するために「närläsa（{精読|せいどく}）」をしたりします。いくつもの{読|よ}み{方|かた}を{知|し}っている{人|ひと}は、{速|はや}く、しかもよく{読|よ}めます。'})
fix('s.plagiera.1', examples=[
 {'sv': 'Han plagierade en text från nätet och fick lämna universitetet en tid.', 'ja': '{彼|かれ}はインターネットの{文章|ぶんしょう}を{盗用|とうよう}して、しばらく{大学|だいがく}に{来|こ}られなくなりました。'},
 {'sv': 'Hon anklagades för att ha plagierat en annan forskare.', 'ja': '{彼女|かのじょ}は{別|べつ}の{研究者|けんきゅうしゃ}の{研究|けんきゅう}を{盗用|とうよう}したと{非難|ひなん}されました。'}])
reading = ('Att förstå och komma ihåg en text', [
 'En lässtrategi är ett sätt att läsa som hjälper en att förstå och komma ihåg en text. Den som läser mycket på universitetet behöver flera sådana sätt. Ett av de viktigaste är att sammanfatta det man har läst.',
 'När man sammanfattar letar man först efter textens huvudpoäng, alltså det viktigaste som texten vill säga. Sedan skriver man det kort och med egna ord. Om man kan säga det med egna ord har man oftast förstått texten.',
 'Många gör sina anteckningar överskådliga, så att man snabbt ser det viktiga. En punktlista gör det lätt att läsa snabbt. En tankekarta visar ämnet i mitten och linjer till idéer som hör till det. Det är också bra att renskriva sina anteckningar efter lektionen.',
 'I en bok som man har lånat får man inte skriva. Då kan man i stället sätta en klisterlapp på sidan och skriva sina tankar där.',
 'Att skriva med egna ord är också viktigt av en annan orsak. Den som tar någon annans text och säger att den är ens egen plagierar, och det är inte tillåtet på universitetet.'],
 [ch('q1', 'detail', 'Vad är en huvudpoäng?', ['Det viktigaste som en text vill säga', 'En lista med prickar', 'En lapp på en sida', 'En bild med linjer'],
     'När man sammanfattar letar man först efter textens huvudpoäng, alltså det viktigaste som texten vill säga.', '{要点|ようてん}とは、{文章|ぶんしょう}がいちばん{伝|つた}えたいことです。'),
  tf('q2', 'detail', 'Man får skriva i en bok som man har lånat.', False,
     'I en bok som man har lånat får man inte skriva.', '{借|か}りた{本|ほん}には{書|か}きこめません。'),
  tf('q3', 'inference', 'Om man kan säga en text med egna ord har man troligen förstått den.', True,
     'Om man kan säga det med egna ord har man oftast förstått texten.', '{自分|じぶん}の{言葉|ことば}で{言|い}えれば、たいてい{理解|りかい}できています。'),
  ch('q4', 'usage', 'Vad gör man när man renskriver sina anteckningar?', ['Skriver dem en gång till, snyggt och tydligt', 'Tar bort dem', 'Sätter en klisterlapp på dem', 'Lånar dem av en vän'],
     'Det är också bra att renskriva sina anteckningar efter lektionen.', '「renskriva」は、もう{一度|いちど}きれいに{書|か}き{直|なお}すことです。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Med färger blir anteckningarna mer …”', ['överskådliga', 'tidskrävande', 'muntliga', 'valfria'],
     'Många gör sina anteckningar överskådliga, så att man snabbt ser det viktiga.', '{色|いろ}を{使|つか}うとノートが{見|み}やすく（överskådliga）なります。')])
conv = ('Ni pratar om hur man läser och sammanfattar texter.',
 ['Hur brukar du sammanfatta en lång text?', 'Gör du tankekartor eller punktlistor? När är de bra?',
  'Vilken lässtrategi använder du när du läser på svenska?', 'Varför tror du att vissa studenter plagierar?'])
gk(112, 'sammanfatta-med-egna-ord', 'Sammanfatta med egna ord', '{自分|じぶん}の{言葉|ことば}で{要約|ようやく}する',
   'Lär dig sätt att förstå och komma ihåg det du läser: hitta det viktigaste, skriva det kort på ditt eget sätt och göra anteckningarna lätta att använda.',
   '{読|よ}んだことを{理解|りかい}して{覚|おぼ}える{方法|ほうほう}を{学|まな}びます。いちばん{大切|たいせつ}なことを{見|み}つけ、{自分|じぶん}なりに{短|みじか}く{書|か}き、ノートを{使|つか}いやすくする{方法|ほうほう}がわかります。',
   'B2', reading, conv, tags=['utbildning', 'studieteknik', 'läsning'])
