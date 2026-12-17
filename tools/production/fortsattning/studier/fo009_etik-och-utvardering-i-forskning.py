import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.djurförsök.1',
    defSv='Ett experiment där man använder djur, till exempel för att pröva en ny medicin.',
    defJa='{新|あたら}しい{薬|くすり}を{試|ため}すなど、{動物|どうぶつ}を{使|つか}う{実験|じっけん}。',
    examples=[{'sv': 'Många vill att forskare ska göra färre djurförsök.', 'ja': '{多|おお}くの{人|ひと}は、{研究者|けんきゅうしゃ}が{動物実験|どうぶつじっけん}を{減|へ}らすことを{望|のぞ}んでいます。'},
              {'sv': 'Medicinen hade prövats i djurförsök innan den testades på människor.', 'ja': 'その{薬|くすり}は、{人|ひと}で{試|ため}される{前|まえ}に{動物実験|どうぶつじっけん}で{確|たし}かめられていました。'}],
    explanation={'sv': 'Djurförsök används för att se om en ny medicin är säker innan man prövar den på människor. I Sverige måste varje djurförsök först godkännas av en särskild grupp som granskar om försöket är etiskt riktigt. Forskare ska försöka använda så få djur som möjligt och låta dem lida så lite som möjligt.',
                 'ja': '{動物実験|どうぶつじっけん}は、{新|あたら}しい{薬|くすり}を{人|ひと}で{試|ため}す{前|まえ}に、{安全|あんぜん}かどうかを{確|たし}かめるために{行|おこな}われます。スウェーデンでは、すべての{動物実験|どうぶつじっけん}が、{倫理的|りんりてき}に{正|ただ}しいかどうかを{審査|しんさ}する{特別|とくべつ}な{委員会|いいんかい}の{承認|しょうにん}を{先|さき}に{受|う}けなければなりません。{研究者|けんきゅうしゃ}は、できるだけ{少|すく}ない{動物|どうぶつ}を{使|つか}い、できるだけ{苦|くる}しませないようにしなければなりません。'})
reading = ('Etik och utvärdering i ett forskningsprojekt', [
 'Ett forskningsprojekt börjar inte när forskaren samlar in sina data. Först måste projektet granskas, så att det är etiskt riktigt. Om forskarna vill göra djurförsök, till exempel för att pröva en ny medicin, måste de visa att det inte går att svara på frågan på något annat sätt. De ska också använda så få djur som möjligt.',
 'Extra noga är man när forskningen gäller sårbara grupper, som barn eller personer som är mycket sjuka. De kan ha svårt att säga nej eller att förstå vad det innebär att vara med. Urvalet av deltagare ska också vara rättvist. Det får inte vara så att vissa grupper alltid får bära riskerna, medan andra får glädje av resultaten.',
 'Ett projekt med många forskare är ofta en utmaning. Alla måste komma överens om vem som gör vad och när arbetet ska vara klart. Därför brukar gruppen stämma av varje vecka. Då berättar var och en hur det går, och man kan ändra planen i tid.',
 'När projektet är slut ska man utvärdera det. I en utvärdering tittar man tillbaka på vad som fungerade och vad som inte gjorde det. Ofta börjar man med en självskattning, där varje forskare själv bedömer sitt arbete. Sedan jämför man med vad andra har sett.',
 'Det sista steget är att följa upp. Efter några månader kontrollerar gruppen om de nya idéerna har gett resultat. Om ingen följer upp, blir en utvärdering lätt bara ett papper i en låda.'],
 [ch('q1', 'detail', 'Vad måste forskarna visa om de vill göra djurförsök?', ['Att frågan inte går att svara på något annat sätt', 'Att djuren är friska', 'Att försöket inte kostar mycket', 'Att barn får vara med'],
     'Om forskarna vill göra djurförsök, till exempel för att pröva en ny medicin, måste de visa att det inte går att svara på frågan på något annat sätt.', '{動物実験|どうぶつじっけん}をしたいなら、ほかの{方法|ほうほう}では{問|と}いに{答|こた}えられないことを{示|しめ}さなければなりません。'),
  tf('q2', 'detail', 'Gruppen stämmer av en gång i månaden.', False,
     'Därför brukar gruppen stämma av varje vecka.', 'グループは{月|つき}に{一度|いちど}ではなく、{毎週|まいしゅう}{確認|かくにん}し{合|あ}います。'),
  ch('q3', 'usage', 'Vilket ord passar? När varje forskare själv bedömer sitt arbete gör hon …', ['en självskattning', 'ett djurförsök', 'en utmaning', 'ett urval'],
     'Ofta börjar man med en självskattning, där varje forskare själv bedömer sitt arbete.', '{研究者|けんきゅうしゃ}が{自分|じぶん}で{自分|じぶん}の{仕事|しごと}を{評価|ひょうか}することを「självskattning（{自己評価|じこひょうか}）」と{言|い}います。'),
  tf('q4', 'inference', 'Enligt texten är det rättvist om samma grupper alltid får ta riskerna.', False,
     'Det får inte vara så att vissa grupper alltid får bära riskerna, medan andra får glädje av resultaten.', 'いつも{同|おな}じグループだけが{危険|きけん}を{負|お}い、ほかのグループが{利益|りえき}を{得|え}るのは{公平|こうへい}ではありません。'),
  ch('q5', 'inference', 'Vad händer om ingen följer upp en utvärdering?', ['Den blir lätt bara ett papper i en låda', 'Projektet blir dyrare', 'Forskarna kommer inte överens', 'Det blir fler djurförsök'],
     'Om ingen följer upp, blir en utvärdering lätt bara ett papper i en låda.', '{誰|だれ}も{後|あと}で{確認|かくにん}しなければ、{評価|ひょうか}はただ{引|ひ}き{出|だ}しの{中|なか}の{紙|かみ}になってしまいがちです。')])
conv = ('Ni diskuterar regler för forskning och hur man utvärderar ett arbete.',
 ['Tycker du att djurförsök kan vara rätt i vissa fall? När i så fall?', 'Vilka grupper är sårbara i forskning, tycker du?',
  'Har du gjort en självskattning någon gång? Var den lätt eller svår?', 'Hur brukar ni stämma av i en grupp på jobbet eller i skolan?'])
fo(9, 'etik-och-utvardering-i-forskning', 'Etik och utvärdering i forskning', '{研究|けんきゅう}の{倫理|りんり}と{評価|ひょうか}',
   'Lär dig förstå vilka etiska regler som gäller i forskning och hur en forskargrupp planerar, utvärderar och följer upp sitt arbete.',
   '{研究|けんきゅう}にどんな{倫理|りんり}の{決|き}まりがあるか、そして{研究|けんきゅう}グループがどのように{仕事|しごと}を{計画|けいかく}し、{評価|ひょうか}し、{後|あと}で{確認|かくにん}するかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['studier', 'forskning'])
