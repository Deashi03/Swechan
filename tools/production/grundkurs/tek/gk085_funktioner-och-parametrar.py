import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# "program", "returnera" och "algoritm" är ännu inte kända på vägen.
fix('s.funktion.3', explanation={
    'sv': 'En funktion är som en liten maskin i koden: man stoppar in något, och den gör sitt arbete. Man skriver den en gång och kan sedan använda den många gånger.',
    'ja': '{関数|かんすう}は、コードの{中|なか}の{小|ちい}さな{機械|きかい}のようなものです。{何|なに}かを{入|い}れると、{自分|じぶん}の{仕事|しごと}をします。{一度|いちど}{書|か}けば、{何度|なんど}でも{使|つか}えます。'})
fix('s.delproblem.1', explanation={
    'sv': 'Ett delproblem är en bit av ett större problem. Många svåra uppgifter blir lättare om man delar upp dem i delproblem och löser dem ett i taget. Ibland är delproblemen av samma sort som det stora problemet, bara mindre.',
    'ja': '「delproblem」は、より{大|おお}きな{問題|もんだい}の{一部|いちぶ}です。{難|むずか}しい{課題|かだい}の{多|おお}くは、{部分問題|ぶぶんもんだい}に{分|わ}けて{一|ひと}つずつ{解|と}けば{簡単|かんたん}になります。{部分問題|ぶぶんもんだい}が{大|おお}きな{問題|もんだい}と{同|おな}じ{種類|しゅるい}で、{小|ちい}さいだけのこともあります。'})
fix('s.parameter.2',
    examples=[{'sv': 'Funktionen har två parametrar: ett namn och en ålder.', 'ja': 'その{関数|かんすう}には「{名前|なまえ}」と「{年齢|ねんれい}」という{二|ふた}つのパラメーターがあります。'},
              {'sv': 'Om du ändrar parametern, får du ett annat svar.', 'ja': 'パラメーターを{変|か}えると、{違|ちが}う{答|こた}えが{出|で}ます。'}],
    explanation={'sv': 'En parameter är som en tom plats i funktionen som fylls i varje gång man använder den. En funktion som räknar ut priset för flera varor kan till exempel ha parametrarna pris och antal. Värdet som man skickar med kallas ibland argument, men i vardagen säger många programmerare parameter om båda. Parametrarna är det som går in i funktionen, och det som funktionen ger tillbaka är det som kommer ut.',
                 'ja': 'パラメーターは、{関数|かんすう}の{中|なか}の{空|あ}いた{場所|ばしょ}のようなもので、{関数|かんすう}を{使|つか}うたびにそこが{埋|う}められます。たとえば{何個|なんこ}かの{商品|しょうひん}の{値段|ねだん}を{計算|けいさん}する{関数|かんすう}なら、「{値段|ねだん}」と「{個数|こすう}」というパラメーターを{持|も}つでしょう。{実際|じっさい}に{渡|わた}す{値|あたい}は「argument（{引数|ひきすう}）」と{呼|よ}ばれることもありますが、ふだんは{両方|りょうほう}を「parameter」と{言|い}うプログラマーが{多|おお}いです。パラメーターは{関数|かんすう}に{入|はい}るもので、{関数|かんすう}が{返|かえ}すものは{出|で}てくるものです。'})
fix('s.parameter.1', defSv='Ett tal i en modell som man kan ändra för att beskriva olika situationer, till exempel hur fort en sjukdom sprids.',
    defJa='モデルの{中|なか}の、いろいろな{状況|じょうきょう}を{表|あらわ}すために{変|か}えられる{数|かず}。たとえば{病気|びょうき}が{広|ひろ}がる{速|はや}さ。',
    examples=[{'sv': 'Om vi ändrar parametern, får vi ett annat resultat.', 'ja': 'パラメーターを{変|か}えると、{違|ちが}う{結果|けっか}になります。'},
              {'sv': 'Hastigheten är en viktig parameter i modellen.', 'ja': '{速|はや}さは、そのモデルの{重要|じゅうよう}なパラメーターです。'}])
fix('s.parameter.3', defSv='När en dator lär sig: ett av de många tal inne i en modell som ändras när modellen lär sig, och som bestämmer vilka svar den ger.',
    defJa='コンピューターが{学習|がくしゅう}するときの、モデルの{中|なか}にあるたくさんの{数|かず}の{一|ひと}つ。モデルが{学|まな}ぶときに{変|か}わり、モデルの{答|こた}えを{決|き}める。')
fix('s.anropa.2', defSv='Få en funktion att börja arbeta från en annan del av koden.', defJa='コードの{別|べつ}の{部分|ぶぶん}から{関数|かんすう}を{動|うご}かす。',
    examples=[{'sv': 'Koden anropar funktionen varje gång du trycker på knappen.', 'ja': 'ボタンを{押|お}すたびに、コードはその{関数|かんすう}を{呼|よ}び{出|だ}します。'},
              {'sv': 'Vi anropar funktionen med parametern 10.', 'ja': 'パラメーターを10にして{関数|かんすう}を{呼|よ}び{出|だ}します。'}],
    explanation={'sv': 'Att anropa en funktion betyder att man ber den göra sitt arbete. Man skriver funktionens namn och de parametrar som den behöver. Funktionen gör då sitt arbete och ger ofta tillbaka ett svar. Man skriver en funktion en gång, men man kan anropa den många gånger.',
                 'ja': '{関数|かんすう}を「anropa（{呼|よ}び{出|だ}す）」とは、その{関数|かんすう}に{仕事|しごと}をするよう{頼|たの}むことです。{関数|かんすう}の{名前|なまえ}と、{必要|ひつよう}なパラメーターを{書|か}きます。すると{関数|かんすう}は{仕事|しごと}をして、たいてい{答|こた}えを{返|かえ}します。{関数|かんすう}は{一度|いちど}{書|か}けば、{何度|なんど}でも{呼|よ}び{出|だ}せます。'})
fix('s.anropa.1', examples=[{'sv': 'Båten anropade hamnen via radio.', 'ja': '{船|ふね}は{無線|むせん}で{港|みなと}に{呼|よ}びかけました。'},
                            {'sv': 'Flygledaren anropar planet två gånger men får inget svar.', 'ja': '{管制官|かんせいかん}は{飛行機|ひこうき}に2{回|かい}{呼|よ}びかけましたが、{返事|へんじ}がありません。'}])
fix('s.indata.1', defSv='Det som man ger datorn eller en funktion att arbeta med, till exempel en lista med tal.',
    defJa='コンピューターや{関数|かんすう}に{与|あた}えて{処理|しょり}させるもの。たとえば{数|かず}のリスト。',
    examples=[{'sv': 'Funktionen tar en lista med namn som indata.', 'ja': 'その{関数|かんすう}は{名前|なまえ}のリストを{入力|にゅうりょく}データとして{受|う}け{取|と}ります。'},
              {'sv': 'Om indatan är dubbelt så stor kan datorn behöva dubbelt så lång tid.', 'ja': '{入力|にゅうりょく}データが{二倍|にばい}になると、コンピューターに{二倍|にばい}の{時間|じかん}がかかることがあります。'}],
    explanation={'sv': 'Indata är det som går in i koden. Det kan vara tal, text eller bilder. Det som kommer ut kallas resultatet. När man talar om hur snabb koden är, frågar man hur tiden växer när indatan blir större, till exempel när en lista som ska sorteras blir längre.',
                 'ja': '「indata」はコードに{入|はい}るものです。{数|かず}、{文章|ぶんしょう}、{画像|がぞう}などがあります。{出|で}てくるものは「resultat（{結果|けっか}）」と{呼|よ}びます。コードの{速|はや}さについて{話|はな}すときは、{並|なら}べ{替|か}えるリストが{長|なが}くなるなど、{入力|にゅうりょく}データが{大|おお}きくなると{時間|じかん}がどう{増|ふ}えるかを{考|かんが}えます。'})
fix('s.beräkna.1', explanation={
    'sv': 'Att beräkna betyder att räkna ut något, ofta noggrant och med hjälp av en dator. Ordet är lite mer formellt än räkna ut.',
    'ja': '「beräkna」は、{何|なに}かを{計算|けいさん}して{求|もと}めることで、コンピューターを{使|つか}って{正確|せいかく}に{行|おこな}うことが{多|おお}いです。「räkna ut」より{少|すこ}しかたい{言葉|ことば}です。'})

reading = ('Kod som man kan använda igen', [
 'När koden blir lång finns ofta samma rader på flera ställen. Då är det dags för en funktion. En funktion är en del av koden med ett eget namn. Den gör en viss uppgift, och man kan använda den många gånger. Först måste man namnge funktionen. Namnet bör säga vad funktionen gör, till exempel räknaPris.',
 'Ett stort problem är ofta lättare om man delar upp det i delproblem. Varje delproblem kan bli en egen funktion. Sedan löser man dem steg för steg, ett i taget.',
 'De flesta funktioner behöver något att arbeta med. Det man ger funktionen kallas parameter. En funktion som ska beräkna ett pris kan till exempel ha två parametrar: priset för en vara och antalet varor.',
 'När man vill använda funktionen anropar man den. Man skriver funktionens namn och skickar med de värden som den behöver. Funktionen tar emot värdena, räknar och ger tillbaka svaret.',
 'Det som går in i en funktion kallas indata. Det kan vara tal, text eller bilder. Det som kommer ut kallas resultat. Om indatan är 50 kronor och 3 varor, blir resultatet 150 kronor.'],
 [ch('q1', 'detail', 'När är det dags att skriva en funktion, enligt texten?', ['När samma rader finns på flera ställen', 'När koden är mycket kort', 'När datorn är för långsam', 'När man har glömt ett tecken'],
     'När koden blir lång finns ofta samma rader på flera ställen. Då är det dags för en funktion.', '{同|おな}じ{行|ぎょう}がいくつもの{場所|ばしょ}にあるときは、{関数|かんすう}を{作|つく}るときです。'),
  tf('q2', 'detail', 'Namnet på en funktion bör säga vad funktionen gör.', True,
     'Namnet bör säga vad funktionen gör, till exempel räknaPris.', '{関数|かんすう}の{名前|なまえ}は、その{関数|かんすう}が{何|なに}をするかを{表|あらわ}すのがよいです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag skriver funktionens namn och … den med två värden.”', ['anropar', 'namnger', 'beräknar', 'tar emot'],
     'När man vill använda funktionen anropar man den.', '{関数|かんすう}を{使|つか}いたいときは、それを「anropa（{呼|よ}び{出|だ}す）」します。'),
  tf('q4', 'inference', 'När man räknar ut priset för 3 varor à 50 kronor är indatan 150 kronor.', False,
     'Om indatan är 50 kronor och 3 varor, blir resultatet 150 kronor.', '{入力|にゅうりょく}データは50クローナと3{個|こ}で、150クローナは{結果|けっか}です。'),
  ch('q5', 'inference', 'Varför delar man upp ett stort problem i delproblem?', ['Det blir lättare att lösa', 'Datorn måste alltid ha det så', 'Koden blir längre', 'Man behöver inga parametrar då'],
     'Ett stort problem är ofta lättare om man delar upp det i delproblem.', '{大|おお}きな{問題|もんだい}は、{部分問題|ぶぶんもんだい}に{分|わ}けると{解|と}きやすくなることが{多|おお}いからです。')])
conv = ('Ni pratar om hur man delar upp ett stort arbete i mindre delar, i kod och i livet.',
 ['Tänk på ett stort arbete du har gjort. Hur delade du upp det i delproblem?', 'Vilka saker gör du steg för steg varje morgon?',
  'Om du skulle skriva en funktion för något i vardagen, vad skulle den göra och vilka parametrar skulle den ha?', 'Hur namnger du filer och mappar på din dator? Är det lätt att hitta dem sedan?'])
gk(85, 'funktioner-och-parametrar', 'Funktioner och parametrar', '{関数|かんすう}とパラメーター',
   'Lär dig förklara vad en funktion är, hur man ger den värden att arbeta med och varför det hjälper att dela upp ett stort problem i mindre delar.',
   '{関数|かんすう}とは{何|なに}か、{関数|かんすう}に{処理|しょり}する{値|あたい}をどう{渡|わた}すか、そして{大|おお}きな{問題|もんだい}を{小|ちい}さく{分|わ}けるとなぜ{役|やく}に{立|た}つかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'datorer'])
