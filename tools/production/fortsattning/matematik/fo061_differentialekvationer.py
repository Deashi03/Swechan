import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.substitution.2', examples=[
 {'sv': 'Läkaren sa ja till substitution, så hon fick ett billigare läkemedel.', 'ja': '{医師|いし}が{別|べつ}の{薬|くすり}への{置|お}き{換|か}えを{認|みと}めたので、{彼女|かのじょ}はより{安|やす}い{薬|くすり}をもらえました。'}])
fix('s.modellera.1', examples=[
 {'sv': 'Forskarna modellerade hur sjukdomen spreds med en differentialekvation.', 'ja': '{研究者|けんきゅうしゃ}たちは、{病気|びょうき}がどのように{広|ひろ}がったかを{微分方程式|びぶんほうていしき}でモデル{化|か}しました。'},
 {'sv': 'Man kan modellera befolkningstillväxten med en exponentialfunktion.', 'ja': '{人口増加|じんこうぞうか}は{指数関数|しすうかんすう}でモデル{化|か}できます。'}])
fix('s.fördubblingstid.1', explanation={
 'sv': 'Fördubblingstiden används när något växer lika många procent varje år, till exempel pengar på ett konto eller en befolkning. Då är fördubblingstiden alltid lika lång: om en befolkning har fördubblats på 30 år, fördubblas den igen under de nästa 30 åren. Ett enkelt knep är att dela 70 med antalet procent: 7 procent ger ungefär 10 år.',
 'ja': '「fördubblingstid（{倍増時間|ばいぞうじかん}）」は、{口座|こうざ}のお{金|かね}や{人口|じんこう}のように、{毎年|まいとし}{同|おな}じ{割合|わりあい}で{増|ふ}えるものに{使|つか}います。そのとき{倍増時間|ばいぞうじかん}はいつも{同|おな}じです。{人口|じんこう}が30{年|ねん}で2{倍|ばい}になったなら、{次|つぎ}の30{年|ねん}でまた2{倍|ばい}になります。70 をパーセントの{数|かず}で{割|わ}るという{簡単|かんたん}な{方法|ほうほう}があり、7 パーセントならおよそ10{年|ねん}です。'})
reading = ('Ekvationer som beskriver förändring', [
 'Innan man kan lösa differentialekvationer behöver man några metoder för att integrera. Med substitution byter man ut en del av uttrycket mot en ny variabel, till exempel u, så att uppgiften blir enklare. Partiell integration använder man när man ska integrera en produkt, till exempel x gånger sinus x.',
 'En differentialekvation är en ekvation där lösningen är en funktion och där derivatan finns med. Ekvationen y′ = 2 säger att lutningen alltid är 2. Den allmänna lösningen är y = 2x + C. Den beskriver en hel familj av räta linjer, en för varje värde på C.',
 'Ofta kan man inte lösa ekvationen exakt. Då kan en dator rita ett riktningsfält, med små streck som visar lutningen i varje punkt. Om man följer strecken ser man hur lösningarna går.',
 'För att välja en enda lösning behöver man ett begynnelsevillkor, alltså ett värde som man känner till från början. Om y(0) = 3, blir den partikulära lösningen y = 2x + 3. I ett försök nollställer man därför klockan när man börjar mäta, så att starten blir t = 0.',
 'Differentialekvationer används för att modellera förändring. En befolkning som växer med 2 procent per år kan beskrivas med y′ = 0,02y. Lösningen är en exponentialfunktion, och fördubblingstiden blir ungefär 35 år.'],
 [ch('q1', 'usage', 'Vilken metod använder man för att integrera x gånger sinus x?', ['Partiell integration', 'Substitution', 'Ett riktningsfält', 'Ett begynnelsevillkor'],
     'Partiell integration använder man när man ska integrera en produkt, till exempel x gånger sinus x.', 'x × sin x のような{積|せき}を{積分|せきぶん}するときは{部分積分|ぶぶんせきぶん}を{使|つか}います。'),
  ch('q2', 'detail', 'Vad är den allmänna lösningen till y′ = 2?', ['y = 2x + C', 'y = 2x + 3', 'y = 2', 'y = 0,02y'],
     'Den allmänna lösningen är y = 2x + C.', 'y′ = 2 の{一般解|いっぱんかい}は y = 2x + C です。'),
  tf('q3', 'detail', 'Ett riktningsfält visar lutningen i många punkter.', True,
     'Då kan en dator rita ett riktningsfält, med små streck som visar lutningen i varje punkt.', '{方向場|ほうこうば}の{短|みじか}い{線|せん}は、それぞれの{点|てん}での{傾|かたむ}きを{示|しめ}します。'),
  tf('q4', 'inference', 'Utan ett begynnelsevillkor kan man välja en enda lösning.', False,
     'För att välja en enda lösning behöver man ett begynnelsevillkor, alltså ett värde som man känner till från början.', '{解|かい}を1つに{決|き}めるには{初期条件|しょきじょうけん}が{必要|ひつよう}です。'),
  ch('q5', 'detail', 'Hur lång är fördubblingstiden för en befolkning som växer med 2 procent per år?', ['Ungefär 35 år', 'Ungefär 2 år', 'Ungefär 10 år', 'Ungefär 70 år'],
     'Lösningen är en exponentialfunktion, och fördubblingstiden blir ungefär 35 år.', '{倍増時間|ばいぞうじかん}はおよそ35{年|ねん}です。')])
conv = ('Ni pratar om förändringar som man kan beskriva med matematik.',
 ['Vilka saker i samhället växer eller minskar med ungefär lika många procent varje år?', 'Hur skulle du modellera hur snabbt ett rykte sprids i en skola?',
  'Varför tror du att man nollställer klockan innan man börjar ett försök?', 'Vilket av orden i dag var svårast att förstå? Hur skulle du förklara det?'])
fo(61, 'differentialekvationer', 'Differentialekvationer', '{微分方程式|びぶんほうていしき}',
   'Lär dig förklara vad en differentialekvation är, hur man väljer en enda lösning med ett känt startvärde och hur sådana ekvationer används för att beskriva tillväxt.',
   '{微分方程式|びぶんほうていしき}とは{何|なに}か、わかっている{最初|さいしょ}の{値|あたい}を{使|つか}ってどう{解|かい}を1つに{決|き}めるか、そうした{方程式|ほうていしき}が{増加|ぞうか}を{表|あらわ}すのにどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'analys'])
