import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.röntgenbild.1', defSv='En bild av skelettet eller av något annat inne i kroppen som har tagits med röntgen.',
 defJa='レントゲンで{撮|と}った、{骨|ほね}など{体|からだ}の{中|なか}の{写真|しゃしん}。',
 examples=[{'sv': 'Röntgenbilden visade att benet hade gått av.', 'ja': 'レントゲン{写真|しゃしん}で、{骨|ほね}が{折|お}れていることがわかりました。'}])
fix('s.optik.2', defSv='Linserna och glasen i en kamera eller ett annat instrument.',
 defJa='カメラなどの{器具|きぐ}の、レンズやガラスの{部分|ぶぶん}。')
fix('s.lupp.1', explanation={
 'sv': 'En lupp är ett slags glas som gör saker större. Den som lagar gamla tavlor och den som gör smycken eller klockor använder en lupp för att se detaljer som är för små för ögat. Vissa luppar sitter på ett band runt huvudet, så att man har båda händerna fria.',
 'ja': '「lupp」は{小|ちい}さな{拡大鏡|かくだいきょう}です。{古|ふる}い{絵|え}を{修復|しゅうふく}する{人|ひと}や、アクセサリー・{時計|とけい}をつくる{人|ひと}などが、{目|め}では{見|み}えない{細|こま}かいところを{見|み}るために{使|つか}います。{頭|あたま}にバンドでつけて、{両手|りょうて}を{使|つか}えるようにするルーペもあります。'})
fix('s.objektiv-noun.1', explanation={
 'sv': 'Objektivet är den del av en kamera eller ett mikroskop som tar emot ljuset från det man tittar på och gör en bild av det. På en kamera är objektivet den runda delen med linser längst fram, och man kan ofta byta det. På ett mikroskop sitter objektivet nära det lilla man tittar på. Lägg märke till att adjektivet objektiv betyder något helt annat.',
 'ja': '「objektiv（{対物|たいぶつ}レンズ）」は、{見|み}る{対象|たいしょう}からの{光|ひかり}を{受|う}けて{像|ぞう}をつくる、カメラや{顕微鏡|けんびきょう}の{部分|ぶぶん}です。カメラでは{前|まえ}にあるレンズの{入|はい}った{丸|まる}い{部分|ぶぶん}で、{交換|こうかん}できることが{多|おお}いです。{顕微鏡|けんびきょう}では、{見|み}る{小|ちい}さなものの{近|ちか}くにあります。{形容詞|けいようし}の「objektiv（{客観的|きゃっかんてき}な）」とは{意味|いみ}がまったく{違|ちが}うので{注意|ちゅうい}しましょう。'})
reading = ('Ljus, linser och strålning', [
 'Optik är vetenskapen om ljus och om hur vi ser. Redan omkring år 1000 visade forskaren Ibn al-Haytham i Kairo att vi ser för att ljuset kommer in i ögat. I dag används optik i allt från glasögon till kameror och mikroskop.',
 'Många instrument bygger på linser. En lupp är en enkel lins som gör att små saker ser större ut. I en kamera eller ett mikroskop är objektivet den lins som är närmast det man tittar på. Den tar emot ljuset och gör en bild av det.',
 'Ljus är en våg som oftast svänger åt alla håll. När ljus reflekteras mot vatten svänger det mest vågrätt. Det kallas polarisation. Därför kan det bli starkt blänk på en sjö en solig dag. Solglasögon med ett särskilt filter släpper bara igenom ljus som svänger lodrätt, och då försvinner det mesta av blänket. Ljusstyrkan blir lägre, och man kan se ner i vattnet.',
 'Vi människor märker inte polarisationen, men ett bi kan se den på himlen. Bina använder den för att hitta rätt, även när solen är bakom moln.',
 'Även strålning som vi inte kan se kan ge bilder. Röntgenstrålning går lätt genom huden men stoppas mer av skelettet. Därför syns skelettet tydligt på en röntgenbild. För mycket röntgenstrålning är farligt, så personalen går ut ur rummet när bilden tas.'],
 [ch('q1', 'detail', 'Vad visade Ibn al-Haytham?', ['Att vi ser för att ljuset kommer in i ögat', 'Att ögat skickar ut ljus', 'Att ljus svänger åt alla håll', 'Att bin kan se polarisation'],
     'Redan omkring år 1000 visade forskaren Ibn al-Haytham i Kairo att vi ser för att ljuset kommer in i ögat.', 'イブン・アル＝ハイサムは、{光|ひかり}が{目|め}に{入|はい}ってくるから{物|もの}が{見|み}えるのだと{示|しめ}しました。'),
  ch('q2', 'usage', 'Vilken del av kameran är närmast det man fotograferar?', ['Objektivet', 'Luppen', 'Filtret', 'Skärmen'],
     'I en kamera eller ett mikroskop är objektivet den lins som är närmast det man tittar på.', '{撮|と}るものにいちばん{近|ちか}いレンズを「objektiv（{対物|たいぶつ}レンズ）」と{言|い}います。'),
  tf('q3', 'inference', 'Med rätt solglasögon kan man lättare se fiskar i en sjö.', True,
     'Ljusstyrkan blir lägre, och man kan se ner i vattnet.', '{偏光|へんこう}フィルターのサングラスでぎらつきが{消|き}えると、{水|みず}の{中|なか}が{見|み}えるようになります。'),
  tf('q4', 'detail', 'Bin kan bara hitta rätt när solen syns.', False,
     'Bina använder den för att hitta rätt, även när solen är bakom moln.', 'ミツバチは{空|そら}の{偏光|へんこう}を{使|つか}って、{太陽|たいよう}が{雲|くも}に{隠|かく}れていても{道|みち}を{見|み}つけます。'),
  ch('q5', 'inference', 'Varför syns skelettet på en röntgenbild?', ['Skelettet stoppar mer av strålningen än huden', 'Skelettet lyser av sig självt', 'Huden stoppar all strålning', 'Strålningen svänger bara lodrätt'],
     'Röntgenstrålning går lätt genom huden men stoppas mer av skelettet.', 'X{線|せん}は{皮膚|ひふ}は{通|とお}りぬけやすいですが、{骨|ほね}ではより{多|おお}く{止|と}められるので、{骨|ほね}がはっきり{写|うつ}ります。')])
conv = ('Ni pratar om ljus, linser och bilder.',
 ['Har du solglasögon som tar bort blänk? När använder du dem?', 'Vad skulle du vilja titta på med en lupp eller ett mikroskop?',
  'Har du tagit en röntgenbild någon gång? Varför?', 'Vad tycker du är mest spännande med ljus?'])
fd(58, 'polarisation', 'Polarisation', '{偏光|へんこう}',
   'Lär dig förklara hur linser, filter och strålning används för att se och ta bilder, och varför vissa solglasögon tar bort blänk från vatten.',
   'レンズ、フィルター、{放射線|ほうしゃせん}が{物|もの}を{見|み}たり{写真|しゃしん}を{撮|と}ったりするのにどう{使|つか}われるか、そして{一部|いちぶ}のサングラスがなぜ{水面|すいめん}のぎらつきを{消|け}すのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'optik'])
