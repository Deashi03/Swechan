# Etapp 11c: texterna för femordsmodulerna 15–28 (Samband och jämförelser). Format: se apply.py och texts1.py.
T = {}

T['m.orsak-och-foljd'] = dict(
 title=('Orsak och följd', '{原因|げんいん}と{結果|けっか}'),
 desc=('Hur man talar om varför något händer och vad det leder till: att ange en orsak eller ett skäl, att fråga efter anledningen och att beskriva följder och konsekvenser.',
       'なぜ{何|なに}かが{起|お}こるのか、そしてそれが{何|なに}につながるのかを{話|はな}す{方法|ほうほう}を{学|まな}びます。{原因|げんいん}や{理由|りゆう}を{述|の}べること、きっかけを{尋|たず}ねること、そして{結果|けっか}や{影響|えいきょう}を{説明|せつめい}することがわかります。'),
 reading=('Varför är Ali så trött?', [
  'Ali somnar nästan på lektionen. Karin frågar vad anledningen är. – Jag har jobbat sent tre kvällar i rad, säger Ali. Det är orsaken.',
  'Ali har ett bra skäl att jobba. Han behöver pengar till hyran. Men det har också följder. Han hinner inte läsa, och han är trött på morgonen.',
  '– Tänk på konsekvenserna, säger Karin. Om du inte sover, lär du dig mindre. Ali lovar att prata med sin chef. Han vill jobba färre kvällar under kursen. Då får han tid att läsa och sova.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad är orsaken till att Ali är trött?', ['Han har jobbat sent tre kvällar i rad', 'Han har varit sjuk', 'Han har läst hela natten', 'Han har varit på fest'], 0,
   '– Jag har jobbat sent tre kvällar i rad, säger Ali.', 'アリは3{晩|ばん}{続|つづ}けて{遅|おそ}くまで{働|はたら}きました。'),
  ('c', 'q2', 'detail', 'Varför jobbar Ali?', ['Han behöver pengar till hyran', 'Han tycker om sin chef', 'Han vill träffa vänner', 'Han vill lära sig svenska'], 0,
   'Han behöver pengar till hyran.', '{家賃|やちん}のためにお{金|かね}が{必要|ひつよう}です。'),
  ('t', 'q3', 'detail', 'Jobbet har inga följder för Ali.', False,
   'Men det har också följder.', 'でも、それには{結果|けっか}もあります。'),
  ('t', 'q4', 'inference', 'Ali vill jobba mindre under kursen.', True,
   'Han vill jobba färre kvällar under kursen.', 'アリは{講座|こうざ}の{間|あいだ}、{働|はたら}く{夜|よる}を{減|へ}らしたいと{思|おも}っています。')],
 conv=('Ni pratar om varför man blir trött.', [
  'Vilken är den vanligaste orsaken till att du är trött?',
  'Vad är ett bra skäl att jobba under studierna?',
  'Vilka konsekvenser får det om man sover för lite?']))

T['m.leda-till-och-bero-pa'] = dict(
 title=('Leda till och bero på', '「〜につながる」と「〜による」'),
 desc=('Hur man beskriver orsak och verkan med verb: att något beror på något, att det leder till något annat, att problem uppstår och vad som följer därmed.',
       '{原因|げんいん}と{結果|けっか}を{動詞|どうし}で{表|あらわ}す{方法|ほうほう}を{学|まな}びます。あることが{何|なに}によるのか、それが{何|なに}につながるのか、{問題|もんだい}がどのように{生|しょう}じるのか、そしてその{結果|けっか}どうなるのかがわかります。'),
 reading=('Ett problem i gruppen', [
  'I Kenjis grupp har ett problem uppstått. Ingen har läst texten till mötet. Sara tror att det beror på att ingen visste vem som skulle göra vad.',
  '– Det leder till att vi alla väntar på varandra, säger hon. Kenji håller med. Det nya arbetet medför att de måste läsa mycket, och de har bara en vecka på sig.',
  'De bestämmer att var och en ska läsa en del och berätta om den för de andra. Därmed blir arbetet mindre för alla. På nästa möte har alla läst sin del.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad är problemet i gruppen?', ['Ingen har läst texten till mötet', 'Ingen kom till mötet', 'Texten är borta', 'Gruppen är för stor'], 0,
   'Ingen har läst texten till mötet.', 'だれも{会議|かいぎ}のための{文章|ぶんしょう}を{読|よ}んでいません。'),
  ('c', 'q2', 'usage', 'Vad beror problemet på, enligt Sara?', ['Ingen visste vem som skulle göra vad', 'Texten var för svår', 'Alla var sjuka', 'Mötet var för tidigt'], 0,
   'Sara tror att det beror på att ingen visste vem som skulle göra vad.', 'だれが{何|なに}をするのか、だれも{知|し}らなかったからだとサラは{思|おも}っています。'),
  ('t', 'q3', 'detail', 'Gruppen har en månad på sig.', False,
   'Det nya arbetet medför att de måste läsa mycket, och de har bara en vecka på sig.', '{一週間|いっしゅうかん}しかありません。'),
  ('t', 'q4', 'inference', 'Planen gör att alla får mindre att göra.', True,
   'Därmed blir arbetet mindre för alla.', 'それによって、みんなの{作業|さぎょう}が{少|すく}なくなります。')],
 conv=('Ni pratar om problem när man arbetar i grupp.', [
  'Vad beror det ofta på när ett grupparbete går dåligt?',
  'Vad kan det leda till om ingen tar ansvar?',
  'Vilka problem har uppstått i en grupp du har varit med i?']))

T['m.paverkan-och-samband'] = dict(
 title=('Påverkan och samband', '{影響|えいきょう}と{関係|かんけい}'),
 desc=('Hur man talar om vad som påverkar något: att se ett samband, att nämna faktorer, att beskriva en effekt och att säga vad som är avgörande.',
       '{何|なに}かに{影響|えいきょう}するものについて{話|はな}す{方法|ほうほう}を{学|まな}びます。{関係|かんけい}を{見|み}つけること、{要因|よういん}を{挙|あ}げること、{効果|こうか}を{説明|せつめい}すること、そして{何|なに}が{決定的|けっていてき}かを{言|い}うことがわかります。'),
 reading=('Att sova och lära sig', [
  'Kenji har märkt något. När han sover bra kommer han ihåg fler ord. Han tror att det finns ett samband mellan att sova och att lära sig ett språk.',
  'Karin säger att många faktorer påverkar hur man lär sig. Att sova är en, men mat, träning och lugn är också viktiga. – Att sova har ändå en stor effekt, säger hon. Hjärnan sparar det man har lärt sig när man sover.',
  'Kenji tänker på sin egen vecka. Han sover ofta för lite före ett prov. Nu förstår han att det kan vara avgörande att sova bra.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad har Kenji märkt?', ['Att han kommer ihåg fler ord när han sover bra', 'Att han lär sig mer på kvällen', 'Att mat är viktigast', 'Att prov är lätta'], 0,
   'När han sover bra kommer han ihåg fler ord.', 'よく{眠|ねむ}ると、もっとたくさんの{単語|たんご}を{覚|おぼ}えています。'),
  ('c', 'q2', 'detail', 'Vilken faktor nämner Karin, förutom att sova?', ['Träning', 'Musik', 'Pengar', 'Väder'], 0,
   'Att sova är en, men mat, träning och lugn är också viktiga.', '{睡眠|すいみん}のほかに、{食事|しょくじ}、{運動|うんどう}、{落|お}ち{着|つ}きも{大切|たいせつ}です。'),
  ('t', 'q3', 'detail', 'Karin säger att det inte har någon effekt att sova.', False,
   '– Att sova har ändå en stor effekt, säger hon.', 'カリンは、{睡眠|すいみん}には{大|おお}きな{効果|こうか}があると{言|い}います。'),
  ('t', 'q4', 'inference', 'Kenji sover ofta för lite före ett prov.', True,
   'Han sover ofta för lite före ett prov.', 'ケンジはテストの{前|まえ}によく{睡眠|すいみん}が{足|た}りません。')],
 conv=('Ni pratar om vad som hjälper när man lär sig.', [
  'Vilka faktorer påverkar hur bra du lär dig?',
  'Ser du ett samband mellan hur du sover och hur du mår?',
  'Vad är avgörande för att du ska klara ett prov?']))

T['m.koppling-och-forhallande'] = dict(
 title=('Koppling och förhållande', 'つながりと{関係|かんけい}'),
 desc=('Hur man beskriver hur saker och människor hänger ihop: att koppla en sak till en annan, att tala om förhållandet mellan två saker och att säga vad som har präglat någon.',
       'ものや{人|ひと}がどのようにつながっているかを{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。あることを{別|べつ}のことと{結|むす}びつけること、{二|ふた}つのものの{関係|かんけい}について{話|はな}すこと、そして{何|なに}が{人|ひと}を{形|かたち}づくったかを{言|い}うことがわかります。'),
 reading=('Två länder i ett liv', [
  'Sara frågar Kenji om hans förhållande till Japan nu när han bor i Sverige. – Det har ändrats, säger han. Jag ser Japan med nya ögon nu.',
  'Kenji berättar att hans barndom i Osaka har präglat honom mycket. Han kopplar sitt intresse för mat till sin mormor, som lagade mat varje dag. Han ser en tydlig koppling mellan maten och hans familj.',
  '– Och vad har Sverige bidragit med? frågar Sara. Kenji skrattar. – Nu vågar jag prata med nya människor, säger han.']),
 questions=[
  ('c', 'q1', 'detail', 'Var växte Kenji upp?', ['I Osaka', 'I Tokyo', 'I Uppsala', 'I Stockholm'], 0,
   'Kenji berättar att hans barndom i Osaka har präglat honom mycket.', 'ケンジは{大阪|おおさか}で{子|こ}ども{時代|じだい}を{過|す}ごしました。'),
  ('c', 'q2', 'detail', 'Vem kopplar Kenji sitt intresse för mat till?', ['Sin mormor', 'Sin mamma', 'Sin lärare', 'Sin bror'], 0,
   'Han kopplar sitt intresse för mat till sin mormor, som lagade mat varje dag.', 'ケンジは{料理|りょうり}への{興味|きょうみ}を{祖母|そぼ}と{結|むす}びつけています。'),
  ('t', 'q3', 'detail', 'Kenjis förhållande till Japan är samma som förut.', False,
   '– Det har ändrats, säger han.', '{関係|かんけい}は{変|か}わりました。'),
  ('t', 'q4', 'inference', 'I Sverige har Kenji börjat våga prata med nya människor.', True,
   '– Nu vågar jag prata med nya människor, säger han.', 'スウェーデンは、{新|あたら}しい{人|ひと}と{話|はな}す{勇気|ゆうき}をケンジに{与|あた}えました。')],
 conv=('Ni pratar om vad som har format er.', [
  'Vad har präglat dig mest i livet?',
  'Hur är ditt förhållande till ditt hemland i dag?',
  'Vad har du själv bidragit med i en grupp?']))

T['m.jamfora-och-skilja'] = dict(
 title=('Jämföra och skilja', '{比較|ひかく}と{区別|くべつ}'),
 desc=('Hur man jämför två saker: att göra en jämförelse, att se likheter, att säga att något är likt något annat och att skilja mellan det som är olika.',
       '{二|ふた}つのものを{比|くら}べる{方法|ほうほう}を{学|まな}びます。{比較|ひかく}をすること、{似|に}ているところを{見|み}つけること、あるものが{別|べつ}のものと{同|おな}じようだと{言|い}うこと、そして{違|ちが}うものを{区別|くべつ}することがわかります。'),
 reading=('Skolan i två länder', [
  'Kenji ska skriva en jämförelse mellan skolan i Japan och skolan i Sverige. Han börjar med likheterna. I båda länderna går barnen i skolan i nio år.',
  'Det finns också liknande ämnen, som matte och engelska. I likhet med svenska barn äter japanska barn lunch i skolan.',
  'Men Karin säger att han också måste skilja mellan det som är lika och det som är olika. – En bra jämförelse visar båda sidorna, säger hon. Kenji skriver en lista med det som är olika.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad ska Kenji jämföra?', ['Skolan i Japan och skolan i Sverige', 'Maten i två länder', 'Två städer', 'Två språk'], 0,
   'Kenji ska skriva en jämförelse mellan skolan i Japan och skolan i Sverige.', '{日本|にほん}の{学校|がっこう}とスウェーデンの{学校|がっこう}を{比|くら}べます。'),
  ('c', 'q2', 'detail', 'Hur många år går barnen i skolan i båda länderna?', ['Nio år', 'Sex år', 'Tolv år', 'Tre år'], 0,
   'I båda länderna går barnen i skolan i nio år.', 'どちらの{国|くに}でも、{子|こ}どもは9{年間|ねんかん}{学校|がっこう}に{通|かよ}います。'),
  ('t', 'q3', 'usage', 'Japanska barn äter lunch i skolan, på samma sätt som svenska barn.', True,
   'I likhet med svenska barn äter japanska barn lunch i skolan.', 'スウェーデンの{子|こ}どもと{同|おな}じように、{日本|にほん}の{子|こ}どもも{学校|がっこう}で{昼食|ちゅうしょく}を{食|た}べます。'),
  ('t', 'q4', 'inference', 'Karin tycker att Kenji bara ska skriva om likheterna.', False,
   '– En bra jämförelse visar båda sidorna, säger hon.', 'よい{比較|ひかく}は{両方|りょうほう}の{面|めん}を{示|しめ}します。')],
 conv=('Ni jämför skolan i era hemländer.', [
  'Vilka likheter finns mellan skolan i Japan och i Sverige?',
  'Finns det liknande ämnen i båda länderna?',
  'Vad är svårt att skilja på när man jämför två länder?']))

T['m.till-skillnad-fran'] = dict(
 title=('Till skillnad från', '〜とは{違|ちが}って'),
 desc=('Hur man visar skillnader: att säga att något är olikt något annat, att ställa två saker mot varandra, att hålla isär det som liknar varandra och att säga vad som passar bättre.',
       '{違|ちが}いを{示|しめ}す{方法|ほうほう}を{学|まな}びます。あるものが{別|べつ}のものとは{違|ちが}うと{言|い}うこと、{二|ふた}つのものを{対比|たいひ}すること、{似|に}ているものを{見分|みわ}けること、そして{何|なに}のほうが{合|あ}うかを{言|い}うことがわかります。'),
 reading=('Det som är olika', [
  'Kenji fortsätter sin text om skolan. Till skillnad från Sverige har barnen i många skolor i Japan samma kläder. I Sverige får barnen däremot klä sig som de vill.',
  'Kenji vill också särskilja två saker som många blandar ihop: läxor och kurser på kvällen. Båda tar tid efter skolan. I Japan och i Sverige har barn ofta en respektive två timmar läxor om dagen, men i Japan går många också på kurser på kvällen.',
  'Sara läser texten. – Det svenska systemet är inte lättare, snarare annorlunda, säger hon.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad har barnen i många skolor i Japan, till skillnad från Sverige?', ['Samma kläder för alla', 'Längre lov', 'Mindre klasser', 'Gratis lunch'], 0,
   'Till skillnad från Sverige har barnen i många skolor i Japan samma kläder.', 'スウェーデンとは{違|ちが}って、{日本|にほん}の{多|おお}くの{学校|がっこう}には{制服|せいふく}があります。'),
  ('c', 'q2', 'usage', 'Hur mycket läxor har barn i Sverige om dagen, enligt texten?', ['Två timmar', 'En timme', 'Tre timmar', 'Inga'], 0,
   'I Japan och i Sverige har barn ofta en respektive två timmar läxor om dagen, men i Japan går många också på kurser på kvällen.', '「respektive」は{順番|じゅんばん}どおりなので、{日本|にほん}は1{時間|じかん}、スウェーデンは2{時間|じかん}です。'),
  ('t', 'q3', 'detail', 'I Sverige får barnen klä sig som de vill.', True,
   'I Sverige får barnen däremot klä sig som de vill.', 'それに{対|たい}して、スウェーデンでは{子|こ}どもは{好|す}きな{服|ふく}を{着|き}られます。'),
  ('t', 'q4', 'inference', 'Sara tycker att det svenska systemet är lättare.', False,
   '– Det svenska systemet är inte lättare, snarare annorlunda, säger hon.', 'サラは、スウェーデンの{制度|せいど}は{簡単|かんたん}なのではなく、むしろ{違|ちが}うのだと{言|い}います。')],
 conv=('Ni fortsätter att jämföra skolan i era hemländer.', [
  'Vad är olikt i ditt hemland, till skillnad från Sverige?',
  'Vilka två saker blandar man lätt ihop?',
  'Är skolan i ditt land svårare, eller snarare annorlunda?']))

T['m.forandring-och-utveckling'] = dict(
 title=('Förändring och process', '{変化|へんか}と{過程|かてい}'),
 desc=('Hur man beskriver att något ändras: att tala om en förändring, att säga att något sker lite i taget och att beskriva en process och en övergång.',
       '{何|なに}かが{変|か}わることを{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。{変化|へんか}について{話|はな}すこと、{少|すこ}しずつ{起|お}こると{言|い}うこと、そして{過程|かてい}や{移|うつ}り{変|か}わりを{説明|せつめい}することがわかります。'),
 reading=('Från gymnasiet till universitetet', [
  'Sara minns sin första termin på universitetet. Övergången från gymnasiet var svår. Ingen sa vad hon skulle läsa varje dag. Hon fick planera allt själv.',
  'Förändringen skedde inte på en vecka. Det var en lång process. Successivt, vecka för vecka, lärde hon sig att göra en plan för veckan och att läsa lite varje dag.',
  '– Nu tycker jag om friheten, säger Sara. Men i början var den svår. Hon vill hjälpa nya studenter som är där hon var för ett år sedan.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad var svårt för Sara?', ['Övergången från gymnasiet', 'Att hitta ett rum', 'Att få vänner', 'Att lära sig engelska'], 0,
   'Övergången från gymnasiet var svår.', '{高校|こうこう}からの{移行|いこう}は{大変|たいへん}でした。'),
  ('c', 'q2', 'usage', 'Hur skedde förändringen?', ['Lite i taget, under lång tid', 'På en enda dag', 'På en vecka', 'Den skedde inte'], 0,
   'Det var en lång process.', 'それは{長|なが}い{過程|かてい}でした。'),
  ('t', 'q3', 'detail', 'Sara lärde sig att läsa lite varje dag.', True,
   'Successivt, vecka för vecka, lärde hon sig att göra en plan för veckan och att läsa lite varje dag.', '{少|すこ}しずつ、{毎日|まいにち}{少|すこ}し{読|よ}むことを{覚|おぼ}えました。'),
  ('t', 'q4', 'inference', 'Sara tycker fortfarande att friheten är svår.', False,
   '– Nu tycker jag om friheten, säger Sara.', '{今|いま}、サラは{自由|じゆう}が{好|す}きです。')],
 conv=('Ni pratar om stora förändringar i livet.', [
  'Vilken övergång i livet har varit svårast för dig?',
  'Skedde förändringen snabbt eller successivt?',
  'Vad har du lärt dig av den processen?']))

T['m.trender-och-tendenser'] = dict(
 title=('Trender och tendenser', 'トレンドと{傾向|けいこう}'),
 desc=('Hur man beskriver utveckling över tid: att se en trend och en tendens, att säga att något utvecklas och att tala om hur en människa växer.',
       '{時間|じかん}の{中|なか}での{発展|はってん}を{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。トレンドや{傾向|けいこう}を{見|み}つけること、{何|なに}かが{発展|はってん}すると{言|い}うこと、そして{人|ひと}が{成長|せいちょう}することについて{話|はな}すことがわかります。'),
 reading=('Fler studerar på nätet', [
  'Ali läser om hur universiteten har utvecklats. Trenden är tydlig: fler och fler studerar på nätet. Många arbetar och läser kurser på kvällen.',
  'Ali ser också en tendens hos sig själv. Han har börjat läsa mer på telefonen och mindre i böcker. – Är det en bra utveckling? frågar han Karin.',
  '– Det beror på, svarar hon. Det viktiga är att du växer som student och lär dig tänka själv. Ali tycker att han har lärt sig mycket i år, både på nätet och i klassen.']),
 questions=[
  ('c', 'q1', 'detail', 'Vilken trend läser Ali om?', ['Fler studerar på nätet', 'Färre studerar på universitetet', 'Böcker blir billigare', 'Kurser blir längre'], 0,
   'Trenden är tydlig: fler och fler studerar på nätet.', 'ネットで{勉強|べんきょう}する{人|ひと}がますます{増|ふ}えています。'),
  ('c', 'q2', 'detail', 'Vilken tendens ser Ali hos sig själv?', ['Han läser mer på telefonen', 'Han läser mer i böcker', 'Han sover mindre', 'Han pratar mer'], 0,
   'Han har börjat läsa mer på telefonen och mindre i böcker.', '{本|ほん}よりも{携帯電話|けいたいでんわ}で{読|よ}むことが{増|ふ}えました。'),
  ('t', 'q3', 'usage', 'Karin tycker att det viktiga är att Ali växer som student.', True,
   'Det viktiga är att du växer som student och lär dig tänka själv.', '{大切|たいせつ}なのは、{学生|がくせい}として{成長|せいちょう}し、{自分|じぶん}で{考|かんが}えられるようになることです。'),
  ('t', 'q4', 'inference', 'Ali tycker att han inte har lärt sig något i år.', False,
   'Ali tycker att han har lärt sig mycket i år, både på nätet och i klassen.', 'アリは、{今年|ことし}たくさんのことを{学|まな}んだと{思|おも}っています。')],
 conv=('Ni pratar om hur studier förändras.', [
  'Vilka trender ser du bland studenter i dag?',
  'Har du en tendens att göra något som du vill ändra?',
  'Hur har du växt som människa det senaste året?']))

T['m.sammanhang-och-ramar'] = dict(
 title=('Sammanhang och ramar', '{文脈|ぶんみゃく}と{枠組|わくぐ}み'),
 desc=('Hur man talar om sammanhanget kring något: att förstå ett ord i sin kontext, att arbeta inom vissa ramar, att ha utrymme att välja och att säga var något förekommer.',
       'あるものを{取|と}り{巻|ま}くつながりについて{話|はな}す{方法|ほうほう}を{学|まな}びます。{言葉|ことば}を{文脈|ぶんみゃく}の{中|なか}で{理解|りかい}すること、ある{枠|わく}の{中|なか}で{作業|さぎょう}すること、{選|えら}ぶ{余地|よち}があること、そして{何|なに}かがどこに{現|あらわ}れるかを{言|い}うことがわかります。'),
 reading=('Ett litet ord', [
  'Kenji hittar ordet ”bra” i en text men förstår inte meningen. Karin säger att man måste se ordet i sitt sammanhang. – Ordet förekommer i många texter, men det betyder inte alltid samma sak, säger hon.',
  'Hon visar två meningar. I den första är kontexten en film: Filmen var bra. I den andra är det en fråga: Har du det bra? Kenji förstår.',
  'Sedan får han en uppgift. Ramarna är tydliga: en sida och tre exempel. Men han har stort utrymme att välja ord själv.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad säger Karin att man måste göra med ett ord?', ['Se ordet i sitt sammanhang', 'Skriva ordet många gånger', 'Läsa ordet högt', 'Hitta ordet i en bok'], 0,
   'Karin säger att man måste se ordet i sitt sammanhang.', '{言葉|ことば}はつながりの{中|なか}で{見|み}なければならないとカリンは{言|い}います。'),
  ('c', 'q2', 'detail', 'Vad är kontexten i den första meningen?', ['En film', 'En fråga', 'En bok', 'Ett mejl'], 0,
   'I den första är kontexten en film: Filmen var bra.', '{最初|さいしょ}の{文|ぶん}の{文脈|ぶんみゃく}は{映画|えいが}です。'),
  ('t', 'q3', 'usage', 'Ordet bra betyder alltid samma sak.', False,
   '– Ordet förekommer i många texter, men det betyder inte alltid samma sak, säger hon.', 'その{言葉|ことば}はいつも{同|おな}じ{意味|いみ}とは{限|かぎ}りません。'),
  ('t', 'q4', 'inference', 'Kenji får välja många ord själv i uppgiften.', True,
   'Men han har stort utrymme att välja ord själv.', '{自分|じぶん}で{言葉|ことば}を{選|えら}ぶ{余地|よち}がたくさんあります。')],
 conv=('Ni pratar om ord som betyder olika saker.', [
  'Känner du till ett svenskt ord som betyder olika saker i olika sammanhang?',
  'Vilka ramar tycker du om när du skriver en text?',
  'Vill du ha mycket utrymme att välja själv, eller tydliga regler?']))

T['m.funktion-och-roll'] = dict(
 title=('Funktion och roll', '{機能|きのう}と{役割|やくわり}'),
 desc=('Hur man beskriver vad något eller någon gör i en helhet: att ange en funktion, att tala om en roll och en position, att betrakta något på ett visst sätt och att se nya sidor av en fråga.',
       'あるものや{人|ひと}が{全体|ぜんたい}の{中|なか}で{何|なに}をしているかを{説明|せつめい}する{方法|ほうほう}を{学|まな}びます。{機能|きのう}を{述|の}べること、{役割|やくわり}や{立場|たちば}について{話|はな}すこと、あるものをある{見方|みかた}でみなすこと、そして{問題|もんだい}の{新|あたら}しい{側面|そくめん}を{見|み}ることがわかります。'),
 reading=('Vem gör vad?', [
  'Sara, Ali och Kenji ska planera en fest för klassen. Sara tar rollen som ledare. Hon har en bra position, eftersom hon känner alla.',
  'Kenji har en annan funktion. Han ska laga mat. Ali betraktar sig själv som den som har hand om pengarna. Han räknar allt.',
  'Mitt i arbetet säger Kenji: – Vi har glömt en dimension. Alla kan inte äta samma saker. Sara håller med. De frågar klassen vad de äter och inte äter. Nu kan alla vara med på festen.']),
 questions=[
  ('c', 'q1', 'detail', 'Vilken roll tar Sara?', ['Ledare', 'Läkare', 'Lärare', 'Elev'], 0,
   'Sara tar rollen som ledare.', 'サラはリーダーの{役割|やくわり}を{引|ひ}き{受|う}けます。'),
  ('c', 'q2', 'detail', 'Vilken funktion har Kenji?', ['Han ska laga mat', 'Han ska räkna pengarna', 'Han ska bjuda klassen', 'Han ska städa'], 0,
   'Han ska laga mat.', 'ケンジは{料理|りょうり}をします。'),
  ('t', 'q3', 'detail', 'Ali betraktar sig själv som den som har hand om pengarna.', True,
   'Ali betraktar sig själv som den som har hand om pengarna. Han räknar allt.', 'アリは、お{金|かね}の{係|かかり}は{自分|じぶん}だと{考|かんが}えています。'),
  ('t', 'q4', 'inference', 'Gruppen har tänkt på allt från början.', False,
   '– Vi har glömt en dimension.', '{一|ひと}つの{側面|そくめん}を{忘|わす}れていました。')],
 conv=('Ni planerar en fest tillsammans.', [
  'Vilken roll tar du helst i en grupp?',
  'Vilken funktion är viktigast när man planerar en fest?',
  'Finns det en dimension som man lätt glömmer?']))

T['m.villkor-och-avgransning'] = dict(
 title=('Villkor och avgränsning', '{条件|じょうけん}と{範囲|はんい}の{限定|げんてい}'),
 desc=('Hur man gör ett arbete lagom stort: att ange villkor, att avgränsa ett ämne, att säga vad som kommer i första hand och att lägga till något.',
       '{作業|さぎょう}をちょうどよい{大|おお}きさにする{方法|ほうほう}を{学|まな}びます。{条件|じょうけん}を{述|の}べること、テーマを{絞|しぼ}ること、{何|なに}を{第一|だいいち}にするかを{言|い}うこと、そして{何|なに}かを{付|つ}け{加|くわ}えることがわかります。'),
 reading=('Ali måste avgränsa', [
  'Ali vill skriva om alla studenter i hela Sverige. Karin säger att ämnet är för stort i förhållande till tiden. Han har bara tre veckor.',
  '– Du måste avgränsa det, säger hon. Skriv i första hand om studenterna i Uppsala. Ali tycker att det är ett bra råd, och han börjar direkt.',
  'Karin har också ett villkor. Texten får inte vara längre än fem sidor. Förutom texten ska Ali göra ett kort samtal med två studenter. Nu vet han vad han ska göra.']),
 questions=[
  ('c', 'q1', 'detail', 'Varför är Alis ämne för stort?', ['Han har bara tre veckor', 'Han har inga böcker', 'Han kan inte svenska', 'Ingen vill hjälpa honom'], 0,
   'Han har bara tre veckor.', '3{週間|しゅうかん}しかありません。'),
  ('c', 'q2', 'detail', 'Vad ska Ali i första hand skriva om?', ['Studenterna i Uppsala', 'Alla studenter i Sverige', 'Studenter i Japan', 'Lärarna i Uppsala'], 0,
   'Skriv i första hand om studenterna i Uppsala.', 'まずウプサラの{学生|がくせい}について{書|か}きます。'),
  ('t', 'q3', 'usage', 'Ett villkor är att texten inte får vara längre än fem sidor.', True,
   'Texten får inte vara längre än fem sidor.', '{文章|ぶんしょう}は5ページを{超|こ}えてはいけません。'),
  ('t', 'q4', 'detail', 'Ali ska bara skriva en text.', False,
   'Förutom texten ska Ali göra ett kort samtal med två studenter.', '{文章|ぶんしょう}のほかに、2{人|り}の{学生|がくせい}と{短|みじか}い{会話|かいわ}をします。')],
 conv=('Ni planerar en text om livet som student.', [
  'Hur skulle du avgränsa ett stort ämne?',
  'Vad vill du skriva om i första hand?',
  'Vilka villkor är bra att ha när man skriver?']))

T['m.nar-det-galler'] = dict(
 title=('När det gäller', '〜に{関|かん}しては'),
 desc=('Hur man säger vilken sak man talar om och vad man tar hänsyn till: att byta ämne i en text, att lägga till något extra och att säga att något kan bli olika.',
       '{何|なに}について{話|はな}しているのか、{何|なに}を{考慮|こうりょ}しているのかを{言|い}う{方法|ほうほう}を{学|まな}びます。{文章|ぶんしょう}の{中|なか}で{話題|わだい}を{変|か}えること、{何|なに}かを{付|つ}け{加|くわ}えること、そして{結果|けっか}が{違|ちが}ってくることを{言|い}うことがわかります。'),
 reading=('Ett mejl från Karin', [
  'Ali får ett mejl från Karin om hans text. När det gäller innehållet är texten bra, skriver hon. Vad gäller språket finns det några små fel.',
  'Utöver texten vill hon att Ali skickar frågorna till de två studenterna. Han får tre eller fyra dagar till, beroende på hur mycket han har att göra.',
  'Med hänsyn till att Ali arbetar på kvällarna kan de träffas på förmiddagen. Ali svarar direkt och tackar för hjälpen. Han är glad att texten är bra och börjar rätta felen samma kväll.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad tycker Karin om innehållet?', ['Att det är bra', 'Att det är för kort', 'Att det är fel', 'Att det är för långt'], 0,
   'När det gäller innehållet är texten bra, skriver hon.', '{内容|ないよう}に{関|かん}しては、{文章|ぶんしょう}はよくできています。'),
  ('c', 'q2', 'detail', 'Vad vill Karin ha utöver texten?', ['Frågorna till de två studenterna', 'En bok', 'Ett foto', 'En ny text'], 0,
   'Utöver texten vill hon att Ali skickar frågorna till de två studenterna.', '{文章|ぶんしょう}に{加|くわ}えて、2{人|り}の{学生|がくせい}への{質問|しつもん}も{送|おく}ってほしいと{思|おも}っています。'),
  ('t', 'q3', 'detail', 'Det finns några små fel i språket.', True,
   'Vad gäller språket finns det några små fel.', '{言葉|ことば}に{関|かん}しては、{小|ちい}さな{間違|まちが}いがいくつかあります。'),
  ('t', 'q4', 'inference', 'De ska träffas på kvällen.', False,
   'Med hänsyn till att Ali arbetar på kvällarna kan de träffas på förmiddagen.', 'アリが{夜|よる}に{働|はたら}いていることを{考|かんが}えて、{午前中|ごぜんちゅう}に{会|あ}います。')],
 conv=('Du skriver ett mejl till en lärare om ett arbete.', [
  'Vad vill du säga när det gäller innehållet?',
  'Vad behöver du utöver det du redan har?',
  'Vad ska läraren ta hänsyn till när ni bestämmer en tid?']))

T['m.individ-och-samhalle'] = dict(
 title=('Individ och samhälle', '{個人|こじん}と{社会|しゃかい}'),
 desc=('Du lär dig tala om hur en enskild människa och hennes identitet hänger ihop med samhället, och beskriva livets sociala, ekonomiska och kulturella sidor.',
       '{人間|にんげん}と{社会|しゃかい}について{話|はな}す{方法|ほうほう}を{学|まな}びます。{個人|こじん}とそのアイデンティティ、そして{生活|せいかつ}の{社会的|しゃかいてき}、{経済的|けいざいてき}、{文化的|ぶんかてき}な{面|めん}について{言|い}えるようになります。'),
 reading=('Vem är jag här?', [
  'Kenji har bott i Sverige i ett år. Han tänker ofta på sin identitet. Är han japan, svensk eller lite av båda?',
  'Karin säger att det är vanligt. När en individ flyttar till ett nytt land ändras mycket. Det finns kulturella saker, som mat och fester. Det finns sociala saker, som nya vänner. Och det finns ekonomiska saker, som hyra och jobb.',
  '– Man behöver inte välja, säger Karin. Man kan vara både och. Kenji tycker om tanken. Han känner sig som hemma i två länder.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur länge har Kenji bott i Sverige?', ['Ett år', 'Två år', 'En månad', 'Fem år'], 0,
   'Kenji har bott i Sverige i ett år.', 'ケンジはスウェーデンに1{年|ねん}{住|す}んでいます。'),
  ('c', 'q2', 'usage', 'Vilken sak är ekonomisk, enligt Karin?', ['Hyra och jobb', 'Mat och fester', 'Nya vänner', 'Språket'], 0,
   'Och det finns ekonomiska saker, som hyra och jobb.', '{家賃|やちん}や{仕事|しごと}は{経済的|けいざいてき}なことです。'),
  ('t', 'q3', 'detail', 'Karin säger att man måste välja ett land.', False,
   '– Man behöver inte välja, säger Karin.', '{選|えら}ぶ{必要|ひつよう}はないとカリンは{言|い}います。'),
  ('t', 'q4', 'inference', 'Kenji känner sig hemma både i Japan och i Sverige.', True,
   'Han känner sig som hemma i två länder.', 'ケンジは{二|ふた}つの{国|くに}で{家|いえ}にいるように{感|かん}じています。')],
 conv=('Ni pratar om att bo i ett nytt land.', [
  'Har din identitet ändrats sedan du kom hit?',
  'Vilka kulturella skillnader märker du mest?',
  'Vilka sociala och ekonomiska saker är svåra för nya i ett land?']))

T['m.normer-och-institutioner'] = dict(
 title=('Normer och institutioner', '{規範|きはん}と{社会|しゃかい}の{機関|きかん}'),
 desc=('Du lär dig beskriva vad som håller ihop ett samhälle, alltså de regler och värderingar människor delar och de organisationer och aktörer som påverkar hur det fungerar.',
       '{社会|しゃかい}をまとめているものについて{話|はな}す{方法|ほうほう}を{学|まな}びます。{規範|きはん}や{価値観|かちかん}、{組織|そしき}や{機関|きかん}、そして{影響|えいきょう}を{与|あた}える{参加者|さんかしゃ}について{言|い}えるようになります。'),
 reading=('Skor i hallen', [
  'Ali är på middag hos en svensk familj. Alla tar av sig skorna i hallen. Det är en norm i Sverige, precis som i Japan.',
  'Efter maten pratar de om vad som är viktigt i ett samhälle. Pappan tycker att människors värderingar betyder mest. Mamman tycker att institutioner som skolan och polisen är viktigast.',
  'Ali tänker på sin egen stad. Där är en organisation för unga en viktig aktör. Den hjälper nya i landet att hitta jobb och vänner. – Alla delar behövs, säger han.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad gör alla i hallen?', ['Tar av sig skorna', 'Tar av sig jackan', 'Tvättar händerna', 'Säger hej'], 0,
   'Alla tar av sig skorna i hallen.', 'みんな{玄関|げんかん}で{靴|くつ}を{脱|ぬ}ぎます。'),
  ('c', 'q2', 'detail', 'Vad tycker mamman är viktigast?', ['Institutioner som skolan och polisen', 'Människors värderingar', 'Pengar', 'Familjen'], 0,
   'Mamman tycker att institutioner som skolan och polisen är viktigast.', '{母親|ははおや}は、{学校|がっこう}や{警察|けいさつ}などの{機関|きかん}がいちばん{大切|たいせつ}だと{思|おも}っています。'),
  ('t', 'q3', 'usage', 'Att ta av sig skorna är en norm både i Sverige och i Japan.', True,
   'Det är en norm i Sverige, precis som i Japan.', 'それは{日本|にほん}と{同|おな}じように、スウェーデンでも{社会的|しゃかいてき}なきまりです。'),
  ('t', 'q4', 'inference', 'Ali tycker att bara en del av samhället behövs.', False,
   '– Alla delar behövs, säger han.', 'すべての{部分|ぶぶん}が{必要|ひつよう}だとアリは{言|い}います。')],
 conv=('Ni pratar om vad som är viktigt i ett samhälle.', [
  'Vilka normer är lika i Sverige och i Japan?',
  'Vilka värderingar är viktiga för dig?',
  'Vilken organisation eller institution litar du mest på?']))
