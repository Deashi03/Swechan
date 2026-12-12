import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förled.1', explanation={
 'sv': 'Förledet säger mer om den sista delen av ordet. En sommarstuga och en skolstuga är båda stugor, men förledet visar vilken sorts stuga det är. Förledet står alltid först i ordet.',
 'ja': '{前部要素|ぜんぶようそ}は、{言葉|ことば}の{最後|さいご}の{部分|ぶぶん}を{詳|くわ}しく{説明|せつめい}します。sommarstuga（{夏|なつ}の{別荘|べっそう}）も skolstuga（{学校|がっこう}の{小屋|こや}）も stuga（{小屋|こや}）ですが、{前部要素|ぜんぶようそ}がどんな{小屋|こや}かを{示|しめ}しています。{前部要素|ぜんぶようそ}はいつも{言葉|ことば}の{最初|さいしょ}に{来|き}ます。'})
fix('s.stam.3',
 defSv='Det stora röret som går rakt ner genom ett hus och som tar emot smutsigt vatten från alla våningar.',
 defJa='{建物|たてもの}を{上|うえ}から{下|した}までまっすぐ{通|とお}り、すべての{階|かい}の{汚|よご}れた{水|みず}を{受|う}ける{太|ふと}い{管|かん}。')
fix('s.särskrivning.1', examples=[
 {'sv': 'Läraren hittade tre särskrivningar i min text.', 'ja': '{先生|せんせい}は、{私|わたし}の{作文|さくぶん}に{複合語|ふくごうご}の{分|わ}かち{書|が}きを3つ{見|み}つけました。'},
 {'sv': 'Särskrivningar kan ändra betydelsen: en ”sjuk sköterska” är inte samma sak som en sjuksköterska.', 'ja': '{分|わ}けて{書|か}くと{意味|いみ}が{変|か}わることがあります。「sjuk sköterska（{病気|びょうき}の{看護師|かんごし}）」は「sjuksköterska（{看護師|かんごし}）」と{同|おな}じではありません。'}])
fix('s.bindestreck.1',
 defSv='Ett kort streck mellan två delar av ett ord, till exempel i 50-tal och 1900-talet.',
 defJa='{言葉|ことば}の{二|ふた}つの{部分|ぶぶん}の{間|あいだ}に{入|い}れる{短|みじか}い{線|せん}。たとえば「50-tal（50{年代|ねんだい}）」や「1900-talet（1900{年代|ねんだい}）」。',
 examples=[{'sv': 'Man skriver 50-tal med bindestreck.', 'ja': '「50-tal（50{年代|ねんだい}）」はハイフンをつけて{書|か}きます。'}],
 explanation={'sv': 'Bindestreck använder man bland annat när en del av ordet är en bokstav, en förkortning eller en siffra, som i 50-tal och 1900-talet. Andra sammansättningar skriver man utan bindestreck.',
              'ja': 'ハイフンは、50-tal（50{年代|ねんだい}）や 1900-talet（1900{年代|ねんだい}）のように、{言葉|ことば}の{一部|いちぶ}が{文字|もじ}、{略語|りゃくご}、{数字|すうじ}のときなどに{使|つか}います。ほかの{複合語|ふくごうご}はハイフンなしで{書|か}きます。'})
fix('s.prefix.1',
 examples=[{'sv': 'Prefixet o- ger ordet motsatt betydelse: vanlig och ovanlig.', 'ja': '{接頭辞|せっとうじ}「o-」は、{言葉|ことば}に{反対|はんたい}の{意味|いみ}を{与|あた}えます：vanlig（ふつうの）と ovanlig（{珍|めずら}しい）。'}],
 explanation={'sv': 'Ett vanligt svenskt prefix är o-, som i ofarlig och ovanlig. Prefixet o- fungerar ungefär som ett japanskt tecken som betyder ”inte”.',
              'ja': 'スウェーデン{語|ご}でよく{使|つか}う{接頭辞|せっとうじ}に、ofarlig（{無害|むがい}な）や ovanlig（{珍|めずら}しい）の「o-」があります。「o-」は、「{不|ふ}」のように「〜でない」を{表|あらわ}す{漢字|かんじ}に{近|ちか}い{働|はたら}きをします。'})
reading = ('Ord i delar och i ordboken', [
 'Många svenska ord är sammansättningar. Den första delen kallas förled och den sista efterled. I ordet tandläkare är tand förled och läkare efterled. Efterledet säger vad saken är, och förledet säger vilken sorts sak det är: en tandläkare är en läkare, inte en tand.',
 'En sammansättning skriver man som ett ord. Om man delar upp den i två ord blir det en särskrivning, och då kan betydelsen ändras. Ibland sätter man ett bindestreck mellan delarna, till exempel när en del är en siffra, som i 50-tal.',
 'Man kan också bygga ord med ett prefix, en kort del före ordet. Prefixet o- gör att ordet får motsatt betydelse: vanlig blir ovanlig. Den del av ett ord som inte ändras när ordet böjs kallas stam. I läser och läste är stammen läs-.',
 'Språket ändras hela tiden. Nya saker behöver nya ord, och varje år kommer det nyord. Många ord blir också kortare: bio är ett kortord för biograf. Ett kortord säger man precis som det står.',
 'När man inte förstår ett ord kan man slå upp det i en ordbok. Det ord som man letar efter kallas uppslagsord. Verb står ofta som uppslagsord i formen springa, inte sprang. Långa sammansättningar har ofta inget eget uppslagsord, och då får man slå upp delarna var för sig.'],
 [ch('q1', 'detail', 'Vilken del av ordet ”tandläkare” är efterled?', ['läkare', 'tand', 'tandläkare', 'ett bindestreck'],
     'I ordet tandläkare är tand förled och läkare efterled.', '「tandläkare」の{後部要素|こうぶようそ}は「läkare（{医者|いしゃ}）」です。'),
  tf('q2', 'detail', 'En särskrivning kan ändra betydelsen av ett ord.', True,
     'Om man delar upp den i två ord blir det en särskrivning, och då kan betydelsen ändras.', '{複合語|ふくごうご}を{分|わ}けて{書|か}くと、{意味|いみ}が{変|か}わることがあります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Bio är ett … för biograf.”', ['kortord', 'prefix', 'nyord', 'uppslagsord'],
     'Många ord blir också kortare: bio är ett kortord för biograf.', '「bio」は「biograf（{映画館|えいがかん}）」を{短|みじか}くした{短縮語|たんしゅくご}（kortord）です。'),
  tf('q4', 'inference', 'Om man inte hittar en lång sammansättning i ordboken kan man slå upp förledet och efterledet.', True,
     'Långa sammansättningar har ofta inget eget uppslagsord, och då får man slå upp delarna var för sig.',
     '{長|なが}い{複合語|ふくごうご}が{辞書|じしょ}にないときは、{部分|ぶぶん}を{別々|べつべつ}に{引|ひ}けばよいです。'),
  ch('q5', 'usage', 'Vad gör prefixet o- i ordet ”ovanlig”?', ['Det ger ordet motsatt betydelse', 'Det gör ordet kortare', 'Det gör ordet till ett nyord', 'Det gör ordet till ett verb'],
     'Prefixet o- gör att ordet får motsatt betydelse: vanlig blir ovanlig.', '「o-」は{言葉|ことば}に{反対|はんたい}の{意味|いみ}を{与|あた}えます。')])
conv = ('Ni pratar om hur svenska ord är byggda och hur man använder en ordbok.',
 ['Vilken ordbok eller app använder du när du läser svenska?', 'Vilka svenska kortord känner du till? Finns det liknande ord på japanska?',
  'Har du sett en rolig särskrivning?', 'Vilka nyord har kommit till japanskan de senaste åren?'])
gk(64, 'ordens-delar-och-ordboken', 'Ordens delar och ordboken', '{言葉|ことば}の{部分|ぶぶん}と{辞書|じしょ}',
   'Lär dig vad de olika delarna i ett svenskt ord heter, hur man skriver sammansättningar rätt, hur nya ord kommer till och hur man hittar ett ord i ordboken.',
   'スウェーデン{語|ご}の{言葉|ことば}の{各部分|かくぶぶん}の{名前|なまえ}、{複合語|ふくごうご}の{正|ただ}しい{書|か}き{方|かた}、{新|あたら}しい{言葉|ことば}がどのように{生|う}まれるか、そして{辞書|じしょ}で{言葉|ことば}を{見|み}つける{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['språk', 'ordbildning'])
