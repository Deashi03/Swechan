import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.mening.4',
 defSv='En grupp ord som tillsammans säger något helt. När man skriver börjar den med stor bokstav och slutar med ”.”, ”?” eller ”!”.',
 defJa='いくつかの{言葉|ことば}が{集|あつ}まって、ひとまとまりのことを{言|い}うもの。{書|か}くときは{大文字|おおもじ}で{始|はじ}まり、「.」「?」「!」で{終|お}わる。')
fix('s.satsdel.1', examples=[
 {'sv': 'I meningen ”Kenji läser en bok” finns tre satsdelar.', 'ja': '「Kenji läser en bok（ケンジは{本|ほん}を{読|よ}む）」という{文|ぶん}には、{三|みっ}つの{成分|せいぶん}があります。'},
 {'sv': 'Läraren bad oss att hitta alla satsdelar.', 'ja': '{先生|せんせい}は、すべての{文|ぶん}の{成分|せいぶん}を{見|み}つけるように{言|い}いました。'}])
fix('s.predikat.1', examples=[
 {'sv': 'I ”Kenji har läst boken” är ”har läst” predikat.', 'ja': '「Kenji har läst boken（ケンジはその{本|ほん}を{読|よ}んだ）」では、「har läst」が{述語|じゅつご}です。'},
 {'sv': 'I svenska meningar som inte är frågor står predikatet nästan alltid på andra plats.', 'ja': '{疑問文|ぎもんぶん}ではないスウェーデン{語|ご}の{文|ぶん}では、{述語|じゅつご}はほとんどいつも{二番目|にばんめ}の{位置|いち}に{来|き}ます。'}])
fix('s.objekt.3', explanation={
 'sv': 'Objektet svarar på frågan vad eller vem: Vad läser Kenji? En bok. På japanska visar det lilla ordet を vad som är objekt, men på svenska visar ordföljden det: objektet står efter verbet. Därför betyder ”Hunden biter mannen” något annat än ”Mannen biter hunden”.',
 'ja': '{目的語|もくてきご}は「{何|なに}を」「{誰|だれ}を」という{質問|しつもん}に{答|こた}えます。Vad läser Kenji?（ケンジは{何|なに}を{読|よ}んでいますか）― En bok（{本|ほん}です）。{日本語|にほんご}では{小|ちい}さな{言葉|ことば}「を」が{目的語|もくてきご}を{示|しめ}しますが、スウェーデン{語|ご}では{語順|ごじゅん}が{示|しめ}します。{目的語|もくてきご}は{動詞|どうし}の{後|あと}に{来|き}ます。そのため「Hunden biter mannen（{犬|いぬ}が{男|おとこ}をかむ）」と「Mannen biter hunden（{男|おとこ}が{犬|いぬ}をかむ）」は{意味|いみ}が{違|ちが}います。'})
fix('s.objekt.1',
 defSv='En bostad som säljs. Ordet används av dem som säljer bostäder.',
 defJa='{売|う}りに{出|だ}されている{住|す}まい。{住|す}まいを{売|う}る{仕事|しごと}の{人|ひと}が{使|つか}う{言葉|ことば}。',
 examples=[{'sv': 'Det här objektet ligger nära havet.', 'ja': 'この{物件|ぶっけん}は{海|うみ}の{近|ちか}くにあります。'},
           {'sv': 'Just nu finns tre nya objekt i samma område.', 'ja': '{今|いま}、{同|おな}じ{地域|ちいき}に{新|あたら}しい{物件|ぶっけん}が3つあります。'}])
fix('s.böja.1', defSv='Göra så att något inte längre är rakt.')
fix('s.ordbildning.1', explanation={
 'sv': 'Om man kan lite ordbildning förstår man många ord som man aldrig har sett: en tandläkare är en läkare för tänderna. De två vanligaste sätten är att sätta ihop två ord och att lägga till en kort del före eller efter ett ord, som o- i ovanlig.',
 'ja': '{語形成|ごけいせい}が{少|すこ}しわかると、{見|み}たことのない{言葉|ことば}もたくさん{理解|りかい}できます。「tandläkare」は{歯|は}（tand）のための{医者|いしゃ}（läkare）です。もっとも{多|おお}い{方法|ほうほう}は、{二|ふた}つの{言葉|ことば}を{組|く}み{合|あ}わせることと、「ovanlig（{珍|めずら}しい）」の「o-」のように、{言葉|ことば}の{前|まえ}や{後|あと}に{短|みじか}い{部分|ぶぶん}をつけることです。'})
fix('s.sammansättning.2', explanation={
 'sv': 'På svenska skriver man sammansättningar som ett enda ord, utan mellanrum: kaffekopp, inte kaffe kopp. Därför kan svenska ord bli mycket långa, till exempel universitetslärare.',
 'ja': 'スウェーデン{語|ご}では、{複合語|ふくごうご}をスペースなしで{一語|いちご}として{書|か}きます。「kaffe kopp」ではなく「kaffekopp（コーヒーカップ）」です。そのため、「universitetslärare（{大学|だいがく}の{教員|きょういん}）」のように、とても{長|なが}い{言葉|ことば}ができます。'})
fix('s.sammansättning.1', examples=[
 {'sv': 'Provet visar metallens sammansättning.', 'ja': '{検査|けんさ}によって、その{金属|きんぞく}の{組成|そせい}がわかります。'},
 {'sv': 'Sammansättningen av jorden var annorlunda längre ner.', 'ja': 'もっと{深|ふか}いところでは、{土|つち}の{組成|そせい}が{違|ちが}っていました。'}])
reading = ('Hur meningar och ord är byggda', [
 'En mening är en grupp ord som tillsammans säger något helt. Varje mening kan delas i satsdelar. En satsdel är en del av meningen som har en egen uppgift, och den kan vara ett eller flera ord.',
 'Subjektet säger vem eller vad som gör något. Predikatet är meningens verb och säger vad subjektet gör. Objektet säger vem eller vad något händer med. I meningen ”Sara läser en bok” är Sara subjekt, läser predikat och en bok objekt.',
 'Svensk ordföljd är annorlunda än japansk. På japanska kommer verbet sist, men på svenska står predikatet nästan alltid på andra plats. Därför säger man ”I dag läser Sara en bok” och inte ”I dag Sara läser en bok”.',
 'Orden i en mening ändrar ofta form. Man böjer verb efter tid, som läser och läste, och substantiv efter antal, som bok och böcker.',
 'Ett stort ordförråd gör det lättare att läsa. Men man behöver inte lära sig varje ord för sig. Ordbildning betyder att man gör nya ord av ord som redan finns. Ett ord som består av två ord kallas en sammansättning, till exempel sjukhus och fotboll. Den som känner till delarna kan ofta förstå ett helt nytt ord.'],
 [ch('q1', 'detail', 'Vilken satsdel är ”en bok” i meningen ”Sara läser en bok”?', ['Objekt', 'Subjekt', 'Predikat', 'Ordföljd'],
     'I meningen ”Sara läser en bok” är Sara subjekt, läser predikat och en bok objekt.', '「en bok（{本|ほん}を）」は{目的語|もくてきご}です。'),
  tf('q2', 'detail', 'På svenska kommer verbet sist i meningen.', False,
     'På japanska kommer verbet sist, men på svenska står predikatet nästan alltid på andra plats.',
     '{動詞|どうし}が{最後|さいご}に{来|く}るのは{日本語|にほんご}です。スウェーデン{語|ご}では2{番目|ばんめ}に{来|き}ます。'),
  ch('q3', 'usage', 'Vilken mening har rätt ordföljd?', ['I dag läser Sara en bok.', 'I dag Sara läser en bok.', 'I dag Sara en bok läser.', 'I dag en bok Sara läser.'],
     'Därför säger man ”I dag läser Sara en bok” och inte ”I dag Sara läser en bok”.', '{述語|じゅつご}（läser）は2{番目|ばんめ}の{位置|いち}に{来|き}ます。'),
  tf('q4', 'inference', 'Den som kan orden ”kaffe” och ”kopp” kan förstå ordet ”kaffekopp”.', True,
     'Den som känner till delarna kan ofta förstå ett helt nytt ord.', '{複合語|ふくごうご}の{部分|ぶぶん}がわかれば、{新|あたら}しい{言葉|ことば}も{理解|りかい}できます。'),
  ch('q5', 'usage', 'Vad är ”fotboll”?', ['En sammansättning', 'Ett predikat', 'En ordföljd', 'Ett subjekt'],
     'Ett ord som består av två ord kallas en sammansättning, till exempel sjukhus och fotboll.', '「fotboll」は「fot（{足|あし}）」と「boll（ボール）」からできた{複合語|ふくごうご}です。')])
conv = ('Ni pratar om svensk grammatik och om hur man lär sig nya ord.',
 ['Vad är svårast med svensk ordföljd för dig?', 'Vilka långa svenska sammansättningar känner du till?',
  'Hur gör du för att få ett större ordförråd?', 'Finns det något som liknar svenska sammansättningar på japanska?'])
gk(62, 'satsdelar-och-ordbildning', 'Satsdelar och ordbildning', '{文|ぶん}の{成分|せいぶん}と{語形成|ごけいせい}',
   'Lär dig vad delarna i en svensk mening heter, varför verbet står på andra plats och hur man kan förstå nya ord genom att se vilka ord de är byggda av.',
   'スウェーデン{語|ご}の{文|ぶん}の{各部分|かくぶぶん}の{名前|なまえ}、{動詞|どうし}が2{番目|ばんめ}に{来|く}る{理由|りゆう}、そして{新|あたら}しい{言葉|ことば}がどんな{言葉|ことば}からできているかを{見|み}て{理解|りかい}する{方法|ほうほう}を{学|まな}びます。',
   'B1', reading, conv, tags=['språk', 'grammatik'])
