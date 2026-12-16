import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hängränna.1', defSv='En lång och smal kanal av plåt eller plast längs takets nedre kant, som samlar regnvatten från taket.',
 defJa='{屋根|やね}の{下|した}の{端|はし}に{沿|そ}ってついている、{金属|きんぞく}やプラスチックの{細長|ほそなが}いといで、{屋根|やね}からの{雨水|あまみず}を{集|あつ}める。')
fix('s.lägga-om.4', defSv='Flytta delarna i en växel så att tåget kan köra in på ett annat spår.',
 defJa='{列車|れっしゃ}が{別|べつ}の{線路|せんろ}に{入|はい}れるように、ポイントの{部品|ぶひん}を{動|うご}かす。')
fix('s.snörasskydd.1', explanation={
 'sv': 'Snörasskydd är vanliga i Sverige, eftersom snö och is som rasar från tak kan skada människor. Den som äger huset ansvarar för att snö och is inte faller ner på dem som går förbi. Snörasskyddet sitter en bit upp från takfoten. Eftersom det håller kvar snön på taket måste taket också klara snölasten.',
 'ja': '{雪止|ゆきど}めはスウェーデンではよく{見|み}られます。{屋根|やね}から{落|お}ちる{雪|ゆき}や{氷|こおり}が{人|ひと}にけがをさせることがあるからです。{家|いえ}の{持|も}ち{主|ぬし}には、{雪|ゆき}や{氷|こおり}が{通行人|つうこうにん}の{上|うえ}に{落|お}ちないようにする{責任|せきにん}があります。{雪止|ゆきど}めは{軒|のき}から{少|すこ}し{上|うえ}についています。{雪|ゆき}を{屋根|やね}にとどめるので、{屋根|やね}は{積雪荷重|せきせつかじゅう}にも{耐|た}えなければなりません。'})
fix('s.puts.1', defSv='Ett hårt lager av sand blandad med kalk eller något liknande, som täcker en vägg av sten eller tegel och gör ytan slät.',
 defJa='{砂|すな}に{石灰|せっかい}などを{混|ま}ぜた{硬|かた}い{層|そう}で、{石|いし}やれんがの{壁|かべ}を{覆|おお}い、{表面|ひょうめん}をなめらかにする。',
 explanation={'sv': 'Puts är vanlig på stenhus och på många nya hus där väggen är av betong eller skivor. Putsen skyddar väggen mot regn och kan målas i olika färger. Om det blir sprickor i putsen kan vatten komma in, och då kan putsen släppa från väggen. Verbet är putsa, men det betyder också att göra något rent: putsa fönster.',
  'ja': 'しっくい{塗|ぬ}りは、{石造|せきぞう}の{家|いえ}や、{壁|かべ}がコンクリートやボードでできた{新|あたら}しい{家|いえ}によく{見|み}られます。しっくいは{壁|かべ}を{雨|あめ}から{守|まも}り、いろいろな{色|いろ}に{塗|ぬ}ることができます。ひびが{入|はい}ると{水|みず}が{入|はい}り{込|こ}み、しっくいが{壁|かべ}からはがれることがあります。{動詞|どうし}は「putsa」ですが、「putsa fönster（{窓|まど}をみがく）」のように「きれいにする」という{意味|いみ}もあります。'})
fix('s.rödfärg.1', explanation={
 'sv': 'Rödfärg är den röda färg som många trähus i Sverige är målade med. Den mest kända görs i staden Falun i Dalarna. Färgen skyddar träet och var billig, så både bönder och rika människor kunde använda den. Därför är de röda husen med vita hörn i dag en bild av Sverige.',
 'ja': '「rödfärg」は、スウェーデンの{多|おお}くの{木造|もくぞう}の{家|いえ}に{塗|ぬ}られている{赤|あか}い{塗料|とりょう}です。もっとも{有名|ゆうめい}なのは、ダーラナ{地方|ちほう}のファールンという{町|まち}で{作|つく}られる「ファールン・レッド（Falu rödfärg）」です。{木|き}を{守|まも}り、{値段|ねだん}も{安|やす}かったので、{農民|のうみん}も{金持|かねも}ちも{使|つか}うことができました。そのため、{白|しろ}い{角|かど}の{赤|あか}い{家|いえ}は、{今|いま}ではスウェーデンを{代表|だいひょう}する{風景|ふうけい}になっています。'})
reading = ('Husets utsida', [
 'Man måste ta hand om ett hus för att det ska hålla länge. Det gäller särskilt taket och fasaden, alltså husets utsida, som hela tiden möter regn, sol, snö och vind. Den som äger ett hus bör därför titta på taket och väggarna varje år.',
 'Regnvattnet från taket samlas i en hängränna längs takets nedre kant. Från hängrännan rinner vattnet ner genom ett stuprör till marken. På hösten fylls hängrännorna ofta med löv, och då kan vattnet rinna över och göra fasaden blöt. Även plåten runt skorstenen bör man kontrollera, eftersom det lätt kommer in vatten där.',
 'Efter många år blir takmaterialet gammalt och börjar släppa in vatten. Då måste man lägga om taket: det gamla materialet tas bort, och ett nytt läggs på. I Sverige måste taket också klara snölasten på vintern, och i norr är den mycket större än i söder. På hus nära en trottoar sätter man upp snörasskydd, så att snö och is inte glider ner på dem som går förbi.',
 'Fasaden kan se olika ut. Hus av sten eller tegel har ofta puts, ett hårt lager av sand och kalk som skyddar väggen mot regn. Trähus har i stället en panel av brädor. Panelen målas ofta med rödfärg, som har använts i Sverige i flera hundra år och skyddar träet bra.',
 'Färgen på en fasad håller inte för alltid. Sol och regn gör att den blir blek och släpper. En panel av trä behöver man ofta måla om efter tio till femton år, beroende på färgen och på hur mycket sol väggen får.'],
 [ch('q1', 'detail', 'Vart rinner vattnet från hängrännan?', ['Ner genom ett stuprör till marken', 'In i skorstenen', 'Ut på trottoaren', 'Upp på taket'],
     'Från hängrännan rinner vattnet ner genom ett stuprör till marken.', '{軒|のき}どいの{水|みず}は、{竪|たて}どいを{通|とお}って{地面|じめん}まで{流|なが}れます。'),
  tf('q2', 'detail', 'Snölasten är större i norra Sverige än i södra.', True,
     'I Sverige måste taket också klara snölasten på vintern, och i norr är den mycket större än i söder.', 'スウェーデンでは、{北部|ほくぶ}の{積雪荷重|せきせつかじゅう}は{南部|なんぶ}よりずっと{大|おお}きいです。'),
  ch('q3', 'usage', 'Vilket uttryck passar? Taket har börjat släppa in vatten, så vi måste … det.', ['lägga om', 'måla om', 'putsa', 'stötta'],
     'Då måste man lägga om taket: det gamla materialet tas bort, och ett nytt läggs på.', '「lägga om taket」は、{古|ふる}い{屋根材|やねざい}を{取|と}り{除|のぞ}いて{新|あたら}しく{葺|ふ}き{替|か}えることです。'),
  tf('q4', 'inference', 'Löv i hängrännorna kan till slut skada fasaden.', True,
     'På hösten fylls hängrännorna ofta med löv, och då kan vattnet rinna över och göra fasaden blöt.', '{落|お}ち{葉|ば}で{軒|のき}どいがつまると{水|みず}があふれ、{外壁|がいへき}がぬれてしまいます。'),
  ch('q5', 'inference', 'Varför sätter man upp snörasskydd på hus nära en trottoar?', ['Så att snö och is inte faller på människor', 'Så att taket blir varmare', 'Så att snölasten blir mindre', 'Så att hängrännan inte fylls med löv'],
     'På hus nära en trottoar sätter man upp snörasskydd, så att snö och is inte glider ner på dem som går förbi.', '{歩道|ほどう}を{通|とお}る{人|ひと}の{上|うえ}に{雪|ゆき}や{氷|こおり}が{落|お}ちないように、{雪止|ゆきど}めをつけます。')])
conv = ('Ni pratar om hus och hur man sköter dem i olika länder.',
 ['Vilka färger har husen där du kommer ifrån?', 'Vad tycker du om de röda trähusen i Sverige?',
  'Har du sett snö eller is falla från ett tak? Vad hände?', 'Vad skulle du vilja göra själv på ett hus, och vad skulle du be någon annan göra?'])
fd(23, 'att-ta-hand-om-tak-och-fasad', 'Att ta hand om tak och fasad', '{屋根|やね}と{外壁|がいへき}の{手入|てい}れ',
   'Lär dig förklara hur vatten och snö leds bort från ett hus, vad man gör när taket eller färgen blir gammal och hur fasader av sten och trä skyddas.',
   '{家|いえ}から{雨水|あまみず}や{雪|ゆき}をどう{取|と}り{除|のぞ}くか、{屋根|やね}や{塗装|とそう}が{古|ふる}くなったら{何|なに}をするか、そして{石|いし}や{木|き}の{外壁|がいへき}をどう{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'hus'])
