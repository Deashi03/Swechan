import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.grannehörande.1', examples=[
    {'sv': 'Under grannehörandet sa två grannar att de inte ville ha bygget.', 'ja': '{近隣住民|きんりんじゅうみん}への{意見聴取|いけんちょうしゅ}で、{二人|ふたり}の{隣人|りんじん}がその{建築|けんちく}に{反対|はんたい}だと{言|い}いました。'},
    {'sv': 'Kommunen skickade ut ritningarna på grannehörande.', 'ja': '{市|し}は{近隣住民|きんりんじゅうみん}に{意見|いけん}を{聞|き}くため、{図面|ずめん}を{送|おく}りました。'}])
fix('s.strandskydd.1', examples=[
    {'sv': 'Stugan ligger för nära sjön, så strandskyddet gäller.', 'ja': '{小屋|こや}が{湖|みずうみ}に{近|ちか}すぎるので、{水辺|みずべ}の{保護規制|ほごきせい}が{適用|てきよう}されます。'},
    {'sv': 'De fick ett undantag från strandskyddet för att bygga en brygga.', 'ja': '{彼|かれ}らは{桟橋|さんばし}を{作|つく}るために、{水辺|みずべ}の{保護規制|ほごきせい}の{例外|れいがい}を{認|みと}められました。'}],
    explanation={'sv': 'Strandskyddet finns för att alla ska kunna komma ner till vattnet och för att djur och växter vid stranden ska skyddas. Därför får man i allmänhet inte bygga hus, staket eller bryggor nära vattnet. Ibland kan kommunen göra ett undantag från regeln.',
    'ja': '「strandskydd」は、{誰|だれ}でも{水辺|みずべ}まで{行|い}けるように、また{岸|きし}の{動物|どうぶつ}や{植物|しょくぶつ}を{守|まも}るためにあります。そのため、{水|みず}の{近|ちか}くには、ふつう{家|いえ}や{柵|さく}、{桟橋|さんばし}を{作|つく}ってはいけません。{自治体|じちたい}が{例外|れいがい}を{認|みと}めることもあります。'})
fix('s.rutnät.1', explanation={'sv': 'Ett rutnät ser ut som ett papper med rutor. Många svenska städer fick raka gator i rutnät på 1600-talet, och flera städer byggdes om på samma sätt efter stora bränder på 1800-talet. I ett rutnät är det lätt att hitta, eftersom gatorna går raka åt två håll.',
    'ja': '「rutnät」は、{方眼紙|ほうがんし}のマス{目|め}のような{形|かたち}です。スウェーデンの{多|おお}くの{町|まち}は1600{年代|ねんだい}に{碁盤|ごばん}の{目|め}のような{通|とお}りになり、1800{年代|ねんだい}には{大火事|おおかじ}の{後|あと}に{同|おな}じように{作|つく}り{直|なお}された{町|まち}もいくつかあります。{通|とお}りが{二|ふた}つの{方向|ほうこう}にまっすぐ{走|はし}っているので、{道|みち}がわかりやすいです。'})
reading = ('Från bygglov till gatunät', [
 'Att få bygglov är inte sista steget när man bygger. Om ett bygge inte riktigt följer detaljplanen blir det först ett grannehörande. Kommunen skickar ritningarna till grannarna och frågar vad de tycker, och sedan fattas beslutet.',
 'Även med bygglov får man inte börja direkt. Man måste vänta på ett startbesked. När huset är klart kontrollerar kommunen att allt är gjort rätt och ger ett slutbesked. Först då får man flytta in. Den som bygger utan lov gör ett svartbygge och kan få betala en hög avgift eller riva det som har byggts.',
 'Nära vatten gäller dessutom strandskyddet. Det gör att man i allmänhet inte får bygga närmare än 100 meter från en sjö eller ett hav, så att alla kan komma ner till vattnet.',
 'Kommunen planerar inte bara enskilda hus, utan också hur hela gatunätet ska se ut. I många gamla svenska städer går gatorna i ett rutnät, med raka gator och fyrkantiga kvarter. Där är det lätt att hitta.',
 'I ett nytt bostadsområde ser det ofta annorlunda ut. En huvudgata med butiker och bussar leder in i området, och från den går lugna bostadsgator. Många av dem slutar i en återvändsgränd. Där kör inga bilar igenom, och därför kan barnen leka i lugn och ro.'],
 [ch('q1', 'detail', 'När får man flytta in i ett nytt hus?', ['När man har fått slutbesked', 'När man har sökt bygglov', 'När grannarna har fått ritningarna', 'När man har fått startbesked'],
     'Först då får man flytta in.', '{完了検査|かんりょうけんさ}の{合格通知|ごうかくつうち}をもらってから{入居|にゅうきょ}できます。'),
  tf('q2', 'detail', 'Med bygglov får man börja bygga direkt.', False,
     'Även med bygglov får man inte börja direkt.', '{建築許可|けんちくきょか}があっても、{着工許可|ちゃっこうきょか}を{待|ま}たなければなりません。'),
  ch('q3', 'usage', 'Vad kallas något som någon har byggt utan lov?', ['Ett svartbygge', 'Ett startbesked', 'Ett grannehörande', 'Ett rutnät'],
     'Den som bygger utan lov gör ett svartbygge och kan få betala en hög avgift eller riva det som har byggts.', '{許可|きょか}なしに{建|た}てたものは「svartbygge」と{言|い}います。'),
  tf('q4', 'usage', 'En återvändsgränd är en gata där bilar kan köra igenom.', False,
     'Där kör inga bilar igenom, och därför kan barnen leka i lugn och ro.', '{行|い}き{止|ど}まりの{道|みち}なので、{車|くるま}は{通|とお}り{抜|ぬ}けられません。'),
  ch('q5', 'inference', 'Varför är det lätt att hitta i en stad med rutnät?', ['Gatorna är raka och kvarteren fyrkantiga', 'Alla gator slutar i en återvändsgränd', 'Det finns bara en huvudgata', 'Husen ligger nära vattnet'],
     'I många gamla svenska städer går gatorna i ett rutnät, med raka gator och fyrkantiga kvarter.', 'まっすぐな{通|とお}りと{四角|しかく}い{街区|がいく}なので、{道|みち}がわかりやすいのです。')])
conv = ('Du och en vän går runt i ett nytt bostadsområde och pratar om hur det är planerat.',
 ['Vill du hellre bo på en huvudgata eller på en lugn bostadsgata? Varför?', 'Vad tycker du om strandskyddet? Ska alla kunna komma ner till vattnet?',
  'Hur ser gatunätet ut i staden där du kommer ifrån?', 'Vad borde hända med den som gör ett svartbygge?'])
fo(94, 'byggregler-och-stadens-gator', 'Byggregler och stadens gator', '{建築|けんちく}の{決|き}まりと{町|まち}の{通|とお}り',
   'Lär dig följa ett bygge från lov till inflyttning och beskriva hur gatorna i en stad är planerade.',
   '{許可|きょか}から{入居|にゅうきょ}までの{建築|けんちく}の{流|なが}れを{理解|りかい}し、{町|まち}の{通|とお}りがどう{計画|けいかく}されているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kommun', 'stad'])
