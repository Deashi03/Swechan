import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tentera.1',
 examples=[{'sv': 'Hon tenterar kursen i historia nästa vecka.', 'ja': '{彼女|かのじょ}は{来週|らいしゅう}、{歴史|れきし}の{科目|かもく}の{試験|しけん}を{受|う}けます。'},
           {'sv': 'Hon har redan tenterat tre kurser den här terminen.', 'ja': '{彼女|かのじょ}は{今学期|こんがっき}、すでに3{科目|かもく}の{試験|しけん}を{受|う}けました。'}])
fix('s.examination.1',
 examples=[{'sv': 'Examinationen består av en tentamen och en redovisning.', 'ja': '{評価|ひょうか}は、{試験|しけん}と{発表|はっぴょう}から{成|な}ります。'},
           {'sv': 'Studenterna ville veta mer om examinationen redan första veckan.', 'ja': '{学生|がくせい}たちは{最初|さいしょ}の{週|しゅう}から、{評価|ひょうか}の{方法|ほうほう}についてもっと{知|し}りたがっていました。'}],
 explanation={'sv': 'Examination är ett formellt ord för alla sätt att se vad studenterna kan. Det kan vara en tentamen, en lång text, en redovisning eller en laboration. I beskrivningen av varje kurs står det vilken examination kursen har.',
              'ja': '「examination」は、{学生|がくせい}が{何|なに}をできるか{確|たし}かめるすべての{方法|ほうほう}を{表|あらわ}す、かたい{言葉|ことば}です。{試験|しけん}、{長|なが}い{文章|ぶんしょう}、{発表|はっぴょう}、{実験|じっけん}などがあります。どの{科目|かもく}にも、どんな「examination」があるかが{書|か}いてあります。'})
fix('s.examinera.1',
 defSv='Kontrollera vad studenterna har lärt sig, till exempel med en tentamen.',
 explanation={'sv': 'Examinera används mest i passiv form: kursen examineras med en tentamen, eller studenterna examineras en och en. Den som examinerar bestämmer om studenten blir godkänd. Ordet är formellt och vanligt i beskrivningar av kurser.',
              'ja': '「examinera」はよく{受|う}け{身|み}で{使|つか}います：「kursen examineras med en tentamen（その{科目|かもく}は{試験|しけん}で{評価|ひょうか}される）」「studenterna examineras en och en（{学生|がくせい}は{一人|ひとり}ずつ{評価|ひょうか}される）」。{評価|ひょうか}する{人|ひと}が、{学生|がくせい}が{合格|ごうかく}かどうかを{決|き}めます。かたい{言葉|ことば}で、{科目|かもく}の{説明|せつめい}によく{出|で}てきます。'})
fix('s.hemtenta.1', explanation={
 'sv': 'På en hemtenta får man frågorna och har sedan några dagar på sig att skriva svaren hemma. Man får läsa i böcker och i det man själv har skrivit på kursen, men man ska skriva svaren själv. Hemtentor är vanliga i ämnen där man ska diskutera och skriva längre texter.',
 'ja': '「hemtenta」では、{問題|もんだい}をもらってから{数日間|すうじつかん}、{家|いえ}で{答|こた}えを{書|か}きます。{本|ほん}や{授業|じゅぎょう}で{自分|じぶん}が{書|か}いたものを{見|み}てもかまいませんが、{答|こた}えは{自分|じぶん}で{書|か}かなければなりません。{議論|ぎろん}をして{長|なが}い{文章|ぶんしょう}を{書|か}く{分野|ぶんや}でよく{使|つか}われます。'})
fix('s.tentavakt.1',
 examples=[{'sv': 'Tentavakten sa att vi fick börja skriva.', 'ja': '{試験監督|しけんかんとく}が、{書|か}き{始|はじ}めてよいと{言|い}いました。'},
           {'sv': 'Tentavakterna kontrollerar allas namn vid dörren.', 'ja': '{試験監督|しけんかんとく}たちは{入|い}り{口|ぐち}で{全員|ぜんいん}の{名前|なまえ}を{確認|かくにん}します。'}],
 explanation={'sv': 'Tentavakter är ofta äldre personer eller studenter som har det som extrajobb. De kontrollerar att alla är rätt person, delar ut papper och följer med den som behöver gå på toaletten. Man vänder sig till tentavakten om man har en fråga under tentan.',
              'ja': '「tentavakt」は、{年配|ねんぱい}の{人|ひと}や{学生|がくせい}がアルバイトとしてすることが{多|おお}いです。{全員|ぜんいん}が{本人|ほんにん}かどうかを{確|たし}かめ、{用紙|ようし}を{配|くば}り、トイレに{行|い}く{人|ひと}について{行|い}きます。{試験中|しけんちゅう}に{質問|しつもん}があれば、{試験監督|しけんかんとく}に{聞|き}きます。'})
reading = ('När kursen är slut', [
 'I slutet av en kurs kommer examinationen. Det är det sätt som läraren använder för att se om studenterna har nått målen med kursen. Läraren examinerar ofta kursen med en tentamen. Studenterna säger nästan alltid tenta, men i brev från universitetet står det tentamen.',
 'När man skriver en tentamen säger man att man tenterar kursen. Många kurser slutar samtidigt, så i slutet av terminen kommer en tentaperiod. Då har studenterna många tentor på kort tid och läser varje kväll.',
 'Det finns två vanliga sorters tentor. En salstenta skriver man i ett stort rum tillsammans med många andra, utan böcker och utan mobil. En tentavakt går runt i rummet och ser till att alla följer reglerna.',
 'En hemtenta skriver man i stället hemma under några dagar, och då får man använda böcker. Men man måste skriva alla svar själv. Hemtentor är vanliga i ämnen där man ska skriva längre texter.',
 'Varje kurs har en examinator. Det är den lärare som bestämmer vilket betyg studenterna får. Ofta är det samma person som har föreläst på kursen. Om man inte håller med om sitt betyg kan man prata med examinatorn.'],
 [ch('q1', 'detail', 'Vad får man använda på en hemtenta?', ['Böcker', 'Hjälp av andra studenter', 'En tentavakt', 'Andras svar'],
     'En hemtenta skriver man i stället hemma under några dagar, och då får man använda böcker.',
     '{持|も}ち{帰|かえ}り{試験|しけん}では{本|ほん}を{使|つか}ってもかまいません。'),
  tf('q2', 'usage', '”Tentamen” är ett mer formellt ord än ”tenta”.', True,
     'Studenterna säger nästan alltid tenta, men i brev från universitetet står det tentamen.',
     '{学生|がくせい}どうしでは「tenta」、{大学|だいがく}からの{手紙|てがみ}では{正式|せいしき}な「tentamen」が{使|つか}われます。'),
  tf('q3', 'inference', 'I slutet av terminen har studenterna ofta mycket att göra.', True,
     'Då har studenterna många tentor på kort tid och läser varje kväll.',
     '{試験期間|しけんきかん}には{短|みじか}い{間|あいだ}に{試験|しけん}がたくさんあるので、{忙|いそが}しくなります。'),
  ch('q4', 'detail', 'Vem bestämmer vilket betyg studenterna får?', ['Examinatorn', 'Tentavakten', 'Studenterna', 'Prefekten'],
     'Det är den lärare som bestämmer vilket betyg studenterna får.', '{成績|せいせき}を{決|き}めるのは「examinator（{評価責任者|ひょうかせきにんしゃ}）」です。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Jag ska … kursen i historia på fredag.”', ['tentera', 'examinera', 'föreläsa', 'redovisa'],
     'När man skriver en tentamen säger man att man tenterar kursen.', '{学生|がくせい}が{試験|しけん}を{受|う}けるときは「tentera」を{使|つか}います。「examinera」は{評価|ひょうか}する{側|がわ}の{言葉|ことば}です。')])
conv = ('Ni pratar om tentor och prov på universitetet.',
 ['Vill du hellre skriva en salstenta eller en hemtenta? Varför?', 'Hur förbereder du dig under en tentaperiod?',
  'Hur känner du dig före en viktig tenta?', 'Hur skiljer sig prov på universitetet i Japan från prov i Sverige?'])
gk(33, 'tentamen-och-examination', 'Tentamen och examination', '（{大学|だいがく}の）{試験|しけん}と{評価|ひょうか}',
   'Lär dig hur en kurs på ett svenskt universitet avslutas: vilka sorters tentor som finns, vad som gäller när man skriver dem och vem som bestämmer betyget.',
   'スウェーデンの{大学|だいがく}で{科目|かもく}がどのように{締|し}めくくられるかを{学|まな}びます。どんな{種類|しゅるい}の{試験|しけん}があるか、{試験|しけん}を{受|う}けるときのルール、そして{誰|だれ}が{成績|せいせき}を{決|き}めるかがわかります。',
   'B2', reading, conv, tags=['utbildning', 'universitet', 'prov'])
