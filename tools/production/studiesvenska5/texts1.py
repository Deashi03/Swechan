# Etapp 11c: texterna för femordsmodulerna 1–14 (Beskriva och förklara). Format: se apply.py.
# Frågor: ('c', id, fokus, fråga, alternativ, rätt index, förklaring sv, förklaring ja) eller
#         ('t', id, fokus, påstående, sant?, förklaring sv, förklaring ja). Förklaringen citerar texten.
T = {}

T['m.definiera-och-beskriva'] = dict(
 title=('Definiera och beskriva', '{定義|ていぎ}と{描写|びょうしゃ}'),
 desc=('Hur man säger exakt vad ett ord betyder: att definiera ett begrepp, att skriva en beskrivning och att använda en term på samma sätt i hela texten.',
       '{言葉|ことば}の{意味|いみ}を{正確|せいかく}に{言|い}う{方法|ほうほう}を{学|まな}びます。{概念|がいねん}を{定義|ていぎ}すること、{説明|せつめい}を{書|か}くこと、そして{一|ひと}つの{用語|ようご}を{文章|ぶんしょう}{全体|ぜんたい}で{同|おな}じ{意味|いみ}で{使|つか}うことがわかります。'),
 reading=('Vad är frihet?', [
  'Kenji och Sara läser en text till kursen. I texten står det mycket om frihet. – Vad innebär det ordet? frågar Kenji. – Det är ett svårt begrepp, säger Sara. Alla tror att de vet vad det betyder, men ingen kan säga det exakt.',
  'På lektionen ber Karin dem att definiera frihet. Kenji skriver en kort beskrivning: frihet är när man kan välja själv. Sara tycker att beskrivningen är bra, men lite för enkel.',
  '– När ni skriver en text på universitetet måste ni vara tydliga, säger Karin. En term ska ha samma betydelse i hela texten. Annars förstår ingen vad ni menar.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad står det mycket om i texten som Kenji och Sara läser?', ['Frihet', 'Pengar', 'Kärlek', 'Mat'], 0,
   'I texten står det mycket om frihet.', 'その{文章|ぶんしょう}には{自由|じゆう}のことがたくさん{書|か}いてあります。'),
  ('c', 'q2', 'usage', 'Vad gör man när man definierar ett ord?', ['Man säger exakt vad ordet betyder', 'Man skriver ordet många gånger', 'Man hittar ett nytt ord', 'Man läser ordet högt'], 0,
   'Alla tror att de vet vad det betyder, men ingen kan säga det exakt.', '{定義|ていぎ}するとは、{言葉|ことば}の{意味|いみ}を{正確|せいかく}に{言|い}うことです。'),
  ('t', 'q3', 'detail', 'Sara tycker att Kenjis beskrivning är lite för enkel.', True,
   'Sara tycker att beskrivningen är bra, men lite för enkel.', 'サラは、ケンジの{説明|せつめい}はいいけれど、{少|すこ}し{簡単|かんたん}すぎると{思|おも}っています。'),
  ('t', 'q4', 'inference', 'Karin tycker att en term kan ha olika betydelser i samma text.', False,
   'En term ska ha samma betydelse i hela texten.', '{一|ひと}つの{用語|ようご}は{文章|ぶんしょう}{全体|ぜんたい}で{同|おな}じ{意味|いみ}でなければなりません。')],
 conv=('Du ska förklara ett svårt ord för en kompis.', [
  'Vilket begrepp är svårt att definiera, tycker du?',
  'Hur skulle du beskriva ordet frihet?',
  'Vad innebär det för dig att vara student?']))

T['m.sa-kallad-och-det-vill-saga'] = dict(
 title=('Så kallad och det vill säga', '「いわゆる」と「すなわち」'),
 desc=('Hur man gör en definition tydligare: att säga samma sak med andra ord, att visa vad ett namn gäller och att ange vilka kriterier som måste gälla.',
       '{定義|ていぎ}をもっとわかりやすくする{方法|ほうほう}を{学|まな}びます。{同|おな}じことを{別|べつ}の{言葉|ことば}で{言|い}うこと、ある{名前|なまえ}が{何|なに}を{指|さ}すかを{示|しめ}すこと、そしてどんな{基準|きじゅん}が{必要|ひつよう}かを{述|の}べることがわかります。'),
 reading=('En så kallad bra vän', [
  'Ali ska skriva om vänskap. Han börjar så här: En så kallad bra vän är en person som man kan lita på. Karin läser och frågar: – Vad avser du med att lita på?',
  '– Att vännen hjälper mig när jag har problem, det vill säga när livet är svårt, svarar Ali. Karin föreslår att han skriver ner några kriterier. En bra vän lyssnar, kommer ihåg vad man har sagt och säger sanningen.',
  'Ali tycker att kriterierna är bra. – De tre sakerna utgör tillsammans det jag menar med en bra vän, säger han. Nu vet den som läser vad jag menar.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad ska Ali skriva om?', ['Vänskap', 'Familjen', 'Skolan', 'Sitt jobb'], 0,
   'Ali ska skriva om vänskap.', 'アリは{友情|ゆうじょう}について{書|か}きます。'),
  ('c', 'q2', 'usage', 'Varför säger Ali ”det vill säga”?', ['För att säga samma sak med andra ord', 'För att börja en ny text', 'För att fråga Karin', 'För att visa att han inte vet'], 0,
   '– Att vännen hjälper mig när jag har problem, det vill säga när livet är svårt, svarar Ali.', '「det vill säga」は、{同|おな}じことを{別|べつ}の{言葉|ことば}で{言|い}うときに{使|つか}います。'),
  ('t', 'q3', 'detail', 'Enligt Alis kriterier säger en bra vän sanningen.', True,
   'En bra vän lyssnar, kommer ihåg vad man har sagt och säger sanningen.', 'よい{友|とも}だちは{本当|ほんとう}のことを{言|い}います。'),
  ('t', 'q4', 'inference', 'Ali tycker att ett enda kriterium räcker.', False,
   '– De tre sakerna utgör tillsammans det jag menar med en bra vän, säger han.', 'アリは、{三|みっ}つの{基準|きじゅん}を{合|あ}わせて{定義|ていぎ}にしています。')],
 conv=('Ni pratar om vad en bra vän är.', [
  'Vilka kriterier har du för en bra vän?',
  'Vad avser man med ordet vänskap, tycker du?',
  'Förklara ett svårt ord med ”det vill säga”.']))

T['m.delar-och-helhet'] = dict(
 title=('Delar och helhet', '{部分|ぶぶん}と{全体|ぜんたい}'),
 desc=('Du lär dig beskriva hur en kurs eller en text är uppbyggd, från helheten ner till de enskilda delarna, och säga hur stor den är.',
       '{講座|こうざ}や{文章|ぶんしょう}が{何|なに}からできているかを{話|はな}す{方法|ほうほう}を{学|まな}びます。{全体|ぜんたい}と{部分|ぶぶん}、{内容|ないよう}、{構成|こうせい}、そしてその{大|おお}きさについて{言|い}えるようになります。'),
 reading=('En ny kurs', [
  'Kenji läser om en ny kurs i svenska. Kursen omfattar tio veckor och har tre delar: läsa, skriva och tala. I kursen ingår också två resor till Stockholm.',
  'Kenji tycker att innehållet låter intressant. Det finns många texter om livet i Sverige. Han tycker också om kursens struktur. Varje vecka börjar med en text och slutar med ett kort samtal i grupp.',
  '– Delarna är bra var för sig, säger Kenji till Sara. Men det är helheten som gör kursen bra. Allt hänger ihop.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur lång är kursen?', ['Tio veckor', 'Tre veckor', 'Två veckor', 'Ett år'], 0,
   'Kursen omfattar tio veckor och har tre delar: läsa, skriva och tala.', 'その{講座|こうざ}は10{週間|しゅうかん}です。'),
  ('c', 'q2', 'detail', 'Vad ingår också i kursen?', ['Två resor till Stockholm', 'En resa till Japan', 'Ett prov varje dag', 'Mat i skolan'], 0,
   'I kursen ingår också två resor till Stockholm.', 'ストックホルムへの{旅行|りょこう}も2{回|かい}{含|ふく}まれています。'),
  ('t', 'q3', 'detail', 'Varje vecka börjar med ett samtal i grupp.', False,
   'Varje vecka börjar med en text och slutar med ett kort samtal i grupp.', '{毎週|まいしゅう}、{文章|ぶんしょう}で{始|はじ}まり、グループでの{短|みじか}い{会話|かいわ}で{終|お}わります。'),
  ('t', 'q4', 'inference', 'Kenji tycker att delarna hänger ihop.', True,
   'Allt hänger ihop.', 'ケンジは、すべてがつながっていると{思|おも}っています。')],
 conv=('Ni berättar om en kurs som ni har gått.', [
  'Vad var innehållet i kursen?',
  'Vilka delar ingick i kursen?',
  'Var helheten bättre än delarna? Varför?']))

T['m.enskilda-och-samtliga'] = dict(
 title=('Enskilda och samtliga', '{個々|ここ}と{全員|ぜんいん}'),
 desc=('Hur man skiljer mellan alla och en enda: att tala om samtliga, om den enskilda och om de övriga, och att ta upp en sak från flera sidor.',
       '「すべて」と「{一|ひと}つだけ」を{区別|くべつ}して{話|はな}す{方法|ほうほう}を{学|まな}びます。{全員|ぜんいん}、{個人|こじん}、{残|のこ}りの{人|ひと}について{話|はな}すこと、そして{一|ひと}つのことをいくつかの{側面|そくめん}から{考|かんが}えることがわかります。'),
 reading=('Ett möte i gruppen', [
  'Samtliga studenter i gruppen ska skriva en text om att bo i Sverige. Karin säger att de ska tänka på flera aspekter, dels pengar, dels språket.',
  'Sara skriver om pengar. Ali tar språket. De övriga i gruppen får välja själva. Kenji vill skriva om den enskilda studenten och hur det känns att komma till ett nytt land.',
  '– Bra, säger Karin. Varje enskild del ska vara kort. Men tillsammans visar de många sidor av samma sak. Alla i gruppen är glada. Nu vet samtliga vad de ska göra.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad ska texten vara om?', ['Att bo i Sverige', 'Att laga mat', 'Att resa till Japan', 'Att köpa en bil'], 0,
   'Samtliga studenter i gruppen ska skriva en text om att bo i Sverige.', 'スウェーデンに{住|す}むことについてです。'),
  ('c', 'q2', 'detail', 'Vem skriver om språket?', ['Ali', 'Sara', 'Kenji', 'Karin'], 0,
   'Ali tar språket.', 'アリが{言葉|ことば}について{書|か}きます。'),
  ('t', 'q3', 'detail', 'De övriga i gruppen får välja vad de skriver om.', True,
   'De övriga i gruppen får välja själva.', 'ほかの{人|ひと}たちは{自分|じぶん}で{選|えら}べます。'),
  ('t', 'q4', 'inference', 'Karin vill att varje del ska vara lång.', False,
   'Varje enskild del ska vara kort.', '{一|ひと}つ{一|ひと}つの{部分|ぶぶん}は{短|みじか}くなければなりません。')],
 conv=('Ni planerar en text om livet som student.', [
  'Vilka aspekter av studentlivet är viktigast?',
  'Vad är svårt för den enskilda studenten?',
  'Vad tycker samtliga i er grupp är bra med att studera?']))

T['m.exempel-och-precisering'] = dict(
 title=('Exempel och precisering', '{例|れい}と{明確化|めいかくか}'),
 desc=('Hur man ger exempel och visar vad som är viktigast: att nämna några av flera saker, att peka ut det främsta och att förklara varför.',
       '{例|れい}を{挙|あ}げ、いちばん{大切|たいせつ}なことを{示|しめ}す{方法|ほうほう}を{学|まな}びます。たくさんある{中|なか}からいくつかを{挙|あ}げること、{主|おも}なものを{指|さ}し{示|しめ}すこと、そして{理由|りゆう}を{説明|せつめい}することがわかります。'),
 reading=('Varför Uppsala?', [
  'Karin frågar studenterna varför de valde Uppsala. Kenji svarar först. – Jag valde staden främst för universitetet. Det är nämligen ett av de äldsta i Norden.',
  'Sara kommer från Uppsala. Hon tycker om staden, bland annat för att den är grön och lugn. – Man kan exempelvis cykla överallt, säger hon.',
  'Ali tänker länge. – Jag kom framför allt för min familj, säger han. Min bror bor här. Karin skriver alla svar på ett stort papper på väggen. De flesta valde staden för universitetet.']),
 questions=[
  ('c', 'q1', 'detail', 'Varför valde Kenji Uppsala?', ['Främst för universitetet', 'För sin familj', 'För att det är billigt', 'För att hans bror bor där'], 0,
   '– Jag valde staden främst för universitetet.', 'ケンジは{主|おも}に{大学|だいがく}のためにその{町|まち}を{選|えら}びました。'),
  ('c', 'q2', 'usage', 'Vad säger Sara att man exempelvis kan göra i Uppsala?', ['Cykla överallt', 'Åka båt', 'Bada i havet', 'Spela fotboll'], 0,
   '– Man kan exempelvis cykla överallt, säger hon.', 'たとえば、どこへでも{自転車|じてんしゃ}で{行|い}けます。'),
  ('t', 'q3', 'detail', 'Ali kom till Uppsala framför allt för sin familj.', True,
   '– Jag kom framför allt för min familj, säger han.', 'アリはとりわけ{家族|かぞく}のために{来|き}ました。'),
  ('t', 'q4', 'inference', 'De flesta studenter valde Uppsala för att staden är grön.', False,
   'De flesta valde staden för universitetet.', 'ほとんどの{人|ひと}は{大学|だいがく}のためにその{町|まち}を{選|えら}びました。')],
 conv=('Ni berättar varför ni bor där ni bor.', [
  'Varför valde du din stad, främst?',
  'Vad kan man exempelvis göra där på helgen?',
  'Vad tycker du framför allt om i din stad?']))

T['m.konkret-och-allmant'] = dict(
 title=('Konkret och allmänt', '{具体的|ぐたいてき}と{一般的|いっぱんてき}'),
 desc=('Hur man går från det allmänna till det konkreta: att säga vad som gäller generellt, att ta upp ett specifikt fall och att ge exempel.',
       '{一般的|いっぱんてき}なことから{具体的|ぐたいてき}なことへ{進|すす}む{方法|ほうほう}を{学|まな}びます。{全体|ぜんたい}に{当|あ}てはまることを{言|い}うこと、{特定|とくてい}の{例|れい}を{取|と}り{上|あ}げること、そして{例|れい}を{挙|あ}げることがわかります。'),
 reading=('Ge ett konkret exempel', [
  'Kenji har skrivit en text om svensk mat. Den börjar med en allmän mening: Svenskar dricker mycket kaffe. Karin säger att det är en bra början, men för generell.',
  '– Ge ett konkret exempel, säger hon. Kenji skriver om hur man träffar vänner och dricker kaffe och äter något sött. Han lägger också till ett mer specifikt fall: hans svenska värd dricker fem koppar kaffe varje dag.',
  'Till sist skriver han om andra saker som svenskar dricker, såsom te och mjölk. Nu förstår den som läser vad han menar. Karin tycker att texten har blivit mycket bättre.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad har Kenji skrivit om?', ['Svensk mat', 'Svensk musik', 'Svenska städer', 'Svenska skolor'], 0,
   'Kenji har skrivit en text om svensk mat.', 'ケンジはスウェーデンの{食|た}べ{物|もの}について{書|か}きました。'),
  ('c', 'q2', 'usage', 'Vad tycker Karin om den första meningen?', ['Den är för generell', 'Den är för lång', 'Den är fel', 'Den är för konkret'], 0,
   'Karin säger att det är en bra början, men för generell.', 'カリンは、いい{始|はじ}まりだけれど{一般的|いっぱんてき}すぎると{言|い}います。'),
  ('t', 'q3', 'detail', 'Kenjis värd dricker fem koppar kaffe varje dag.', True,
   'Han lägger också till ett mer specifikt fall: hans svenska värd dricker fem koppar kaffe varje dag.', 'ケンジのホストは{毎日|まいにち}コーヒーを5{杯|はい}{飲|の}みます。'),
  ('t', 'q4', 'inference', 'Texten blir sämre när Kenji ger exempel.', False,
   'Karin tycker att texten har blivit mycket bättre.', 'カリンは、{文章|ぶんしょう}がずっとよくなったと{思|おも}っています。')],
 conv=('Ni beskriver maten i era hemländer.', [
  'Säg något allmänt om maten i Japan.',
  'Ge sedan ett konkret exempel.',
  'Vilka rätter, såsom sushi eller ramen, äter man ofta?']))

T['m.mangd-och-omfattning'] = dict(
 title=('Mängd och omfattning', '{量|りょう}と{規模|きぼ}'),
 desc=('Hur man talar om hur mycket och hur stort något är: att ange en andel, att säga i vilken grad något gäller och att beskriva något som ökar eller är begränsat.',
       'どのくらいの{量|りょう}か、どのくらいの{大|おお}きさかを{話|はな}す{方法|ほうほう}を{学|まな}びます。{割合|わりあい}を{言|い}うこと、どの{程度|ていど}{当|あ}てはまるかを{言|い}うこと、そして{増|ふ}えたものや{限|かぎ}られたものを{説明|せつめい}することがわかります。'),
 reading=('Studenter som arbetar', [
  'Sara läser en lång text i tidningen om studenter i Sverige. Andelen studenter som också arbetar är nästan 60 procent. Många har ett jobb på kvällen eller på helgen.',
  'Texten är omfattande. Den visar att arbetet i hög grad påverkar hur mycket studenterna lär sig. Den som arbetar mycket har begränsad tid för att läsa och sova.',
  'Samtidigt finns det en ökad oro för pengar bland unga. – Jag förstår det, säger Sara. Det är dyrt att bo i en stor stad. Men hon vill inte arbeta för mycket under terminen.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur stor är andelen studenter som arbetar?', ['Nästan 60 procent', 'Nästan 10 procent', 'Nästan 90 procent', 'Hälften'], 0,
   'Andelen studenter som också arbetar är nästan 60 procent.', '{勉強|べんきょう}しながら{働|はたら}く{学生|がくせい}の{割合|わりあい}は60パーセント{近|ちか}くです。'),
  ('c', 'q2', 'usage', 'Vad har den som arbetar mycket?', ['Begränsad tid för att läsa och sova', 'Mer tid för att läsa', 'Ett nytt rum', 'Fler kurser'], 0,
   'Den som arbetar mycket har begränsad tid för att läsa och sova.', 'たくさん{働|はたら}く{人|ひと}は、{読|よ}んだり{寝|ね}たりする{時間|じかん}が{限|かぎ}られています。'),
  ('t', 'q3', 'detail', 'Texten i tidningen är kort.', False,
   'Texten är omfattande.', 'その{記事|きじ}は{大|おお}がかりなものです。'),
  ('t', 'q4', 'inference', 'Unga oroar sig mer för pengar än förut.', True,
   'Samtidigt finns det en ökad oro för pengar bland unga.', '{若|わか}い{人|ひと}たちの{間|あいだ}で、お{金|かね}への{心配|しんぱい}が{増|ふ}えています。')],
 conv=('Ni pratar om studier och arbete.', [
  'Hur stor andel av dina vänner arbetar vid sidan av studierna?',
  'Har du begränsad tid för något du vill göra?',
  'Påverkar ett jobb studierna i hög grad, tycker du?']))

T['m.i-viss-utstrackning'] = dict(
 title=('I viss utsträckning', 'ある{程度|ていど}まで'),
 desc=('Hur man gör ett påstående mindre eller mer exakt: att säga i vilken utsträckning något gäller, att det bara gäller en del och att något kommer till.',
       '{主張|しゅちょう}をもっと{正確|せいかく}にする{方法|ほうほう}を{学|まな}びます。どの{程度|ていど}{当|あ}てはまるかを{言|い}うこと、{一部|いちぶ}だけに{当|あ}てはまると{言|い}うこと、そして{何|なに}かが{加|くわ}わることを{言|い}うことがわかります。'),
 reading=('Bara en del av sanningen', [
  'Ali har läst en artikel om studenter som arbetar. Där står det att de flesta arbetar enbart för att få pengar. Ali tror inte på det.',
  '– Det stämmer bara i viss utsträckning, säger han. Jag arbetar också för att lära mig svenska. Kenji håller med. Han har endast arbetat i tre månader, men han kan redan många nya ord.',
  'Sara har ytterligare ett svar. Hon får träffa nya människor på jobbet. Studenterna tycker att artikeln är relativt bra. Men den säger inte allt.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad står det i artikeln?', ['De flesta arbetar enbart för att få pengar', 'De flesta arbetar för att lära sig svenska', 'Inga studenter arbetar', 'Studenter arbetar för mycket'], 0,
   'Där står det att de flesta arbetar enbart för att få pengar.', 'ほとんどの{学生|がくせい}はお{金|かね}のためだけに{働|はたら}いていると{書|か}いてあります。'),
  ('c', 'q2', 'detail', 'Hur länge har Kenji arbetat?', ['Endast i tre månader', 'I tre år', 'I ett år', 'I en vecka'], 0,
   'Han har endast arbetat i tre månader, men han kan redan många nya ord.', 'ケンジは3か{月|げつ}だけ{働|はたら}いています。'),
  ('t', 'q3', 'detail', 'Sara arbetar också för att träffa nya människor.', True,
   'Hon får träffa nya människor på jobbet.', 'サラは{仕事|しごと}で{新|あたら}しい{人|ひと}に{会|あ}えます。'),
  ('t', 'q4', 'inference', 'Studenterna tycker att artikeln säger allt om saken.', False,
   'Men den säger inte allt.', 'でも、その{記事|きじ}はすべてを{言|い}っているわけではありません。')],
 conv=('Ni pratar om varför man arbetar.', [
  'Arbetar man enbart för att få pengar? Varför eller varför inte?',
  'Har du ytterligare ett skäl att arbeta eller studera?',
  'I vilken utsträckning stämmer det du läser på nätet?']))

T['m.ordning-i-en-text'] = dict(
 title=('Ordning i en text', '{文章|ぶんしょう}の{順序|じゅんじょ}'),
 desc=('Hur man visar ordningen i en text eller ett tal: vad som kommer i början, vad som följer efter och hur man avslutar och sammanfattar.',
       '{文章|ぶんしょう}やスピーチの{順序|じゅんじょ}を{示|しめ}す{方法|ほうほう}を{学|まな}びます。{最初|さいしょ}に{何|なに}が{来|く}るか、そのあとに{何|なに}が{続|つづ}くか、そしてどのように{締|し}めくくり、まとめるかがわかります。'),
 reading=('Ett tal på fem minuter', [
  'Kenji ska hålla ett kort tal om Japan inför klassen. Han planerar talet noga. Inledningsvis vill han berätta var han kommer ifrån. Därefter ska han visa några bilder från sin stad.',
  'Slutligen vill han säga något om skolan i Japan. Men Karin säger att det saknas ett slut. – Avslutningsvis måste du säga det viktigaste en gång till, säger hon.',
  'Kenji skriver en sista mening: Sammanfattningsvis är Japan och Sverige olika, men människorna är lika snälla. Nu är talet klart, och han känner sig lugn.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad vill Kenji göra inledningsvis?', ['Berätta var han kommer ifrån', 'Visa bilder', 'Tala om skolan', 'Ställa frågor'], 0,
   'Inledningsvis vill han berätta var han kommer ifrån.', 'はじめに、どこから{来|き}たかを{話|はな}したいと{思|おも}っています。'),
  ('c', 'q2', 'detail', 'Vad ska han göra därefter?', ['Visa några bilder från sin stad', 'Läsa en bok', 'Sjunga en sång', 'Avsluta talet'], 0,
   'Därefter ska han visa några bilder från sin stad.', 'そのあとで、{自分|じぶん}の{町|まち}の{写真|しゃしん}を{見|み}せます。'),
  ('t', 'q3', 'usage', 'Karin tycker att talet behöver ett slut.', True,
   'Men Karin säger att det saknas ett slut.', 'カリンは、{終|お}わりの{部分|ぶぶん}がないと{言|い}っています。'),
  ('t', 'q4', 'inference', 'I den sista meningen säger Kenji att människorna i länderna är olika.', False,
   'Sammanfattningsvis är Japan och Sverige olika, men människorna är lika snälla.', '{国|くに}は{違|ちが}っても、{人|ひと}は{同|おな}じように{親切|しんせつ}だと{言|い}っています。')],
 conv=('Du ska planera ett kort tal om ditt hemland.', [
  'Vad vill du säga inledningsvis?',
  'Vad kommer därefter, och vad säger du slutligen?',
  'Hur skulle du avsluta talet med en mening som börjar med ”sammanfattningsvis”?']))

T['m.ovan-och-nedan'] = dict(
 title=('Ovan och nedan', '{上記|じょうき}と{下記|かき}'),
 desc=('Hur man hänvisar till andra ställen i en text: till det som står ovan och nedan, till föregående och följande del, och till det som gäller nu.',
       '{文章|ぶんしょう}の{別|べつ}の{部分|ぶぶん}を{指|さ}す{方法|ほうほう}を{学|まな}びます。{上|うえ}や{下|した}に{書|か}いてあること、{前|まえ}と{次|つぎ}の{部分|ぶぶん}、そして{今|いま}{当|あ}てはまることについて{言|い}えるようになります。'),
 reading=('Ett mejl om kursen', [
  'Sara får ett mejl från Karin. Det börjar så här: Hej! Här kommer information om kursen. Den nuvarande planen gäller till maj. Läs tiderna nedan.',
  'Längre ner i mejlet står det: Som jag skrev ovan börjar vi i januari. Under föregående kurs hade vi bara en lektion i veckan. Nu blir det två. Ta med följande saker till den första lektionen: en penna, ett papper och boken.',
  'Sara läser mejlet två gånger. Hon tycker att det är lätt att hitta rätt, eftersom allt har sin plats.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur länge gäller den nuvarande planen?', ['Till maj', 'Till januari', 'Hela året', 'En vecka'], 0,
   'Den nuvarande planen gäller till maj.', '{今|いま}の{計画|けいかく}は5{月|がつ}まで{有効|ゆうこう}です。'),
  ('c', 'q2', 'usage', 'Var i mejlet står tiderna?', ['Nedan, längre ner i mejlet', 'Ovan, i början', 'I ett annat mejl', 'I boken'], 0,
   'Läs tiderna nedan.', '{時間|じかん}は{下|した}に{書|か}いてあります。'),
  ('t', 'q3', 'detail', 'Under föregående kurs hade de två lektioner i veckan.', False,
   'Under föregående kurs hade vi bara en lektion i veckan.', '{前|まえ}の{講座|こうざ}は{週|しゅう}に1{回|かい}だけでした。'),
  ('t', 'q4', 'detail', 'Sara ska ta med en penna till den första lektionen.', True,
   'Ta med följande saker till den första lektionen: en penna, ett papper och boken.', '{最初|さいしょ}の{授業|じゅぎょう}にはペンを{持|も}っていきます。')],
 conv=('Du skriver ett mejl till dina kursvänner.', [
  'Vad står i din nuvarande plan för veckan?',
  'Hur skriver du när du hänvisar till något längre ner i mejlet?',
  'Vad hände under föregående vecka?']))

T['m.forklara-och-tolka'] = dict(
 title=('Förklara och tolka', '{説明|せつめい}と{解釈|かいしゃく}'),
 desc=('Hur man talar om vad något betyder: att ge en förklaring, att tolka en text och att säga hur man har uppfattat den.',
       '{何|なに}かの{意味|いみ}について{話|はな}す{方法|ほうほう}を{学|まな}びます。{説明|せつめい}をすること、{文章|ぶんしょう}を{解釈|かいしゃく}すること、そして{自分|じぶん}がどう{受|う}け{取|と}ったかを{言|い}うことがわかります。'),
 reading=('En sång på lektionen', [
  'Karin spelar en kort sång för klassen. Den handlar om en båt som lämnar en ö. – Hur tolkar ni sången? frågar hon.',
  'Ali uppfattar sången som sorglig. Hans tolkning är att någon lämnar sitt land för alltid. Sara har en annan förklaring. Hon tror att sången handlar om att bli vuxen och lämna sina föräldrar.',
  '– Båda kan vara rätt, säger Karin. En sång kan ha mer än en innebörd. Det viktiga är att ni kan visa i texten varför ni tänker så.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad handlar sången om?', ['En båt som lämnar en ö', 'En fågel som flyger', 'En stad på natten', 'En sommar på landet'], 0,
   'Den handlar om en båt som lämnar en ö.', '{島|しま}を{離|はな}れる{船|ふね}についての{歌|うた}です。'),
  ('c', 'q2', 'detail', 'Hur tolkar Ali sången?', ['Att någon lämnar sitt land för alltid', 'Att någon blir vuxen', 'Att någon reser på semester', 'Att någon kommer hem'], 0,
   'Hans tolkning är att någon lämnar sitt land för alltid.', 'アリは、だれかが{永遠|えいえん}に{自分|じぶん}の{国|くに}を{離|はな}れると{解釈|かいしゃく}しています。'),
  ('t', 'q3', 'detail', 'Sara och Ali har samma förklaring till sången.', False,
   'Sara har en annan förklaring.', 'サラは{別|べつ}の{説明|せつめい}をしています。'),
  ('t', 'q4', 'inference', 'Karin tycker att en sång bara kan betyda en sak.', False,
   'En sång kan ha mer än en innebörd.', '{歌|うた}には{二|ふた}つ{以上|いじょう}の{意味|いみ}がありえます。')],
 conv=('Ni pratar om en sång som ni tycker om.', [
  'Vad handlar den om, och hur tolkar du den?',
  'Hur uppfattade du den första gången?',
  'Kan den ha en annan innebörd för någon annan?']))

T['m.perspektiv-och-utgangspunkt'] = dict(
 title=('Perspektiv och utgångspunkt', '{視点|してん}と{出発点|しゅっぱつてん}'),
 desc=('Hur man talar om sätt att se på något: att ha en uppfattning, att utgå från något, att byta perspektiv och att se att bilden i huvudet kan vara fel.',
       'ものの{見方|みかた}について{話|はな}す{方法|ほうほう}を{学|まな}びます。{意見|いけん}を{持|も}つこと、{何|なに}かをもとに{考|かんが}えること、{視点|してん}を{変|か}えること、そして{頭|あたま}の{中|なか}のイメージが{違|ちが}うかもしれないと{気|き}づくことがわかります。'),
 reading=('Sverige på riktigt', [
  'Innan Kenji kom till Sverige hade han en föreställning om landet. Han trodde att det var kallt och mörkt hela året. Den uppfattningen ändrades snabbt. Sommaren i Uppsala var varm och ljus.',
  'På lektionen pratar klassen om bilder av andra länder. Karin säger att vår utgångspunkt ofta är vårt eget land. Vi ser på andra utifrån det vi redan känner.',
  '– Att bo här har gett mig ett nytt perspektiv, säger Kenji. Nu ser jag också Japan på ett annat sätt.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad trodde Kenji om Sverige innan han kom?', ['Att det var kallt och mörkt hela året', 'Att det var varmt hela året', 'Att det var dyrt', 'Att alla talade japanska'], 0,
   'Han trodde att det var kallt och mörkt hela året.', '{一年中|いちねんじゅう}{寒|さむ}くて{暗|くら}いと{思|おも}っていました。'),
  ('c', 'q2', 'usage', 'Vad är ofta vår utgångspunkt när vi ser på andra länder?', ['Vårt eget land', 'Böcker', 'Filmer', 'Andra studenter'], 0,
   'Karin säger att vår utgångspunkt ofta är vårt eget land.', '{私|わたし}たちの{出発点|しゅっぱつてん}は、たいてい{自分|じぶん}の{国|くに}です。'),
  ('t', 'q3', 'detail', 'Sommaren i Uppsala var kall.', False,
   'Sommaren i Uppsala var varm och ljus.', 'ウプサラの{夏|なつ}は{暖|あたた}かくて{明|あか}るかったです。'),
  ('t', 'q4', 'inference', 'Kenji ser nu sitt hemland på ett nytt sätt.', True,
   'Nu ser jag också Japan på ett annat sätt.', '{今|いま}は{日本|にほん}も{違|ちが}う{見方|みかた}で{見|み}ています。')],
 conv=('Ni pratar om bilder av andra länder.', [
  'Vilken föreställning hade du om Sverige innan du kom hit?',
  'Har din uppfattning ändrats? Hur?',
  'Ser du ditt eget land från ett nytt perspektiv nu?']))

T['m.teorier-och-modeller'] = dict(
 title=('Teorier och modeller', '{理論|りろん}とモデル'),
 desc=('Hur man talar om vetenskapligt arbete: om forskning, om en teori som förklarar något och om en modell som gör det lättare att förstå.',
       '{科学的|かがくてき}な{仕事|しごと}について{話|はな}す{方法|ほうほう}を{学|まな}びます。{研究|けんきゅう}、{何|なに}かを{説明|せつめい}する{理論|りろん}、そして{理解|りかい}を{助|たす}けるモデルについて{言|い}えるようになります。'),
 reading=('Hur lär man sig ett språk?', [
  'Sara läser om forskning om språk. Det finns en vetenskaplig teori om hur barn lär sig tala. Enligt teorin lär sig barn mest när de hör många ord varje dag.',
  'Boken är ganska teoretisk, och Sara tycker att den är svår. Men i en del av boken finns en modell som hjälper. Den visar språket som en trappa: först ljud, sedan ord och sist meningar.',
  '– Modellen är enkel, säger Sara till Kenji. Men den gör teorin lättare att förstå. Kenji tänker på hur han själv lär sig svenska.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad handlar teorin om?', ['Hur barn lär sig tala', 'Hur man lagar mat', 'Hur staden växer', 'Hur vädret ändras'], 0,
   'Det finns en vetenskaplig teori om hur barn lär sig tala.', '{子|こ}どもがどのように{話|はな}せるようになるかについての{理論|りろん}です。'),
  ('c', 'q2', 'detail', 'Hur visar modellen språket?', ['Som en trappa', 'Som ett träd', 'Som en flod', 'Som ett hus'], 0,
   'Den visar språket som en trappa: först ljud, sedan ord och sist meningar.', 'モデルは{言葉|ことば}を{階段|かいだん}のように{示|しめ}しています。'),
  ('t', 'q3', 'detail', 'Sara tycker att boken är lätt.', False,
   'Boken är ganska teoretisk, och Sara tycker att den är svår.', 'サラはその{本|ほん}が{難|むずか}しいと{思|おも}っています。'),
  ('t', 'q4', 'inference', 'Modellen hjälper Sara att förstå teorin.', True,
   'Men den gör teorin lättare att förstå.', 'モデルのおかげで{理論|りろん}がわかりやすくなります。')],
 conv=('Ni pratar om hur man lär sig ett språk.', [
  'Vilken teori har du om hur man lär sig svenska bäst?',
  'Tycker du om teoretiska kurser, eller vill du hellre göra saker?',
  'Rita en enkel modell av hur du lär dig nya ord.']))

T['m.hypotes-och-forutsattning'] = dict(
 title=('Hypotes och förutsättning', '{仮説|かせつ}と{前提条件|ぜんていじょうけん}'),
 desc=('Hur man talar om att pröva en idé: att ställa en hypotes, att se vad som krävs, att jämföra med verkligheten och att vara öppen för svaret.',
       'あるアイデアを{確|たし}かめることについて{話|はな}す{方法|ほうほう}を{学|まな}びます。{仮説|かせつ}を{立|た}てること、{何|なに}が{必要|ひつよう}かを{見|み}ること、{現実|げんじつ}と{比|くら}べること、そして{答|こた}えに{対|たい}して{開|ひら}かれた{態度|たいど}でいることがわかります。'),
 reading=('Lär man sig mer på morgonen?', [
  'Ali och Sara ska göra ett litet test i klassen. Deras hypotes är att studenter lär sig fler ord på morgonen än på kvällen.',
  'En förutsättning är att alla får samma ord och lika lång tid. Principen är enkel: halva klassen läser på morgonen och den andra halvan på kvällen. Dagen efter får alla ett kort prov.',
  'Men verkligheten blev en annan. Det fanns ingen skillnad mellan grupperna. – Det gör inget, säger Karin. Det viktiga är ert förhållningssätt. Ni var öppna för svaret, och nu vet ni mer.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad är Ali och Saras hypotes?', ['Att man lär sig fler ord på morgonen', 'Att man lär sig fler ord på kvällen', 'Att prov är dåliga', 'Att alla kan lika många ord'], 0,
   'Deras hypotes är att studenter lär sig fler ord på morgonen än på kvällen.', '{学生|がくせい}は{夜|よる}より{朝|あさ}のほうが{多|おお}くの{単語|たんご}を{覚|おぼ}えるという{仮説|かせつ}です。'),
  ('c', 'q2', 'usage', 'Vad är en förutsättning för testet?', ['Att alla får samma ord och lika lång tid', 'Att alla läser på morgonen', 'Att ingen får ett prov', 'Att klassen är stor'], 0,
   'En förutsättning är att alla får samma ord och lika lång tid.', 'みんなが{同|おな}じ{単語|たんご}と{同|おな}じ{時間|じかん}をもらうことが{前提|ぜんてい}です。'),
  ('t', 'q3', 'detail', 'Gruppen som läste på morgonen kunde fler ord.', False,
   'Det fanns ingen skillnad mellan grupperna.', 'グループの{間|あいだ}に{違|ちが}いはありませんでした。'),
  ('t', 'q4', 'inference', 'Karin tycker att det var bra att de var öppna för svaret.', True,
   'Ni var öppna för svaret, och nu vet ni mer.', '{答|こた}えに{対|たい}して{開|ひら}かれた{態度|たいど}だったので、{前|まえ}より{多|おお}くのことがわかりました。')],
 conv=('Ni planerar ett litet test om att lära sig ord.', [
  'Vilken hypotes skulle du vilja pröva?',
  'Vilka förutsättningar måste finnas för att det ska bli rättvist?',
  'Har verkligheten någon gång varit annorlunda än du trodde?']))
