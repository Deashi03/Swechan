import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kärr.1', explanation={'sv': 'Ett kärr är en sorts myr. Vattnet kommer inte bara från regn, utan också från marken runt omkring. Det vattnet har tagit med sig näring, och därför växer det fler olika växter i ett kärr än i en mosse, till exempel gräs och blommor. I vissa kärr finns det väldigt många arter.',
 'ja': '「kärr」は{湿原|しつげん}の{一種|いっしゅ}です。{水|みず}は{雨|あめ}だけでなく、まわりの{土地|とち}からも{来|き}ます。その{水|みず}は{養分|ようぶん}を{運|はこ}んでくるので、{高層湿原|こうそうしつげん}（mosse）よりも{多|おお}くの{種類|しゅるい}の{植物|しょくぶつ}が{生|は}えます。たとえばイネ{科|か}の{草|くさ}や{花|はな}などです。{生|い}き{物|もの}の{種類|しゅるい}がとても{多|おお}い{低層湿原|ていそうしつげん}もあります。'})
fix('s.vitmossa.1', examples=[
 {'sv': 'Vitmossan var full av vatten som en tvättsvamp.', 'ja': 'ミズゴケはスポンジのように{水|みず}でいっぱいでした。'},
 {'sv': 'Under vitmossorna har det bildats ett tjockt lager av gammal mossa.', 'ja': 'ミズゴケの{下|した}には、{古|ふる}いコケの{厚|あつ}い{層|そう}ができています。'}],
 explanation={'sv': 'Vitmossa kan hålla upp till tjugo gånger sin egen vikt i vatten. Den växer i stora mattor på blöt mark, och längst ner dör den långsamt och blir till mörk, blöt jord. När den torkar blir den nästan vit, och det har gett den sitt namn. Förr använde man torr vitmossa i blöjor och på sår. I Japan säljs den som ミズゴケ för krukväxter.',
 'ja': '「vitmossa」は、{自分|じぶん}の{重|おも}さの20{倍|ばい}もの{水|みず}を{保|たも}つことができます。{湿|しめ}った{土地|とち}に{大|おお}きなじゅうたんのように{生|は}え、{下|した}のほうはゆっくり{枯|か}れて{黒|くろ}っぽい{湿|しめ}った{土|つち}になります。{乾|かわ}くとほとんど{白|しろ}くなり、それが{名前|なまえ}（vit＝{白|しろ}い）の{由来|ゆらい}です。{昔|むかし}は{乾|かわ}いたミズゴケをおむつや{傷|きず}の{手当|てあ}てに{使|つか}いました。{日本|にほん}では{鉢植|はちう}え{用|よう}のミズゴケとして{売|う}られています。'})
fix('s.dika.1', defSv='Gräva långa, smala kanaler i marken, så att vattnet rinner bort och marken blir torrare.',
 explanation={'sv': 'Att dika betyder att man gräver långa kanaler i marken så att vattnet rinner bort. Under 1900-talet dikade man många myrar i Sverige, för att få mer åker och skog. Men när en myr blir torr försvinner myrväxterna, och torven börjar släppa ut koldioxid. I dag försöker man på vissa platser göra myrarna blöta igen.',
 'ja': '「dika」は、{細長|ほそなが}い{溝|みぞ}を{掘|ほ}って{水|みず}を{流|なが}し{去|さ}ることです。20{世紀|せいき}には、{畑|はたけ}や{森|もり}を{増|ふ}やすために、スウェーデンの{多|おお}くの{湿原|しつげん}の{水|みず}が{抜|ぬ}かれました。しかし{湿原|しつげん}が{乾|かわ}くと{湿原|しつげん}の{植物|しょくぶつ}は{姿|すがた}を{消|け}し、{泥炭|でいたん}から{二酸化炭素|にさんかたんそ}が{出|で}はじめます。{今|いま}では、{湿原|しつげん}をふたたび{湿|しめ}らせる{取|と}り{組|く}みが{行|おこな}われている{場所|ばしょ}もあります。'})
reading = ('Myren och vattnet', [
 'Det finns två huvudtyper av myrar. En mosse får vatten bara från regn och snö och har därför lite näring. Ett kärr får också vatten från marken runt omkring. Det vattnet har tagit med sig näring, och därför växer det fler sorters växter i ett kärr än i en mosse.',
 'På nästan alla myrar växer vitmossa. Den kan hålla mycket vatten, upp till tjugo gånger sin egen vikt. Längst ner dör mossan långsamt, men eftersom det är blött och surt bryts den nästan inte ner. I stället blir den till torv. Ett lager torv växer bara ungefär en millimeter om året, så en meter torv kan vara tusen år gammal.',
 'På försommaren ser myren ut att vara full av små vita bollar. Det är tuvull, som har fått sitt namn efter den mjuka vita bollen högst upp på strået. Längre fram på sommaren mognar hjortronen, de orange bären som många i norra Sverige plockar.',
 'Myren är också viktig för fåglar. Storspoven är en vadarfågel med långa ben och en lång näbb som är böjd nedåt. Den letar efter mat i den blöta marken, och på våren kan man höra dess vackra sång över myren.',
 'Under 1900-talet dikade man många myrar för att få mer åker och skog. Vattnet leddes bort till en bäck eller ett annat vattendrag. Men när myren blir torr börjar torven släppa ut koldioxid, och myrens växter och fåglar försvinner. I dag försöker man därför på vissa platser göra myrarna blöta igen.'],
 [ch('q1', 'detail', 'Varför växer det fler sorters växter i ett kärr än i en mosse?', ['Vattnet från marken har tagit med sig näring', 'Det regnar mer över kärret', 'Det växer ingen vitmossa där', 'Det är varmare i kärret'],
     'Det vattnet har tagit med sig näring, och därför växer det fler sorters växter i ett kärr än i en mosse.', 'その{水|みず}が{養分|ようぶん}を{運|はこ}んでくるので、{低層湿原|ていそうしつげん}には{高層湿原|こうそうしつげん}より{多|おお}くの{種類|しゅるい}の{植物|しょくぶつ}が{生|は}えます。'),
  tf('q2', 'inference', 'Ett tjockt lager torv bildas på några år.', False,
     'Ett lager torv växer bara ungefär en millimeter om året, så en meter torv kan vara tusen år gammal.', '{泥炭|でいたん}は{一年|いちねん}に1ミリほどしか{増|ふ}えないので、1メートルの{泥炭|でいたん}は{千年|せんねん}かかってできたものかもしれません。'),
  ch('q3', 'detail', 'Vad är tuvull?', ['En myrväxt med en mjuk vit boll', 'Ett orange bär', 'En fågel med lång näbb', 'En sorts mossa'],
     'Det är tuvull, som har fått sitt namn efter den mjuka vita bollen högst upp på strået.', 'ワタスゲという{名前|なまえ}は、{茎|くき}のいちばん{上|うえ}につくやわらかい{白|しろ}い{玉|たま}から{来|き}ています。'),
  ch('q4', 'usage', 'Vad är en vadarfågel?', ['En fågel med långa ben som letar mat i blöt mark', 'En fågel som dyker djupt efter fisk', 'En fågel som bara lever i skogen', 'En fågel som mest äter bär'],
     'Storspoven är en vadarfågel med långa ben och en lång näbb som är böjd nedåt.', 'ダイシャクシギは、{長|なが}い{脚|あし}と{下向|したむ}きに{曲|ま}がった{長|なが}いくちばしをもつ{渉禽|しょうきん}です。'),
  tf('q5', 'inference', 'När man dikar en myr börjar torven släppa ut koldioxid.', True,
     'Men när myren blir torr börjar torven släppa ut koldioxid, och myrens växter och fåglar försvinner.', '{湿原|しつげん}が{乾|かわ}くと、{泥炭|でいたん}から{二酸化炭素|にさんかたんそ}が{出|で}はじめ、{湿原|しつげん}の{植物|しょくぶつ}や{鳥|とり}はいなくなります。')])
conv = ('Ni pratar om myrar och vatten i naturen.',
 ['Har du varit på en myr? Hur kändes det att gå där?', 'Har du smakat hjortron? Hur smakade de?',
  'Är det rätt att göra dikade myrar blöta igen, även om man förlorar skog eller åker? Varför?', 'Finns det en bäck eller ett vattendrag nära där du bor?'])
fd(322, 'myrar-och-backar', 'Myrar och bäckar', '{湿原|しつげん}と{小川|おがわ}',
   'Lär dig beskriva olika sorters myrar och livet där, och förklara vad som händer när man leder bort vattnet från en myr.',
   'いろいろな{種類|しゅるい}の{湿原|しつげん}とそこにすむ{生|い}き{物|もの}について{説明|せつめい}し、{湿原|しつげん}から{水|みず}を{抜|ぬ}くと{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'natur', 'vatten'])
