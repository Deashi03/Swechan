# Etapp 11c: texterna för femordsmodulerna 29–42 (Resonera och argumentera). Format: se apply.py och texts1.py.
T = {}

T['m.pasta-och-havda'] = dict(
 title=('Påstå och hävda', '{主張|しゅちょう}と{断言|だんげん}'),
 desc=('Hur man återger vad andra säger: att påstå och hävda något, att konstatera hur det är och att framhålla och betona det som är viktigt.',
       '{他|ほか}の{人|ひと}が{言|い}ったことを{伝|つた}える{方法|ほうほう}を{学|まな}びます。{何|なに}かを{主張|しゅちょう}したり{断言|だんげん}したりすること、{事実|じじつ}を{述|の}べること、よい{点|てん}を{強調|きょうちょう}すること、そして{大切|たいせつ}なことを{取|と}り{上|あ}げて{強調|きょうちょう}することがわかります。'),
 reading=('Vem säger vad?', [
  'Klassen läser två texter om att cykla i staden. I den första texten påstår en man att cyklar är farliga. Han hävdar att alla cyklister kör för fort.',
  'I den andra texten konstaterar en kvinna att antalet olyckor har blivit mindre. Hon framhåller att cyklar är bra för luften och betonar att de är bra för hälsan.',
  'Kenji ser att mannen inte visar några siffror. – Han säger bara vad han tycker, säger Kenji. Karin nickar. – Det är viktigt att se skillnaden mellan att tycka och att veta, säger hon.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad hävdar mannen i den första texten?', ['Att alla cyklister kör för fort', 'Att cyklar är bra för luften', 'Att olyckorna har blivit färre', 'Att alla borde cykla'], 0,
   'Han hävdar att alla cyklister kör för fort.', '{男性|だんせい}は、{自転車|じてんしゃ}に{乗|の}る{人|ひと}はみんなスピードを{出|だ}しすぎると{主張|しゅちょう}しています。'),
  ('c', 'q2', 'detail', 'Vad framhåller kvinnan?', ['Att cyklar är bra för luften', 'Att cyklar är farliga', 'Att cyklar är dyra', 'Att bilar är bättre'], 0,
   'Hon framhåller att cyklar är bra för luften och betonar att de är bra för hälsan.', '{女性|じょせい}は、{自転車|じてんしゃ}は{空気|くうき}にも{健康|けんこう}にもよいと{強調|きょうちょう}しています。'),
  ('t', 'q3', 'usage', 'Kvinnan betonar att cyklar är bra för hälsan.', True,
   'Hon framhåller att cyklar är bra för luften och betonar att de är bra för hälsan.', '{女性|じょせい}は、{自転車|じてんしゃ}が{健康|けんこう}によいことを{強調|きょうちょう}しています。'),
  ('t', 'q4', 'inference', 'Karin tycker att det inte spelar någon roll om man tycker eller vet.', False,
   '– Det är viktigt att se skillnaden mellan att tycka och att veta, säger hon.', '{思|おも}うことと{知|し}っていることの{違|ちが}いを{見|み}ることが{大切|たいせつ}です。')],
 conv=('Ni läser två texter som säger olika saker.', [
  'Vad påstår folk ofta om cyklister i din stad?',
  'Hur vet man om något är ett faktum eller bara något någon hävdar?',
  'Vad vill du betona när du skriver om din stad?']))

T['m.argument-och-fakta'] = dict(
 title=('Argument och fakta', '{論拠|ろんきょ}と{事実|じじつ}'),
 desc=('Hur man bygger upp ett försvar för det man tycker: att argumentera, att ge argument och fakta, att säga vem uppgifterna kommer från och att påpeka svaga punkter.',
       '{自分|じぶん}の{考|かんが}えを{支|ささ}える{方法|ほうほう}を{学|まな}びます。{論|ろん}じること、{論拠|ろんきょ}や{事実|じじつ}を{挙|あ}げること、{情報|じょうほう}が{誰|だれ}からのものかを{言|い}うこと、そして{弱|よわ}い{点|てん}を{指摘|してき}することがわかります。'),
 reading=('Ska skolan börja senare?', [
  'Sara ska argumentera för att skolan ska börja klockan nio i stället för åtta. Hon behöver goda argument.',
  'Hennes första argument är ett faktum: unga somnar sent och behöver sova länge. Enligt en läkare som hon har läst om lär sig unga mer när de har sovit länge. Det gäller hälsan, inte bara skolan.',
  'Ali är inte säker. Han påpekar att skolan då slutar senare. Sara säger att det är ett bra motargument och att hon ska svara på det i texten.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad vill Sara att skolan ska göra?', ['Börja klockan nio', 'Börja klockan sju', 'Sluta tidigare', 'Ha längre lov'], 0,
   'Sara ska argumentera för att skolan ska börja klockan nio i stället för åtta.', 'サラは、{学校|がっこう}を8{時|じ}ではなく9{時|じ}に{始|はじ}めるべきだと{論|ろん}じます。'),
  ('c', 'q2', 'usage', 'Vad är Saras första argument?', ['Att unga somnar sent och behöver sova länge', 'Att lärarna vill sova längre', 'Att bussarna går sent', 'Att det är mörkt på morgonen'], 0,
   'Hennes första argument är ett faktum: unga somnar sent och behöver sova länge.', '{若|わか}い{人|ひと}は{寝|ね}るのが{遅|おそ}く、たくさんの{睡眠|すいみん}が{必要|ひつよう}だという{事実|じじつ}です。'),
  ('t', 'q3', 'detail', 'Uppgiften om att unga lär sig mer kommer från en läkare.', True,
   'Enligt en läkare som hon har läst om lär sig unga mer när de har sovit länge.', 'その{情報|じょうほう}は、サラが{読|よ}んだ{医者|いしゃ}の{話|はなし}によるものです。'),
  ('t', 'q4', 'inference', 'Ali håller med Sara direkt.', False,
   'Ali är inte säker.', 'アリは{確信|かくしん}が{持|も}てません。')],
 conv=('Ni ska argumentera för eller emot en idé.', [
  'Vilket är ditt bästa argument för att skolan ska börja senare?',
  'Vilka fakta behöver du för att argumentera bra?',
  'Hur påpekar man ett fel på ett snällt sätt?']))

T['m.belagg-och-kallor'] = dict(
 title=('Belägg och källor', '{根拠|こんきょ}と{情報源|じょうほうげん}'),
 desc=('Du lär dig visa var kunskapen i en text kommer ifrån och avgöra om du kan lita på den, så att andra kan kontrollera det du skriver.',
       '{知識|ちしき}がどこから{来|き}ているかを{示|しめ}す{方法|ほうほう}を{学|まな}びます。{情報源|じょうほうげん}と{著者|ちょしゃ}を{示|しめ}すこと、{情報源|じょうほうげん}が{信頼|しんらい}できるかを{判断|はんだん}すること、そして{根拠|こんきょ}と{参考文献|さんこうぶんけん}を{挙|あ}げることがわかります。'),
 reading=('Var kommer siffran ifrån?', [
  'Kenji har skrivit att 80 procent av alla svenskar dricker kaffe varje dag. Karin frågar vad källan är. Kenji har läst det på en sida på nätet, men han vet inte vem som är författaren.',
  '– Då vet vi inte om uppgiften är tillförlitlig, säger Karin. Du behöver belägg. Kenji letar igen och hittar en bok av en forskare som har frågat tusen svenskar.',
  'Nu kan han skriva en referens till boken längst ner i texten. Den som läser kan se var siffran kommer ifrån.']),
 questions=[
  ('c', 'q1', 'detail', 'Var hade Kenji läst siffran först?', ['På en sida på nätet', 'I en bok', 'I tidningen', 'I ett mejl'], 0,
   'Kenji har läst det på en sida på nätet, men han vet inte vem som är författaren.', 'ケンジはそれをネットのページで{読|よ}みました。'),
  ('c', 'q2', 'detail', 'Vad hittar Kenji sedan?', ['En bok av en forskare', 'En film', 'En ny sida på nätet', 'Ett brev'], 0,
   'Kenji letar igen och hittar en bok av en forskare som har frågat tusen svenskar.', '{研究者|けんきゅうしゃ}が{書|か}いた{本|ほん}を{見|み}つけます。'),
  ('t', 'q3', 'usage', 'Karin vet inte om uppgiften från nätet är tillförlitlig.', True,
   '– Då vet vi inte om uppgiften är tillförlitlig, säger Karin.', 'その{情報|じょうほう}が{信頼|しんらい}できるかどうかはわかりません。'),
  ('t', 'q4', 'inference', 'Referensen står i början av texten.', False,
   'Nu kan han skriva en referens till boken längst ner i texten.', '{参考文献|さんこうぶんけん}は{文章|ぶんしょう}のいちばん{下|した}に{書|か}きます。')],
 conv=('Ni pratar om var man hittar information.', [
  'Vilka källor använder du när du vill veta något?',
  'Hur vet du om en sida på nätet är tillförlitlig?',
  'Varför är det viktigt att veta vem som är författaren?']))

T['m.citera-och-hanvisa'] = dict(
 title=('Citera och hänvisa', '{引用|いんよう}と{参照|さんしょう}'),
 desc=('Hur man använder andras ord i en egen text: att citera exakt, att hänvisa till var man har läst något, att ange sidan och att säga vad som framgår av en text.',
       '{他|ほか}の{人|ひと}の{言葉|ことば}を{自分|じぶん}の{文章|ぶんしょう}で{使|つか}う{方法|ほうほう}を{学|まな}びます。{正確|せいかく}に{引用|いんよう}すること、どこで{読|よ}んだかを{示|しめ}すこと、ページを{書|か}くこと、そして{文章|ぶんしょう}から{何|なに}がわかるかを{言|い}うことがわかります。'),
 reading=('Ett citat i texten', [
  'Kenji vill citera forskaren i sin text. Han skriver av en mening ur boken med exakt samma ord. Karin visar hur ett citat ska se ut.',
  '– Du måste ange vem som skrev det, vilket år och vilken sida, säger hon. Sedan kan du hänvisa till boken i listan längst ner.',
  'Kenji läser boken en gång till. Där framgår det att de flesta svenskar dricker två eller tre koppar om dagen. Han lägger till det i texten. Nu har den både ett citat och en tydlig referens till boken.']),
 questions=[
  ('c', 'q1', 'detail', 'Vem vill Kenji citera?', ['Forskaren', 'Karin', 'Sara', 'Ali'], 0,
   'Kenji vill citera forskaren i sin text.', 'ケンジは{研究者|けんきゅうしゃ}の{言葉|ことば}を{引用|いんよう}したいと{思|おも}っています。'),
  ('c', 'q2', 'usage', 'Vad måste Kenji ange, enligt Karin?', ['Vem som skrev det, vilket år och vilken sida', 'Bara bokens färg', 'Hur lång boken är', 'Var han köpte boken'], 0,
   '– Du måste ange vem som skrev det, vilket år och vilken sida, säger hon.', 'だれが{書|か}いたか、{何年|なんねん}か、{何|なん}ページかを{書|か}かなければなりません。'),
  ('t', 'q3', 'usage', 'Ett citat har exakt samma ord som originalet.', True,
   'Han skriver av en mening ur boken med exakt samma ord.', '{引用|いんよう}では{本|ほん}とまったく{同|おな}じ{言葉|ことば}を{使|つか}います。'),
  ('t', 'q4', 'detail', 'Enligt boken dricker de flesta svenskar tio koppar kaffe om dagen.', False,
   'Där framgår det att de flesta svenskar dricker två eller tre koppar om dagen.', 'ほとんどのスウェーデン{人|じん}は{一日|いちにち}に2、3{杯|ばい}{飲|の}みます。')],
 conv=('Ni skriver en text där ni använder andras ord.', [
  'När är det bra att citera någon?',
  'Hur hänvisar man till en bok i en text?',
  'Vad brukar framgå av en text som du läser till kursen?']))

T['m.ifragasatta-och-nyansera'] = dict(
 title=('Ifrågasätta', '{問|と}い{直|なお}す'),
 desc=('Hur man ser kritiskt på det man läser: att ifrågasätta ett påstående, att förhålla sig till en text och att säga att något bara delvis stämmer.',
       '{読|よ}んだものを{批判的|ひはんてき}に{見|み}る{方法|ほうほう}を{学|まな}びます。{主張|しゅちょう}に{疑問|ぎもん}を{投|な}げかけること、{文章|ぶんしょう}にどう{向|む}き{合|あ}うかを{示|しめ}すこと、そしてそれが{部分的|ぶぶんてき}にしか{当|あ}てはまらないと{言|い}うことがわかります。'),
 reading=('Papper eller dator?', [
  'Klassen läser en artikel. Där står det att man lär sig mer när man skriver för hand än på datorn. Karin vill att de ska vara kritiska.',
  '– Hur ska man förhålla sig till en sådan text? frågar hon. Ali ifrågasätter den direkt. Han skriver alltid på datorn och tycker att han lär sig bra.',
  'Sara tänker längre. – Artikeln har visserligen rätt i en sak, säger hon. När jag skriver för hand kommer jag ihåg mer. Men den stämmer bara delvis. Den säger ingenting om dem som skriver bättre på datorn.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad står det i artikeln?', ['Att man lär sig mer när man skriver för hand', 'Att datorer är bäst', 'Att man inte ska skriva', 'Att alla skriver för lite'], 0,
   'Där står det att man lär sig mer när man skriver för hand än på datorn.', 'コンピューターより{手|て}で{書|か}くほうがよく{学|まな}べると{書|か}いてあります。'),
  ('c', 'q2', 'detail', 'Vem ifrågasätter texten direkt?', ['Ali', 'Sara', 'Kenji', 'Karin'], 0,
   'Ali ifrågasätter den direkt.', 'アリがすぐに{疑問|ぎもん}を{投|な}げかけます。'),
  ('t', 'q3', 'usage', 'Sara tycker att artikeln helt stämmer.', False,
   'Men den stämmer bara delvis.', 'サラは、その{記事|きじ}は{部分的|ぶぶんてき}にしか{当|あ}てはまらないと{思|おも}っています。'),
  ('t', 'q4', 'inference', 'Sara kommer ihåg mer när hon skriver för hand.', True,
   'När jag skriver för hand kommer jag ihåg mer.', 'サラは{手|て}で{書|か}くともっとよく{覚|おぼ}えています。')],
 conv=('Ni läser en text som påstår något om att studera.', [
  'Skriver du helst för hand eller på datorn? Varför?',
  'Hur kan man vara kritisk när man läser en artikel?',
  'Har du läst något som bara delvis stämmer?']))

T['m.nyansera-ett-resonemang'] = dict(
 title=('Nyansera', '{一面的|いちめんてき}にしない'),
 desc=('Hur man visar att en sak har flera sidor: att nyansera ett påstående, att visa en annan sida samtidigt, att säga emot med dock och emellertid och att ta hänsyn till fler än sig själv.',
       '{物事|ものごと}にはいくつかの{面|めん}があることを{示|しめ}す{方法|ほうほう}を{学|まな}びます。{主張|しゅちょう}を{一面的|いちめんてき}にしないこと、{同時|どうじ}に{別|べつ}の{面|めん}を{示|しめ}すこと、「dock」や「emellertid」で{反対|はんたい}のことを{言|い}うこと、そして{自分|じぶん}{以外|いがい}の{人|ひと}のことも{考|かんが}えることがわかります。'),
 reading=('Två sidor av saken', [
  'Sara ska skriva ett kort svar på artikeln. Hon vill nyansera den. Hon börjar med att skriva att handen är bra för minnet.',
  'Samtidigt vill hon visa den andra sidan. På datorn går det fortare, och det är lättare att ändra i texten. Det är dock svårare att låta bli att titta på nätet när man skriver på datorn.',
  'Hon skriver också att man måste ta hänsyn till människor som har svårt att skriva för hand. Emellertid tycker hon att alla borde testa båda sätten. Karin tycker att svaret är klokt.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad vill Sara göra med artikeln?', ['Nyansera den', 'Skriva om den helt', 'Läsa den högt', 'Skicka den till en vän'], 0,
   'Hon vill nyansera den.', 'サラはその{記事|きじ}を{一面的|いちめんてき}でなくしたいと{思|おも}っています。'),
  ('c', 'q2', 'detail', 'Vad är bra med datorn, enligt Sara?', ['Det går fortare och är lättare att ändra', 'Man kommer ihåg mer', 'Den är billig', 'Man tittar inte på nätet'], 0,
   'På datorn går det fortare, och det är lättare att ändra i texten.', 'コンピューターのほうが{速|はや}く、{文章|ぶんしょう}も{直|なお}しやすいです。'),
  ('t', 'q3', 'usage', 'Sara tänker på människor som har svårt att skriva för hand.', True,
   'Hon skriver också att man måste ta hänsyn till människor som har svårt att skriva för hand.', '{手|て}で{書|か}くのが{難|むずか}しい{人|ひと}のことも{考|かんが}えなければなりません。'),
  ('t', 'q4', 'inference', 'Sara tycker att man bara ska använda datorn.', False,
   'Emellertid tycker hon att alla borde testa båda sätten.', 'でもサラは、みんなが{両方|りょうほう}のやり{方|かた}を{試|ため}すべきだと{思|おも}っています。')],
 conv=('Ni skriver ett svar på en artikel.', [
  'Hur kan man nyansera ett påstående som är för enkelt?',
  'Vad är bra och vad är samtidigt dåligt med att studera på datorn?',
  'Vem måste man ta hänsyn till när man bestämmer regler i en klass?']))

T['m.syfte-och-metod'] = dict(
 title=('Syfte och metod', '{目的|もくてき}と{方法|ほうほう}'),
 desc=('Hur man berättar vad en studie vill ta reda på och hur: att formulera ett syfte, att säga vad något syftar till och att välja en metod för en undersökning.',
       '{研究|けんきゅう}が{何|なに}を{明|あき}らかにしたいのか、どのように{行|おこな}うのかを{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。{目的|もくてき}を{述|の}べること、{何|なに}を{目指|めざ}しているかを{言|い}うこと、そして{調査|ちょうさ}の{方法|ほうほう}を{選|えら}ぶことがわかります。'),
 reading=('Vad vill vi veta?', [
  'I kursen ska alla göra en liten studie två och två. Kenji och Sara vill veta hur studenter från andra länder lär sig svenska utanför lektionerna.',
  '– Vad är syftet med er studie? frågar Karin. – Studien syftar till att förstå vad som hjälper mest, svarar Sara.',
  'Sedan måste de välja metod. De bestämmer sig för att göra en undersökning på nätet. Den ska ha tio frågor, och den ska gå till alla studenter på kursen. Karin tycker att planen är bra.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad vill Kenji och Sara ta reda på?', ['Hur studenter från andra länder lär sig svenska utanför lektionerna', 'Hur många studenter som bor i Uppsala', 'Vilka böcker studenterna läser', 'Varför svenska är svårt'], 0,
   'Kenji och Sara vill veta hur studenter från andra länder lär sig svenska utanför lektionerna.', '{留学生|りゅうがくせい}が{授業|じゅぎょう}の{外|そと}でどのようにスウェーデン{語|ご}を{学|まな}ぶかを{知|し}りたいと{思|おも}っています。'),
  ('c', 'q2', 'usage', 'Vad syftar studien till?', ['Att förstå vad som hjälper mest', 'Att skriva en bok', 'Att få mer pengar', 'Att träffa nya vänner'], 0,
   '– Studien syftar till att förstå vad som hjälper mest, svarar Sara.', '{何|なに}がいちばん{役|やく}に{立|た}つかを{理解|りかい}することを{目指|めざ}しています。'),
  ('t', 'q3', 'detail', 'Undersökningen på nätet ska ha tio frågor.', True,
   'Den ska ha tio frågor, och den ska gå till alla studenter på kursen.', 'ネットの{調査|ちょうさ}には{質問|しつもん}が10{個|こ}あります。'),
  ('t', 'q4', 'inference', 'Karin tycker inte om planen.', False,
   'Karin tycker att planen är bra.', 'カリンはその{計画|けいかく}がいいと{思|おも}っています。')],
 conv=('Ni planerar en liten studie om något i er vardag.', [
  'Vad skulle du vilja undersöka, och vad är syftet?',
  'Vilken metod skulle du välja?',
  'Vilka frågor skulle du ställa i en undersökning?']))

T['m.kvantitativ-och-kvalitativ'] = dict(
 title=('Kvantitativ och kvalitativ', '{量的|りょうてき}と{質的|しつてき}'),
 desc=('Hur man beskriver hur en studie görs: att skilja mellan att räkna och att lyssna på djupet, att genomföra det man har planerat och att beskriva sitt arbete steg för steg.',
       '{研究|けんきゅう}をどのように{行|おこな}うかを{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。{数|かず}を{数|かぞ}える{方法|ほうほう}と{深|ふか}く{話|はなし}を{聞|き}く{方法|ほうほう}を{区別|くべつ}すること、{計画|けいかく}したことを{実行|じっこう}すること、そして{作業|さぎょう}を{一歩|いっぽ}ずつ{説明|せつめい}することがわかります。'),
 reading=('Siffror och samtal', [
  'Karin förklarar skillnaden mellan två sorters metoder. En kvantitativ metod bygger på siffror: man ställer samma frågor till många personer och räknar svaren. En kvalitativ metod går mer på djupet: man pratar länge med några få.',
  'Kenji och Sara väljer båda. Först får de svar från över hundra studenter på nätet. Sedan genomför de fem långa samtal med studenter från olika länder.',
  'Karin vill att de beskriver sitt tillvägagångssätt noga. – Det blir en empirisk studie, säger hon. Ni bygger på det ni själva ser och hör.']),
 questions=[
  ('c', 'q1', 'usage', 'Vad gör man i en kvalitativ metod?', ['Man pratar länge med några få personer', 'Man räknar svaren från många personer', 'Man läser bara böcker', 'Man gör ett prov'], 0,
   'En kvalitativ metod går mer på djupet: man pratar länge med några få.', '{少数|しょうすう}の{人|ひと}と{長|なが}く{話|はな}します。'),
  ('c', 'q2', 'detail', 'Hur många samtal genomför Kenji och Sara?', ['Fem', 'Tio', 'Två', 'Över hundra'], 0,
   'Sedan genomför de fem långa samtal med studenter från olika länder.', '{長|なが}い{会話|かいわ}を{五|いつ}つ{行|おこな}います。'),
  ('t', 'q3', 'usage', 'En kvantitativ metod bygger på siffror.', True,
   'En kvantitativ metod bygger på siffror: man ställer samma frågor till många personer och räknar svaren.', '{量的|りょうてき}な{方法|ほうほう}は{数字|すうじ}にもとづいています。'),
  ('t', 'q4', 'inference', 'Studien bygger bara på vad andra har skrivit.', False,
   'Ni bygger på det ni själva ser och hör.', '{自分|じぶん}たちが{見|み}たり{聞|き}いたりしたことにもとづいています。')],
 conv=('Ni fortsätter att planera er studie.', [
  'Skulle du välja en kvantitativ eller en kvalitativ metod? Varför?',
  'Hur skulle du genomföra ett långt samtal?',
  'Varför är det viktigt att beskriva sitt tillvägagångssätt?']))

T['m.resultat-och-analys'] = dict(
 title=('Resultat och analys', '{結果|けっか}と{分析|ぶんせき}'),
 desc=('Du lär dig berätta vad en undersökning visar, från de första siffrorna till de mönster man hittar och det man till slut kommer fram till.',
       '{調査|ちょうさ}から{得|え}られるものについて{話|はな}す{方法|ほうほう}を{学|まな}びます。データを{集|あつ}めること、それを{分析|ぶんせき}すること、パターンを{見|み}つけること、そして{結果|けっか}を{説明|せつめい}することがわかります。'),
 reading=('Vad säger svaren?', [
  'Kenji och Sara har fått svar från 120 studenter. Nu har de mycket data. De sätter sig i ett tyst rum på universitetet för att analysera svaren.',
  'Analysen tar en hel dag. De räknar, jämför och gör tabeller. Till slut ser de ett mönster. De som pratar svenska med vänner varje dag tycker att de lär sig snabbast.',
  '– Det är ett intressant resultat, säger Karin när de visar henne. Men ni måste också läsa samtalen. Då förstår ni varför det är så.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur många studenter har svarat?', ['120', '12', '20', '200'], 0,
   'Kenji och Sara har fått svar från 120 studenter.', '120{人|にん}の{学生|がくせい}から{答|こた}えをもらいました。'),
  ('c', 'q2', 'detail', 'Vilket mönster ser de?', ['De som pratar svenska med vänner varje dag lär sig snabbast', 'De som läser mest lär sig snabbast', 'Ingen lär sig något', 'Alla lär sig lika snabbt'], 0,
   'De som pratar svenska med vänner varje dag tycker att de lär sig snabbast.', '{毎日|まいにち}{友|とも}だちとスウェーデン{語|ご}で{話|はな}す{人|ひと}が、いちばん{早|はや}く{上達|じょうたつ}すると{感|かん}じています。'),
  ('t', 'q3', 'detail', 'Analysen tar en hel dag.', True,
   'Analysen tar en hel dag.', '{分析|ぶんせき}には{丸一日|まるいちにち}かかります。'),
  ('t', 'q4', 'inference', 'Karin tycker att de inte behöver läsa samtalen.', False,
   'Men ni måste också läsa samtalen.', '{会話|かいわ}も{読|よ}まなければなりません。')],
 conv=('Ni pratar om hur man tolkar svar i en undersökning.', [
  'Vilka data skulle du samla in om dina vänner?',
  'Hur analyserar man många svar?',
  'Vilket mönster ser du i hur du själv lär dig?']))

T['m.visa-sig-och-framtrada'] = dict(
 title=('Visa sig och framträda', '「わかる」と「はっきりしてくる」'),
 desc=('Hur man beskriver det som blir tydligt i en undersökning: att något visar sig och framträder, att belysa ett fenomen och att ha ett bra underlag.',
       '{調査|ちょうさ}の{中|なか}ではっきりしてくることを{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。{何|なに}かが{判明|はんめい}したり{現|あらわ}れたりすること、ある{現象|げんしょう}を{明|あき}らかにすること、そしてよい{判断材料|はんだんざいりょう}を{持|も}つことがわかります。'),
 reading=('Det som syns i samtalen', [
  'Kenji och Sara läser de fem samtalen. Lite i taget framträder en bild. Det visar sig att vännerna är viktiga på ett nytt sätt. De hjälper inte bara med orden. De gör att man vågar prata.',
  'Sara kallar det för ett fenomen: man lär sig mer när man inte är rädd för att göra fel.',
  'Nu har de ett bra underlag för sin text. De kan belysa frågan från två håll, med både siffror och samtal. Karin säger att studien är bra.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur många samtal läser Kenji och Sara?', ['Fem', 'Tio', 'Tre', 'Hundra'], 0,
   'Kenji och Sara läser de fem samtalen.', '{五|いつ}つの{会話|かいわ}を{読|よ}みます。'),
  ('c', 'q2', 'usage', 'Vad visar det sig att vännerna gör?', ['De gör att man vågar prata', 'De rättar alla fel', 'De läser åt en', 'De skriver texten'], 0,
   'De gör att man vågar prata.', '{友|とも}だちのおかげで、{話|はな}す{勇気|ゆうき}が{出|で}ます。'),
  ('t', 'q3', 'detail', 'Bilden framträder lite i taget.', True,
   'Lite i taget framträder en bild.', '{少|すこ}しずつ{全体|ぜんたい}の{様子|ようす}が{見|み}えてきます。'),
  ('t', 'q4', 'inference', 'Kenji och Sara har bara siffror i sin text.', False,
   'De kan belysa frågan från två håll, med både siffror och samtal.', '{数字|すうじ}と{会話|かいわ}の{両方|りょうほう}から{問題|もんだい}を{明|あき}らかにできます。')],
 conv=('Ni pratar om att våga prata ett nytt språk.', [
  'Har det visat sig att du lär dig mer när du inte är rädd?',
  'Vilket fenomen har du märkt när du lär dig svenska?',
  'Vilket underlag behöver man för att skriva en bra text?']))

T['m.dra-slutsatser'] = dict(
 title=('Dra slutsatser', '{結論|けつろん}を{出|だ}す'),
 desc=('Hur man går från resultat till slutsats: att anta något, att säga att något tyder på något, att uttrycka det som sannolikt och att påvisa det som är säkert.',
       '{結果|けっか}から{結論|けつろん}へ{進|すす}む{方法|ほうほう}を{学|まな}びます。{何|なに}かを{推測|すいそく}すること、{何|なに}かを{示唆|しさ}していると{言|い}うこと、おそらくそうだと{言|い}うこと、そして{確|たし}かなことを{証明|しょうめい}することがわかります。'),
 reading=('Vad kan vi säga?', [
  'Kenji och Sara ska skriva slutsatsen i sin studie. Kenji vill skriva att alla lär sig bäst med vänner. Karin stoppar honom.',
  '– Ni har frågat 120 studenter, säger hon. Resultatet tyder på att vänner hjälper. Men ni kan inte påvisa att det gäller alla.',
  'Sara föreslår en annan mening: Vi antar att vänner är viktiga för många. Det är sannolikt så även på andra universitet. Karin nickar. – Nu skriver ni bara det som ni kan stå för, säger hon. Kenji håller med.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad vill Kenji skriva först?', ['Att alla lär sig bäst med vänner', 'Att ingen behöver vänner', 'Att studien är dålig', 'Att böcker är viktigast'], 0,
   'Kenji vill skriva att alla lär sig bäst med vänner.', 'ケンジは、みんな{友|とも}だちといっしょだといちばんよく{学|まな}べると{書|か}きたいと{思|おも}っています。'),
  ('c', 'q2', 'usage', 'Vilket svar passar? Resultatet tyder på …', ['Att vänner hjälper', 'Att vänner inte hjälper', 'Att alla lär sig lika', 'Att studien är fel'], 0,
   'Resultatet tyder på att vänner hjälper.', '{結果|けっか}は、{友|とも}だちが{役|やく}に{立|た}つことを{示唆|しさ}しています。'),
  ('t', 'q3', 'usage', 'De kan påvisa att resultatet gäller alla studenter.', False,
   'Men ni kan inte påvisa att det gäller alla.', 'すべての{人|ひと}に{当|あ}てはまることは{証明|しょうめい}できません。'),
  ('t', 'q4', 'inference', 'Saras mening är mer försiktig än Kenjis.', True,
   'Sara föreslår en annan mening: Vi antar att vänner är viktiga för många.', 'サラの{文|ぶん}は、ケンジの{文|ぶん}より{慎重|しんちょう}です。')],
 conv=('Ni pratar om att dra slutsatser.', [
  'Vilken slutsats kan man dra om man bara har frågat några få?',
  'Vad antar du om hur dina vänner lär sig?',
  'Vad tyder på att du har blivit bättre på svenska?']))

T['m.foljaktligen-och-saledes'] = dict(
 title=('Följaktligen och således', '「したがって」と「つまり」'),
 desc=('Hur man binder ihop ett resonemang: att visa att något följer av något annat, att bekräfta det man har kommit fram till och att säga hur något framstår.',
       '{考|かんが}えの{筋道|すじみち}をつなげる{方法|ほうほう}を{学|まな}びます。あることが{別|べつ}のことから{導|みちび}かれると{示|しめ}すこと、たどり{着|つ}いたことを{確認|かくにん}すること、そして{何|なに}かがどのように{見|み}えるかを{言|い}うことがわかります。'),
 reading=('Ett tydligt resonemang', [
  'Kenji läser texten om studien en sista gång. Han vill att resonemanget ska vara lätt att följa, steg för steg.',
  'Han skriver: Många studenter är rädda för att göra fel. De pratar följaktligen mindre. Vänner gör att man vågar mer. Vänner är således viktiga när man lär sig ett språk.',
  'Samtalen bekräftar det som siffrorna visar. Sara tycker att texten framstår som tydlig och klok. Hon läser den högt för Kenji en gång till. De skickar den till Karin på fredag.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad vill Kenji att resonemanget ska vara?', ['Lätt att följa, steg för steg', 'Långt och svårt', 'Roligt', 'Kort och utan exempel'], 0,
   'Han vill att resonemanget ska vara lätt att följa, steg för steg.', '{考|かんが}えの{筋道|すじみち}を{一歩|いっぽ}ずつわかりやすくしたいと{思|おも}っています。'),
  ('c', 'q2', 'usage', 'Varför pratar många studenter mindre, enligt texten?', ['De är rädda för att göra fel', 'De har inga vänner', 'De är trötta', 'De tycker inte om svenska'], 0,
   'Många studenter är rädda för att göra fel.', '{間違|まちが}えるのがこわいからです。'),
  ('t', 'q3', 'detail', 'Samtalen visar något annat än siffrorna.', False,
   'Samtalen bekräftar det som siffrorna visar.', '{会話|かいわ}は{数字|すうじ}が{示|しめ}すことを{確認|かくにん}しています。'),
  ('t', 'q4', 'detail', 'De skickar texten till Karin på fredag.', True,
   'De skickar den till Karin på fredag.', '{金曜日|きんようび}にカリンに{送|おく}ります。')],
 conv=('Ni bygger ett resonemang tillsammans.', [
  'Gör ett kort resonemang med ”följaktligen” om att sova för lite.',
  'Vad kan bekräfta att en idé stämmer?',
  'Hur framstår en text som är tydlig, tycker du?']))

T['m.vardera-och-bedoma'] = dict(
 title=('Värdera och bedöma', '{評価|ひょうか}と{判断|はんだん}'),
 desc=('Hur man värderar en text: att bedöma den, att ge och ta emot kritik, att säga om något är relevant och lämpligt och att peka på brister.',
       '{文章|ぶんしょう}を{評価|ひょうか}する{方法|ほうほう}を{学|まな}びます。{判断|はんだん}すること、{批判|ひはん}をしたり{受|う}けたりすること、あるものが{関連|かんれん}があるか、ふさわしいかを{言|い}うこと、そして{欠点|けってん}を{指摘|してき}することがわかります。'),
 reading=('Andras ögon', [
  'Innan Karin läser texten ska en annan grupp bedöma den. Ali och två vänner läser den noga.',
  'Ali ger både beröm och kritik. Frågan är relevant för alla nya studenter, säger han. Metoden är lämplig för frågan. Men det finns en brist. Studien har bara frågat studenter i Uppsala.',
  'Sara blir först lite ledsen. Sedan förstår hon att kritiken hjälper. Hon lägger till en mening om det i texten och tackar Ali. Nu ser den som läser vad studien inte säger.']),
 questions=[
  ('c', 'q1', 'detail', 'Vem ska bedöma texten innan Karin läser den?', ['En annan grupp', 'Karins chef', 'Kenjis familj', 'Ingen'], 0,
   'Innan Karin läser texten ska en annan grupp bedöma den.', 'カリンが{読|よ}む{前|まえ}に、{別|べつ}のグループが{評価|ひょうか}します。'),
  ('c', 'q2', 'detail', 'Vilken brist hittar Ali?', ['Studien har bara frågat studenter i Uppsala', 'Texten är för lång', 'Frågan är inte relevant', 'Metoden är fel'], 0,
   'Studien har bara frågat studenter i Uppsala.', 'その{研究|けんきゅう}はウプサラの{学生|がくせい}にしか{聞|き}いていません。'),
  ('t', 'q3', 'usage', 'Ali tycker att metoden passar frågan.', True,
   'Metoden är lämplig för frågan.', '{方法|ほうほう}はその{問|と}いにふさわしいです。'),
  ('t', 'q4', 'inference', 'Sara tycker till slut att kritiken var dålig.', False,
   'Sedan förstår hon att kritiken hjälper.', 'そのあと、{批判|ひはん}が{役|やく}に{立|た}つとわかります。')],
 conv=('Ni läser och bedömer varandras texter.', [
  'Hur ger man kritik på ett snällt sätt?',
  'Hur bedömer du om en text är bra?',
  'Vad gör du när någon hittar en brist i din text?']))

T['m.rimligt-och-giltigt'] = dict(
 title=('Rimligt och giltigt', '{妥当|だとう}と{正当|せいとう}'),
 desc=('Hur man väger olika skäl mot varandra: att säga om något är rimligt och giltigt, vad som är nödvändigt och väsentligt och om en skillnad är betydande.',
       'いろいろな{理由|りゆう}を{比|くら}べて{考|かんが}える{方法|ほうほう}を{学|まな}びます。あるものが{妥当|だとう}か、{正当|せいとう}か、{何|なに}が{必要|ひつよう}で{何|なに}が{本質的|ほんしつてき}か、そして{違|ちが}いがかなり{大|おお}きいかを{言|い}うことがわかります。'),
 reading=('Är kritiken rimlig?', [
  'Kenji tycker att Alis kritik är rimlig. Studien har frågat studenter i en enda stad, och det är ett giltigt skäl att vara försiktig.',
  'Men är det nödvändigt att fråga studenter i hela Sverige? Kenji tror inte det. Det väsentliga är att de säger tydligt var studien är gjord.',
  'Sara hittar en annan sak. Skillnaden mellan dem som pratar med vänner och de andra är betydande. Den är så stor att den sannolikt finns även i andra städer. De skriver det i texten.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad tycker Kenji om Alis kritik?', ['Att den är rimlig', 'Att den är fel', 'Att den är för hård', 'Att den inte är viktig'], 0,
   'Kenji tycker att Alis kritik är rimlig.', 'ケンジは、アリの{批判|ひはん}は{妥当|だとう}だと{思|おも}っています。'),
  ('c', 'q2', 'usage', 'Vad är det väsentliga, enligt Kenji?', ['Att de säger tydligt var studien är gjord', 'Att de frågar hela Sverige', 'Att texten blir längre', 'Att de börjar om'], 0,
   'Det väsentliga är att de säger tydligt var studien är gjord.', '{本質的|ほんしつてき}なのは、{研究|けんきゅう}がどこで{行|おこな}われたかをはっきり{言|い}うことです。'),
  ('t', 'q3', 'detail', 'Kenji tycker att det är nödvändigt att fråga studenter i hela Sverige.', False,
   'Kenji tror inte det.', 'ケンジはそうは{思|おも}っていません。'),
  ('t', 'q4', 'inference', 'Skillnaden som Sara hittar är stor.', True,
   'Skillnaden mellan dem som pratar med vänner och de andra är betydande.', 'その{違|ちが}いはかなり{大|おお}きいです。')],
 conv=('Ni pratar om vad som är viktigt i en studie.', [
  'Vilka skäl tycker du är giltiga när man kritiserar en text?',
  'Vad är nödvändigt för att en studie ska vara bra?',
  'När är en skillnad betydande, tycker du?']))
