# Etapp 11c: texterna för femordsmodulerna 43–56 (I undervisningen). Format: se apply.py och texts1.py.
T = {}

T['m.instruktioner-i-uppgifter'] = dict(
 title=('Instruktioner i uppgifter', '{課題|かだい}の{指示|しじ}'),
 desc=('Hur man förstår vad en uppgift ber om: att besvara en fråga, att formulera sig själv, att redogöra för något och att motivera det man tycker.',
       '{課題|かだい}が{何|なに}を{求|もと}めているかを{理解|りかい}する{方法|ほうほう}を{学|まな}びます。{質問|しつもん}に{答|こた}えること、{自分|じぶん}の{言葉|ことば}で{表現|ひょうげん}すること、あることについて{説明|せつめい}すること、そして{自分|じぶん}の{考|かんが}えの{理由|りゆう}を{述|の}べることがわかります。'),
 reading=('Vad ska jag göra?', [
  'Kenji får sin första skriftliga uppgift. Han läser texten om uppgiften tre gånger. Där står det att han ska besvara två frågor om svenska fester.',
  'I den första frågan ska han redogöra för hur man firar midsommar. Han måste berätta i ordning vad som händer under dagen. I den andra frågan ska han motivera vilken fest han tycker bäst om.',
  'Sara ger honom ett råd. – Formulera svaren med egna ord, säger hon. Skriv inte bara av det som står i boken. Kenji börjar skriva samma kväll.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur många frågor ska Kenji besvara?', ['Två', 'En', 'Tre', 'Tio'], 0,
   'Där står det att han ska besvara två frågor om svenska fester.', '{二|ふた}つの{質問|しつもん}に{答|こた}えます。'),
  ('c', 'q2', 'usage', 'Vad betyder det att redogöra för midsommar?', ['Att berätta i ordning vad som händer', 'Att säga vad man tycker', 'Att rita en bild', 'Att fråga en vän'], 0,
   'Han måste berätta i ordning vad som händer under dagen.', '{一日|いちにち}の{中|なか}で{起|お}こることを{順番|じゅんばん}に{話|はな}さなければなりません。'),
  ('t', 'q3', 'usage', 'I den andra frågan ska Kenji förklara varför han tycker om en fest.', True,
   'I den andra frågan ska han motivera vilken fest han tycker bäst om.', '{二|ふた}つ{目|め}の{質問|しつもん}では、どの{祭|まつ}りがいちばん{好|す}きかの{理由|りゆう}を{説明|せつめい}します。'),
  ('t', 'q4', 'inference', 'Sara tycker att Kenji ska skriva av boken.', False,
   'Skriv inte bara av det som står i boken.', '{本|ほん}に{書|か}いてあることをそのまま{写|うつ}すだけではいけません。')],
 conv=('Du har fått en uppgift och pratar med en kurskamrat om den.', [
  'Hur skulle du redogöra för en fest i ditt hemland?',
  'Vilken fest tycker du bäst om? Motivera ditt svar.',
  'Vad är svårt när man ska formulera svar med egna ord?']))

T['m.utforligt-eller-kortfattat'] = dict(
 title=('Utförligt eller kortfattat', '{詳|くわ}しく、または{簡潔|かんけつ}に'),
 desc=('Hur man förstår hur mycket en uppgift vill ha: om svaret ska vara utförligt eller kortfattat, vilket omfång det ska ha, vad man ska utgå från och när man ska exemplifiera.',
       '{課題|かだい}がどのくらいの{分量|ぶんりょう}を{求|もと}めているかを{理解|りかい}する{方法|ほうほう}を{学|まな}びます。{答|こた}えを{詳|くわ}しく{書|か}くか{簡潔|かんけつ}に{書|か}くか、どのくらいの{長|なが}さにするか、{何|なに}をもとにするか、そしていつ{例|れい}を{挙|あ}げるかがわかります。'),
 reading=('Hur långt ska svaret vara?', [
  'Kenji läser resten av texten om uppgiften. Svaret på den första frågan ska vara utförligt. Han ska utgå från en text i boken och ta med många saker.',
  'Svaret på den andra frågan ska vara kortfattat, bara några meningar. Hela uppgiften ska ha ett omfång på två sidor.',
  'Längst ner står det också att han ska exemplifiera. Kenji frågar Karin vad det betyder. – Ge exempel som visar vad du menar, säger hon. Skriv till exempel om maten och sångerna. Nu vet Kenji vad han ska göra.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad ska Kenji utgå från i den första frågan?', ['En text i boken', 'En film', 'Ett samtal med Sara', 'En sida på nätet'], 0,
   'Han ska utgå från en text i boken och ta med många saker.', '{本|ほん}の{中|なか}の{文章|ぶんしょう}をもとにします。'),
  ('c', 'q2', 'detail', 'Vilket omfång ska hela uppgiften ha?', ['Två sidor', 'En sida', 'Tio sidor', 'Några meningar'], 0,
   'Hela uppgiften ska ha ett omfång på två sidor.', '{課題|かだい}{全体|ぜんたい}は2ページの{分量|ぶんりょう}です。'),
  ('t', 'q3', 'usage', 'Svaret på den andra frågan ska vara långt.', False,
   'Svaret på den andra frågan ska vara kortfattat, bara några meningar.', '{二|ふた}つ{目|め}の{答|こた}えは{簡潔|かんけつ}に、{数文|すうぶん}だけです。'),
  ('t', 'q4', 'usage', 'Att exemplifiera betyder att ge exempel.', True,
   '– Ge exempel som visar vad du menar, säger hon.', '{自分|じぶん}の{言|い}いたいことを{示|しめ}す{例|れい}を{挙|あ}げることです。')],
 conv=('Ni jämför två uppgifter.', [
  'Skriver du helst utförligt eller kortfattat?',
  'Hur exemplifierar man en idé på ett bra sätt?',
  'Vad gör du om en uppgift inte säger vilket omfång den ska ha?']))

T['m.forelasningens-sprak'] = dict(
 title=('Föreläsningens språk', '{講義|こうぎ}の{言葉|ことば}'),
 desc=('Hur man följer en föreläsning: att förstå när läraren ger en översikt, vilka avsnitt som kommer, vad som är övergripande och vad hon tar upp.',
       '{講義|こうぎ}についていく{方法|ほうほう}を{学|まな}びます。{先生|せんせい}が{全体像|ぜんたいぞう}を{示|しめ}すとき、どんな{部分|ぶぶん}が{続|つづ}くか、{何|なに}が{全体的|ぜんたいてき}なことか、そして{何|なに}を{取|と}り{上|あ}げるかがわかります。'),
 reading=('Den första föreläsningen', [
  'Kenji sitter i ett stort rum med hundra andra studenter. Det är hans första föreläsning. Läraren börjar med en översikt av hela kursen.',
  '– Kursen har tre avsnitt, säger hon. Det första handlar om språket, det andra om kulturen och det tredje om samhället. Den övergripande frågan är hur ett land förändras.',
  'Sedan säger hon att hon i dag ska ta upp språket. Kenji skriver ner allt han hör. Efteråt jämför han med Sara. Hon har skrivit mycket mindre, men hon har förstått det viktigaste.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur många studenter sitter i rummet?', ['Hundra andra studenter', 'Tio studenter', 'Tusen studenter', 'Bara Kenji och Sara'], 0,
   'Kenji sitter i ett stort rum med hundra andra studenter.', 'ケンジはほかの100{人|にん}の{学生|がくせい}と{大|おお}きなホールにいます。'),
  ('c', 'q2', 'detail', 'Vad är den övergripande frågan i kursen?', ['Hur ett land förändras', 'Hur man lagar mat', 'Hur man skriver ett mejl', 'Hur man läser snabbt'], 0,
   'Den övergripande frågan är hur ett land förändras.', '{全体的|ぜんたいてき}な{問|と}いは、{国|くに}がどのように{変|か}わるかです。'),
  ('t', 'q3', 'detail', 'Kursen har tre avsnitt.', True,
   '– Kursen har tre avsnitt, säger hon.', 'その{講座|こうざ}には{三|みっ}つの{部分|ぶぶん}があります。'),
  ('t', 'q4', 'inference', 'Sara har skrivit mer än Kenji.', False,
   'Hon har skrivit mycket mindre, men hon har förstått det viktigaste.', 'サラはずっと{少|すく}なく{書|か}きましたが、いちばん{大切|たいせつ}なことはわかっています。')],
 conv=('Ni pratar om föreläsningar.', [
  'Hur gör du anteckningar på en föreläsning?',
  'Varför är en översikt i början bra?',
  'Vad vill du att läraren ska ta upp på nästa föreläsning?']))

T['m.fokusera-och-aterkomma'] = dict(
 title=('Fokusera och återkomma', '{集中|しゅうちゅう}と{再|ふたた}び{取|と}り{上|あ}げること'),
 desc=('Hur man förstår hur läraren styr en föreläsning: när hon presenterar något, när hon bara berör en fråga, vad hon fokuserar på och vad hon återkommer till senare.',
       '{先生|せんせい}が{講義|こうぎ}をどのように{進|すす}めるかを{理解|りかい}する{方法|ほうほう}を{学|まな}びます。{何|なに}かを{発表|はっぴょう}するとき、{問題|もんだい}に{少|すこ}し{触|ふ}れるだけのとき、{何|なに}に{集中|しゅうちゅう}するか、そしてあとで{何|なに}に{戻|もど}るかがわかります。'),
 reading=('Resten av föreläsningen', [
  'Läraren presenterar ett diagram över hur många som talar svenska i världen. Hon berör också frågan om hur svenska låter i olika delar av landet, men bara kort. – Jag återkommer till det nästa vecka, säger hon.',
  'Kenji har svårt att fokusera efter en timme. Det är mycket svenska på en gång. Han tittar på Sara, som skriver ner ord.',
  'När läraren säger att fokus i dag är på hur språket har förändrats, vaknar han igen. Det tycker han är intressant. Efteråt skriver han ner tre frågor som han vill ställa.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad presenterar läraren?', ['Ett diagram över hur många som talar svenska', 'En film om Sverige', 'En bok om Japan', 'En lista med ord'], 0,
   'Läraren presenterar ett diagram över hur många som talar svenska i världen.', '{世界|せかい}でスウェーデン{語|ご}を{話|はな}す{人|ひと}の{数|かず}のグラフを{見|み}せます。'),
  ('c', 'q2', 'usage', 'När ska läraren prata mer om hur svenska låter i olika delar av landet?', ['Nästa vecka', 'I dag', 'Aldrig', 'Nästa år'], 0,
   '– Jag återkommer till det nästa vecka, säger hon.', '{来週|らいしゅう}、その{話|はなし}に{戻|もど}ります。'),
  ('t', 'q3', 'detail', 'Kenji har lätt att fokusera hela tiden.', False,
   'Kenji har svårt att fokusera efter en timme.', 'ケンジは1{時間|じかん}たつと{集中|しゅうちゅう}するのが{難|むずか}しくなります。'),
  ('t', 'q4', 'inference', 'Kenji tycker att dagens fokus är intressant.', True,
   'Det tycker han är intressant.', 'ケンジはそれがおもしろいと{思|おも}っています。')],
 conv=('Ni pratar om hur man orkar lyssna länge.', [
  'Vad gör du när du har svårt att fokusera?',
  'Vilket ämne skulle du vilja att läraren återkommer till?',
  'Hur presenterar man något så att andra orkar lyssna?']))

T['m.seminariet'] = dict(
 title=('Seminariet', 'ゼミ'),
 desc=('Hur man deltar i ett seminarium: att diskutera en text, att säga sina synpunkter, att ha en ståndpunkt och att instämma i det någon annan säger.',
       'ゼミに{参加|さんか}する{方法|ほうほう}を{学|まな}びます。{文章|ぶんしょう}について{話|はな}し{合|あ}うこと、{意見|いけん}を{言|い}うこと、{自分|じぶん}の{立場|たちば}を{持|も}つこと、そして{他|ほか}の{人|ひと}の{発言|はつげん}に{同意|どうい}することがわかります。'),
 reading=('Runt bordet', [
  'Åtta studenter sitter runt ett bord. Det är Kenjis första seminarium. De ska diskutera en text om att arbeta hemifrån.',
  'Karin frågar efter synpunkter. Sara börjar. Hennes ståndpunkt är att man arbetar bättre hemma, eftersom det är lugnt. Ali instämmer. – Jag håller med Sara, säger han. Man slipper resan till jobbet.',
  'Kenji vill också säga något, men han är nervös. Karin ser det och frågar honom direkt. Han säger att han saknar sina kollegor när han är hemma. Alla lyssnar, och Kenji känner sig glad.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad ska studenterna diskutera?', ['En text om att arbeta hemifrån', 'En film', 'En resa', 'Ett prov'], 0,
   'De ska diskutera en text om att arbeta hemifrån.', '{在宅勤務|ざいたくきんむ}についての{文章|ぶんしょう}を{話|はな}し{合|あ}います。'),
  ('c', 'q2', 'detail', 'Vad är Saras ståndpunkt?', ['Att man arbetar bättre hemma', 'Att man arbetar bättre på jobbet', 'Att man ska arbeta mindre', 'Att man ska byta jobb'], 0,
   'Hennes ståndpunkt är att man arbetar bättre hemma, eftersom det är lugnt.', '{家|いえ}のほうがよく{働|はたら}けるという{立場|たちば}です。'),
  ('t', 'q3', 'usage', 'Ali instämmer i det Sara säger.', True,
   'Ali instämmer.', 'アリはサラに{同意|どうい}します。'),
  ('t', 'q4', 'inference', 'Kenji säger ingenting på seminariet.', False,
   'Han säger att han saknar sina kollegor när han är hemma.', 'ケンジは、{家|いえ}にいると{同僚|どうりょう}がいなくてさびしいと{言|い}います。')],
 conv=('Ni har ett litet seminarium om att arbeta hemifrån.', [
  'Vilken ståndpunkt har du: hemma eller på jobbet?',
  'Hur säger man att man instämmer på ett artigt sätt?',
  'Vad gör du när du är nervös för att säga dina synpunkter?']))

T['m.invanda-och-reflektera'] = dict(
 title=('Invända och reflektera', '{反論|はんろん}と{振|ふ}り{返|かえ}り'),
 desc=('Hur man säger emot och tänker efter i en diskussion: att invända, att ge ett motargument, att resonera, att göra ett inlägg och att reflektera efteråt.',
       '{話|はな}し{合|あ}いの{中|なか}で{反対|はんたい}を{述|の}べたり、よく{考|かんが}えたりする{方法|ほうほう}を{学|まな}びます。{反論|はんろん}すること、{反対|はんたい}の{論拠|ろんきょ}を{挙|あ}げること、{筋道|すじみち}を{立|た}てて{考|かんが}えること、{発言|はつげん}すること、そしてあとで{振|ふ}り{返|かえ}ることがわかります。'),
 reading=('En annan sida', [
  'Efter Kenjis inlägg invänder en annan student. – Men man kan träffa kollegor på nätet, säger hon. Det är ett bra motargument, tycker Kenji.',
  'Karin ber dem resonera vidare. Vad är skillnaden mellan att ses på nätet och att ses på riktigt? Gruppen pratar länge, och alla får säga något. Ingen håller med om allt.',
  'På kvällen reflekterar Kenji över seminariet. Han var nervös, men det gick bra. Han förstår att en diskussion inte handlar om att vinna, utan om att tänka tillsammans.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad säger studenten som invänder?', ['Att man kan träffa kollegor på nätet', 'Att man ska arbeta mer', 'Att Kenji har rätt', 'Att man inte behöver kollegor'], 0,
   '– Men man kan träffa kollegor på nätet, säger hon.', 'ネットでも{同僚|どうりょう}に{会|あ}えると{言|い}います。'),
  ('c', 'q2', 'usage', 'Vad tycker Kenji om det hon säger?', ['Att det är ett bra motargument', 'Att det är fel', 'Att det är tråkigt', 'Att det inte är viktigt'], 0,
   'Det är ett bra motargument, tycker Kenji.', 'ケンジは、いい{反論|はんろん}だと{思|おも}っています。'),
  ('t', 'q3', 'detail', 'Kenji reflekterar över seminariet på kvällen.', True,
   'På kvällen reflekterar Kenji över seminariet.', '{夜|よる}、ケンジはゼミを{振|ふ}り{返|かえ}ります。'),
  ('t', 'q4', 'inference', 'Kenji tycker att man måste vinna en diskussion.', False,
   'Han förstår att en diskussion inte handlar om att vinna, utan om att tänka tillsammans.', '{話|はな}し{合|あ}いは{勝|か}つためではなく、いっしょに{考|かんが}えるためのものです。')],
 conv=('Ni fortsätter diskussionen om att arbeta hemifrån.', [
  'Vilket motargument skulle du ge mot att arbeta hemma?',
  'Hur invänder man utan att bli ovänner?',
  'Vad brukar du reflektera över efter en lektion?']))

T['m.grupparbetet'] = dict(
 title=('Grupparbetet', 'グループワーク'),
 desc=('Hur man planerar ett grupparbete: att börja ett samarbete, att göra en tidsplan, att dela upp arbetet i delmoment och att säga vem som ansvarar för vad.',
       'グループワークを{計画|けいかく}する{方法|ほうほう}を{学|まな}びます。{協力|きょうりょく}を{始|はじ}めること、スケジュールを{作|つく}ること、{作業|さぎょう}を{段階|だんかい}に{分|わ}けること、そしてだれが{何|なに}を{担当|たんとう}するかを{言|い}うことがわかります。'),
 reading=('Fyra personer och en uppgift', [
  'Kenji, Sara, Ali och Johan ska göra ett grupparbete om bussarna i Uppsala. De har fyra veckor på sig och träffas första gången i ett tyst rum på universitetet.',
  'Först gör de en tidsplan. De delar arbetet i fyra delmoment: läsa, fråga folk, skriva och visa. Varje person ansvarar för ett delmoment. Kenji tar frågorna, eftersom han tycker om att prata med folk.',
  '– Ett bra samarbete börjar med en tydlig plan, säger Sara. Alla skriver in tiderna i sina telefoner. Johan lovar att skicka ett mejl med planen till alla. Nu kan arbetet börja.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad handlar grupparbetet om?', ['Bussarna i Uppsala', 'Maten i Uppsala', 'Universitetets historia', 'Svenska fester'], 0,
   'Kenji, Sara, Ali och Johan ska göra ett grupparbete om bussarna i Uppsala.', 'ウプサラのバスについてのグループワークです。'),
  ('c', 'q2', 'detail', 'Hur många delmoment har arbetet?', ['Fyra', 'Två', 'Tre', 'Sex'], 0,
   'De delar arbetet i fyra delmoment: läsa, fråga folk, skriva och visa.', '{作業|さぎょう}を{四|よっ}つの{段階|だんかい}に{分|わ}けます。'),
  ('t', 'q3', 'detail', 'Kenji ansvarar för frågorna.', True,
   'Kenji tar frågorna, eftersom han tycker om att prata med folk.', 'ケンジは{質問|しつもん}を{担当|たんとう}します。'),
  ('t', 'q4', 'inference', 'Sara tycker att planen inte är viktig.', False,
   '– Ett bra samarbete börjar med en tydlig plan, säger Sara.', 'よい{協力|きょうりょく}ははっきりした{計画|けいかく}から{始|はじ}まります。')],
 conv=('Ni planerar ett grupparbete tillsammans.', [
  'Hur gör man en bra tidsplan?',
  'Vilket delmoment vill du helst ansvara för?',
  'Vad är viktigt för ett bra samarbete?']))

T['m.samordna-och-sammanstalla'] = dict(
 title=('Samordna och sammanställa', '{調整|ちょうせい}とまとめ'),
 desc=('Hur man håller ihop ett grupparbete: att samordna det alla gör, att göra en överenskommelse, att ha en bra organisation, att hantera problem och att sammanställa allt till slut.',
       'グループワークをまとめていく{方法|ほうほう}を{学|まな}びます。みんなの{作業|さぎょう}を{調整|ちょうせい}すること、{取|と}り{決|き}めをすること、よい{段取|だんど}りを{持|も}つこと、{問題|もんだい}に{対処|たいしょ}すること、そして{最後|さいご}にすべてをまとめることがわかります。'),
 reading=('När något går fel', [
  'Efter två veckor blir Johan sjuk. Han har inte skrivit sin del, och han orkar inte göra det nu. Gruppen måste hantera problemet snabbt.',
  'Sara samordnar arbetet. Hon ringer alla och föreslår en ny plan. De gör en överenskommelse: Ali och Kenji skriver Johans del, och Johan läser texten när han är frisk.',
  'Organisationen fungerar, och de blir klara i tid. Sista kvällen sammanställer Sara alla delar till en text och läser den högt för gruppen. – Det var tur att vi hade en plan, säger hon.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad händer med Johan?', ['Han blir sjuk', 'Han flyttar', 'Han byter grupp', 'Han reser bort'], 0,
   'Efter två veckor blir Johan sjuk.', '2{週間|しゅうかん}{後|ご}、ヨハンは{病気|びょうき}になります。'),
  ('c', 'q2', 'detail', 'Vem samordnar arbetet?', ['Sara', 'Johan', 'Ali', 'Karin'], 0,
   'Sara samordnar arbetet.', 'サラが{作業|さぎょう}を{調整|ちょうせい}します。'),
  ('t', 'q3', 'usage', 'Enligt överenskommelsen skriver Ali och Kenji Johans del.', True,
   'De gör en överenskommelse: Ali och Kenji skriver Johans del, och Johan läser texten när han är frisk.', 'アリとケンジがヨハンの{部分|ぶぶん}を{書|か}くという{取|と}り{決|き}めです。'),
  ('t', 'q4', 'inference', 'Gruppen blir inte klar i tid.', False,
   'Organisationen fungerar, och de blir klara i tid.', '{段取|だんど}りがうまくいって、{期限|きげん}に{間|ま}に{合|あ}います。')],
 conv=('Ni pratar om problem i ett grupparbete.', [
  'Hur hanterar man det när någon i gruppen blir sjuk?',
  'Vem i en grupp brukar samordna arbetet?',
  'Hur sammanställer man flera personers texter till en?']))

T['m.lasa-kurslitteratur'] = dict(
 title=('Läsa kurslitteratur', '{授業|じゅぎょう}の{文献|ぶんけん}を{読|よ}む'),
 desc=('Hur man hittar rätt i kursens böcker och texter: litteraturen, en artikel i en tidskrift, ett kapitel i en bok och rätt upplaga.',
       '{講座|こうざ}の{本|ほん}や{文章|ぶんしょう}の{中|なか}で{必要|ひつよう}なものを{見|み}つける{方法|ほうほう}を{学|まな}びます。{文献|ぶんけん}、{専門誌|せんもんし}の{論文|ろんぶん}、{本|ほん}の{章|しょう}、そして{正|ただ}しい{版|はん}について{言|い}えるようになります。'),
 reading=('En lång lista', [
  'Kenji får listan med litteraturen till den nya kursen. Den är lång. Där finns tre böcker och fem artiklar.',
  'Två av artiklarna kommer från en tidskrift om språk. I den första boken ska han bara läsa kapitel två och fyra. Men det finns ett problem. På listan står det att man ska ha den nya upplagan, och Kenji har köpt en gammal.',
  'Han frågar Karin. – Den gamla går bra, säger hon. Det är bara några sidor som är nya. Kenji blir glad. Nu slipper han köpa boken en gång till.']),
 questions=[
  ('c', 'q1', 'detail', 'Hur många artiklar står på listan?', ['Fem', 'Tre', 'Två', 'Tio'], 0,
   'Där finns tre böcker och fem artiklar.', '{論文|ろんぶん}は{五|いつ}つあります。'),
  ('c', 'q2', 'detail', 'Vilka kapitel ska Kenji läsa i den första boken?', ['Kapitel två och fyra', 'Alla kapitel', 'Kapitel ett', 'Kapitel tre och fem'], 0,
   'I den första boken ska han bara läsa kapitel två och fyra.', '{最初|さいしょ}の{本|ほん}では、{第|だい}2{章|しょう}と{第|だい}4{章|しょう}だけを{読|よ}みます。'),
  ('t', 'q3', 'detail', 'Kenji har köpt den nya upplagan.', False,
   'På listan står det att man ska ha den nya upplagan, och Kenji har köpt en gammal.', 'ケンジは{古|ふる}い{版|はん}を{買|か}いました。'),
  ('t', 'q4', 'inference', 'Kenji behöver inte köpa boken igen.', True,
   'Nu slipper han köpa boken en gång till.', 'もう{一度|いちど}{本|ほん}を{買|か}わなくてすみます。')],
 conv=('Ni pratar om böcker och texter till en kurs.', [
  'Hur mycket litteratur brukar du läsa till en kurs?',
  'Läser du hellre en bok eller en artikel?',
  'Vad gör du om du har en gammal upplaga av en bok?']))

T['m.skumma-och-fordjupa'] = dict(
 title=('Skumma och fördjupa', 'ざっと{読|よ}むことと{深|ふか}く{読|よ}むこと'),
 desc=('Hur man läser mycket text på kort tid: att skumma, att leta efter nyckelord, att läsa en sammanfattning och en översiktlig text och att fördjupa sig i det viktigaste.',
       '{短|みじか}い{時間|じかん}でたくさんの{文章|ぶんしょう}を{読|よ}む{方法|ほうほう}を{学|まな}びます。ざっと{読|よ}むこと、キーワードを{探|さが}すこと、{要約|ようやく}や{大|おお}まかな{文章|ぶんしょう}を{読|よ}むこと、そしていちばん{大切|たいせつ}なことを{深|ふか}く{学|まな}ぶことがわかります。'),
 reading=('Hur hinner man läsa allt?', [
  'Kenji tror att han måste läsa varje ord i alla texter. Sara skrattar. – Ingen hinner det, säger hon. Jag börjar med att skumma.',
  'Hon visar hur hon gör. Först läser hon sammanfattningen i början av artikeln. Sedan letar hon efter nyckelord som visar vad texten handlar om. Då får hon en översiktlig bild på några minuter.',
  '– Sedan väljer jag de delar som är viktigast och fördjupar mig i dem, säger hon. Kenji gör likadant samma kväll. Han hinner läsa två artiklar på en timme.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad läser Sara först?', ['Sammanfattningen i början av artikeln', 'Sista sidan', 'Hela texten', 'Listan med böcker'], 0,
   'Först läser hon sammanfattningen i början av artikeln.', 'まず{論文|ろんぶん}の{最初|さいしょ}にある{要約|ようやく}を{読|よ}みます。'),
  ('c', 'q2', 'usage', 'Vad visar nyckelorden?', ['Vad texten handlar om', 'Hur lång texten är', 'Vem som skrev texten', 'När texten skrevs'], 0,
   'Sedan letar hon efter nyckelord som visar vad texten handlar om.', 'キーワードは、{文章|ぶんしょう}が{何|なに}についてのものかを{示|しめ}します。'),
  ('t', 'q3', 'usage', 'När man skummar läser man varje ord.', False,
   '– Ingen hinner det, säger hon.', 'ざっと{読|よ}むときは、すべての{言葉|ことば}を{読|よ}むわけではありません。'),
  ('t', 'q4', 'detail', 'Kenji hinner läsa två artiklar på en timme.', True,
   'Han hinner läsa två artiklar på en timme.', 'ケンジは1{時間|じかん}で{論文|ろんぶん}を{二|ふた}つ{読|よ}めます。')],
 conv=('Ni pratar om hur man läser till en kurs.', [
  'Brukar du skumma en text innan du läser den?',
  'Hur hittar du nyckelorden i en text?',
  'Vilket ämne vill du fördjupa dig i?']))

T['m.kunskap-och-formaga'] = dict(
 title=('Kunskap och förmåga', '{知識|ちしき}と{能力|のうりょく}'),
 desc=('Du lär dig berätta vad du kan och vad du har varit med om, och beskriva hur du upplevde det.',
       '{自分|じぶん}が{学|まな}んだことについて{話|はな}す{方法|ほうほう}を{学|まな}びます。{知識|ちしき}と{能力|のうりょく}、{経験|けいけん}と{体験|たいけん}、そして{何|なに}かをどう{感|かん}じるかについて{言|い}えるようになります。'),
 reading=('Vad har jag lärt mig?', [
  'Terminen är snart slut. Karin ber alla att skriva en kort text om vad de har lärt sig. Kenji tänker länge.',
  'Han har fått mycket kunskap om Sverige: om historia, fester och samhället. Men han har också fått en ny förmåga. Han kan prata med människor på svenska utan att vara rädd.',
  'Den största upplevelsen var midsommar hos en svensk familj. Det var en erfarenhet som han aldrig glömmer. – Jag upplever att jag har blivit en ny person i år, skriver han.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad ber Karin alla att göra?', ['Skriva en kort text om vad de har lärt sig', 'Läsa en bok', 'Hålla ett tal', 'Göra ett prov'], 0,
   'Karin ber alla att skriva en kort text om vad de har lärt sig.', '{学|まな}んだことについて{短|みじか}い{文章|ぶんしょう}を{書|か}くように{頼|たの}みます。'),
  ('c', 'q2', 'usage', 'Vilken ny förmåga har Kenji fått?', ['Han kan prata svenska utan att vara rädd', 'Han kan laga svensk mat', 'Han kan köra bil', 'Han kan sjunga'], 0,
   'Han kan prata med människor på svenska utan att vara rädd.', 'こわがらずにスウェーデン{語|ご}で{人|ひと}と{話|はな}せます。'),
  ('t', 'q3', 'detail', 'Den största upplevelsen var midsommar.', True,
   'Den största upplevelsen var midsommar hos en svensk familj.', 'いちばん{大|おお}きな{体験|たいけん}は、スウェーデン{人|じん}の{家族|かぞく}の{家|いえ}で{過|す}ごした{夏至祭|げしさい}でした。'),
  ('t', 'q4', 'inference', 'Kenji tycker att han inte har ändrats.', False,
   '– Jag upplever att jag har blivit en ny person i år, skriver han.', '{今年|ことし}、{新|あたら}しい{自分|じぶん}になったと{感|かん}じています。')],
 conv=('Ni pratar om vad ni har lärt er det senaste året.', [
  'Vilken kunskap har du fått som du är glad för?',
  'Vilken erfarenhet har lärt dig mest?',
  'Hur upplever du att bo i Sverige?']))

T['m.insikt-och-forstaelse'] = dict(
 title=('Insikt och förståelse', '{気|き}づきと{理解|りかい}'),
 desc=('Du lär dig tala om skillnaden mellan att läsa om något och att göra det, och om att verkligen förstå något och bli medveten om det.',
       '{深|ふか}く{理解|りかい}することについて{話|はな}す{方法|ほうほう}を{学|まな}びます。{理論|りろん}と{実践|じっせん}、{実践的|じっせんてき}な{知識|ちしき}、{理解|りかい}と{気|き}づき、そして{自分|じぶん}{自身|じしん}を{意識|いしき}することについて{言|い}えるようになります。'),
 reading=('Teori och praktik', [
  'Sara läser Kenjis text. Hon tycker att den är fin. – Du har fått en bättre förståelse för Sverige, säger hon.',
  'Kenji håller med. Han har läst mycket i böcker, men det var i praktiken han lärde sig mest. Praktiska saker, som att handla och ta bussen, gjorde att han kände sig tryggare.',
  'Hans största insikt är att man inte behöver tala perfekt. Det viktiga är att man vågar. – Jag är mer medveten om hur jag lär mig nu, säger han. Sara säger att hon känner likadant.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad tycker Sara om Kenjis text?', ['Att den är fin', 'Att den är för lång', 'Att den är svår', 'Att den är tråkig'], 0,
   'Hon tycker att den är fin.', 'サラはその{文章|ぶんしょう}がすてきだと{思|おも}っています。'),
  ('c', 'q2', 'usage', 'Var lärde sig Kenji mest?', ['I praktiken', 'I böcker', 'På föreläsningar', 'På nätet'], 0,
   'Han har läst mycket i böcker, men det var i praktiken han lärde sig mest.', '{実際|じっさい}にやってみることで、いちばん{多|おお}くを{学|まな}びました。'),
  ('t', 'q3', 'detail', 'Kenjis största insikt är att man måste tala perfekt.', False,
   'Hans största insikt är att man inte behöver tala perfekt.', '{完璧|かんぺき}に{話|はな}す{必要|ひつよう}はないというのが、いちばん{大|おお}きな{気|き}づきです。'),
  ('t', 'q4', 'inference', 'Kenji vet mer om hur han själv lär sig nu.', True,
   '– Jag är mer medveten om hur jag lär mig nu, säger han.', '{今|いま}は{自分|じぶん}の{学|まな}び{方|かた}をもっと{意識|いしき}しています。')],
 conv=('Ni pratar om att lära sig i praktiken.', [
  'Vad har du lärt dig i praktiken som ingen bok kunde lära dig?',
  'Vilken praktisk sak var svår när du kom till Sverige?',
  'Har du fått någon viktig insikt om dig själv i år?']))

T['m.mejla-lararen'] = dict(
 title=('Mejla läraren', '{先生|せんせい}にメールを{書|か}く'),
 desc=('Hur man skriver till en lärare om det praktiska: om en inlämning, om att bifoga en fil, om en bekräftelse, om frånvaro och om att be om en förlängning.',
       '{実務的|じつむてき}なことについて{先生|せんせい}に{書|か}く{方法|ほうほう}を{学|まな}びます。{提出|ていしゅつ}、ファイルの{添付|てんぷ}、{確認|かくにん}の{連絡|れんらく}、{欠席|けっせき}、そして{期限|きげん}の{延長|えんちょう}を{頼|たの}むことについて{書|か}けるようになります。'),
 reading=('Ett mejl till Karin', [
  'Ali har varit sjuk i en vecka. Han har inte hunnit skriva klart sin text, och inlämningen är på fredag. Han bestämmer sig för att mejla Karin.',
  'Han skriver: Hej Karin! Jag har varit sjuk sedan i måndags. Min frånvaro gör att jag inte hinner skriva klart. Kan jag få en förlängning på tre dagar? Jag bifogar det jag har skrivit hittills.',
  'Efter en timme får Ali svar. Karin har fått texten och ger honom tre dagar till. Ali är glad för den snabba bekräftelsen.']),
 questions=[
  ('c', 'q1', 'detail', 'Varför har Ali inte skrivit klart?', ['Han har varit sjuk i en vecka', 'Han har jobbat mycket', 'Han har varit på resa', 'Han har glömt uppgiften'], 0,
   'Ali har varit sjuk i en vecka.', 'アリは1{週間|しゅうかん}{病気|びょうき}でした。'),
  ('c', 'q2', 'usage', 'Vad ber Ali om?', ['En förlängning på tre dagar', 'En ny uppgift', 'En ny lärare', 'En ny bok'], 0,
   'Kan jag få en förlängning på tre dagar?', '3{日間|みっかかん}の{延長|えんちょう}を{頼|たの}んでいます。'),
  ('t', 'q3', 'detail', 'Ali bifogar det han har skrivit hittills.', True,
   'Jag bifogar det jag har skrivit hittills.', '{今|いま}までに{書|か}いたものを{添付|てんぷ}します。'),
  ('t', 'q4', 'inference', 'Karin svarar efter en vecka.', False,
   'Efter en timme får Ali svar.', '1{時間|じかん}{後|ご}に{返事|へんじ}が{来|き}ます。')],
 conv=('Du ska skriva ett mejl till en lärare.', [
  'Hur börjar och slutar man ett mejl till en lärare?',
  'Hur ber man om en förlängning på ett artigt sätt?',
  'Vad bifogar du när du lämnar in en uppgift?']))

T['m.aterkoppling-och-komplettering'] = dict(
 title=('Återkoppling och komplettering', 'フィードバックと{補足|ほそく}'),
 desc=('Hur man skriver formella mejl om sitt arbete: att be om återkoppling, att skicka en komplettering, att säga vad mejlet gäller och att avsluta med en hälsning.',
       '{自分|じぶん}の{課題|かだい}について{改|あらた}まったメールを{書|か}く{方法|ほうほう}を{学|まな}びます。フィードバックを{頼|たの}むこと、{補足|ほそく}を{送|おく}ること、メールの{用件|ようけん}を{言|い}うこと、そして{結|むす}びのあいさつを{書|か}くことがわかります。'),
 reading=('Ett mejl till', [
  'Två veckor senare får Ali återkoppling från Karin. Texten är bra, men en del saknas. Han behöver skicka en komplettering med två källor.',
  'Ali skriver ett nytt mejl. Överst skriver han: Angående min text om studenter i Uppsala. Sedan förklarar han vad han har lagt till.',
  'Han har också en fråga. Beträffande källorna undrar han om en artikel på nätet räcker. Sist skriver han: Vänliga hälsningar, Ali. Han läser mejlet en gång till och skickar det. Han är glad att det är kort och tydligt.']),
 questions=[
  ('c', 'q1', 'detail', 'Vad behöver Ali skicka?', ['En komplettering med två källor', 'En helt ny text', 'Ett foto', 'En bok'], 0,
   'Han behöver skicka en komplettering med två källor.', '{情報源|じょうほうげん}を{二|ふた}つ{加|くわ}えた{補足|ほそく}を{送|おく}る{必要|ひつよう}があります。'),
  ('c', 'q2', 'usage', 'Vad skriver Ali överst i mejlet?', ['Angående min text om studenter i Uppsala', 'Vänliga hälsningar', 'Hej alla', 'Tack för maten'], 0,
   'Överst skriver han: Angående min text om studenter i Uppsala.', '{一番上|いちばんうえ}に「ウプサラの{学生|がくせい}についての{私|わたし}の{文章|ぶんしょう}について」と{書|か}きます。'),
  ('t', 'q3', 'detail', 'Ali avslutar mejlet med vänliga hälsningar.', True,
   'Sist skriver han: Vänliga hälsningar, Ali.', '{最後|さいご}に「よろしくお{願|ねが}いします、アリ」と{書|か}きます。'),
  ('t', 'q4', 'inference', 'Karin tycker att texten är dålig.', False,
   'Texten är bra, men en del saknas.', '{文章|ぶんしょう}はよくできていますが、{一部|いちぶ}が{足|た}りません。')],
 conv=('Du ska svara på återkoppling från en lärare.', [
  'Hur tar du emot återkoppling på din text?',
  'Hur skriver du överst i ett mejl vad det gäller?',
  'Hur avslutar du ett formellt mejl på svenska?']))
