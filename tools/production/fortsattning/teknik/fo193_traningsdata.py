import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.missvisande.1', explanation={
 'sv': 'Något är missvisande när det inte är direkt fel, men ändå får en att tro något som inte stämmer. Ett vanligt exempel är ett stapeldiagram där skalan börjar på 90 i stället för 0: då ser en liten skillnad jättestor ut. Vilseledande betyder nästan samma sak, men används oftare när någon vill lura andra, till exempel i reklam.',
 'ja': '「missvisande」は、はっきり{間違|まちが}っているわけではないのに、{本当|ほんとう}ではないことを{信|しん}じさせてしまう{状態|じょうたい}です。よくある{例|れい}は、{目盛|めも}りが0ではなく90から{始|はじ}まる{棒|ぼう}グラフで、{小|ちい}さな{差|さ}がとても{大|おお}きく{見|み}えてしまいます。「vilseledande（{誤解|ごかい}させる）」もほとんど{同|おな}じ{意味|いみ}ですが、{広告|こうこく}のように{誰|だれ}かが{人|ひと}をだまそうとするときによく{使|つか}います。'})
fix('s.maskininlärning.1', explanation={
 'sv': 'Maskininlärning är en del av artificiell intelligens. Datorn får se många exempel, till exempel tusentals bilder av katter, och hittar själv mönster i dem. Sedan kan den känna igen en katt på en ny bild, fast ingen har skrivit en regel för hur en katt ser ut.',
 'ja': '「maskininlärning」は{人工知能|じんこうちのう}の{一分野|いちぶんや}です。コンピューターは、たとえば{何千枚|なんぜんまい}もの{猫|ねこ}の{写真|しゃしん}のようなたくさんの{例|れい}を{見|み}て、{自分|じぶん}でパターンを{見|み}つけます。そうすると、{猫|ねこ}の{見|み}た{目|め}のルールを{誰|だれ}も{書|か}いていないのに、{新|あたら}しい{写真|しゃしん}の{猫|ねこ}を{見分|みわ}けられるようになります。'})
fix('s.överskrida.1', explanation={
 'sv': 'Att överskrida betyder att gå över en gräns som är satt i förväg: en budget, en tidsgräns, en hastighet eller en högsta längd. Om man överskrider gränsen för hur lång en text får vara, får man ofta ett felmeddelande. Ordet är formellt; i vardagen säger man att något är för långt eller att man går över gränsen.',
 'ja': '「överskrida」は、あらかじめ{決|き}められた{限度|げんど}を{超|こ}えることです。{予算|よさん}、{期限|きげん}、{速度|そくど}、{最大|さいだい}の{長|なが}さなどに{使|つか}います。{文章|ぶんしょう}の{長|なが}さの{上限|じょうげん}を{超|こ}えると、エラーメッセージが{出|で}ることがよくあります。かたい{言葉|ことば}で、ふだんは「för långt（{長|なが}すぎる）」や「gå över gränsen（{限度|げんど}を{超|こ}える）」と{言|い}います。'})
fix('s.korta-ner.1', examples=[
 {'sv': 'Kan du korta ner texten till en halv sida?', 'ja': 'この{文章|ぶんしょう}を{半|はん}ページに{縮|ちぢ}めてもらえますか。'},
 {'sv': 'När hon hade kortat ner texten, var den mycket lättare att läsa.', 'ja': '{彼女|かのじょ}が{文章|ぶんしょう}を{短|みじか}くすると、ずっと{読|よ}みやすくなりました。'}])
reading = ('Det som en modell lär sig av', [
 'Maskininlärning betyder att en dator lär sig av många exempel, i stället för att få alla regler av en människa. De exempel som datorn lär sig av kallas träningsdata. Det kan vara bilder, texter, ljud eller siffror.',
 'Ofta behöver varje exempel ett rätt svar. Om modellen ska känna igen svampar, får varje bild en etikett med namnet på svampen. Människor sätter etiketterna, ofta för hand. Om etiketterna är fel, lär sig modellen fel saker.',
 'En modell kan inte bli bättre än sina träningsdata. Om en datamängd bara har bilder från sommaren, klarar modellen sällan bilder från vintern. Datan är då skev: den ger inte en riktig bild av verkligheten. Resultaten kan bli missvisande, även om de ser bra ut på en instrumentpanel med fina diagram.',
 'Språkmodeller lär sig av enorma mängder text. När man sedan använder en språkmodell finns det också en gräns för hur mycket text den kan ta hänsyn till på en gång. Den gränsen kallas kontextfönster och mäts i token.',
 'Om ett dokument överskrider gränsen, kan modellen inte läsa allt. Då kan man korta ner texten eller dela den i flera delar. Annars ”glömmer” modellen det som hamnar utanför fönstret.'],
 [ch('q1', 'detail', 'Vad kallas de exempel som en dator lär sig av?', ['Träningsdata', 'Etiketter', 'Kontextfönster', 'Token'],
     'De exempel som datorn lär sig av kallas träningsdata.', 'コンピューターが{学|まな}ぶための{例|れい}は「träningsdata（{訓練|くんれん}データ）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'Datorn sätter själv etiketterna på bilderna.', False,
     'Människor sätter etiketterna, ofta för hand.', 'ラベルをつけるのは{人間|にんげん}で、{手作業|てさぎょう}のことが{多|おお}いです。'),
  ch('q3', 'usage', 'Vilket ord beskriver data som inte ger en riktig bild av verkligheten?', ['Skev', 'Människoliknande', 'Konstant', 'Ofullständig'],
     'Datan är då skev: den ger inte en riktig bild av verkligheten.', '{現実|げんじつ}を{正|ただ}しく{表|あらわ}していないデータは「skev（{偏|かたよ}った）」と{言|い}います。'),
  tf('q4', 'inference', 'Ett resultat som ser bra ut på en instrumentpanel kan ändå vara fel.', True,
     'Resultaten kan bli missvisande, även om de ser bra ut på en instrumentpanel med fina diagram.', 'ダッシュボードで{良|よ}く{見|み}えても、データが{偏|かたよ}っていれば{結果|けっか}は{誤解|ごかい}を{招|まね}くことがあります。'),
  ch('q5', 'inference', 'Vad kan man göra om ett dokument är för långt för kontextfönstret?', ['Korta ner det', 'Sätta fler etiketter', 'Lägga till fler token', 'Göra datan skev'],
     'Då kan man korta ner texten eller dela den i flera delar.', '{文章|ぶんしょう}を{短|みじか}くしたり、いくつかに{分|わ}けたりできます。')])
conv = ('Ni pratar om hur datorer lär sig och vad som kan gå fel.',
 ['Vilka appar känner du till som använder maskininlärning?', 'Varför tror du att det är viktigt att träningsdata kommer från många olika människor?',
  'Har du märkt att en AI-assistent har ”glömt” något i ett långt samtal?', 'Skulle du vilja arbeta med att sätta etiketter på data? Varför eller varför inte?'])
fo(193, 'traningsdata', 'Träningsdata', '{訓練|くんれん}データ',
   'Lär dig förklara hur en dator lär sig av exempel, varför datan måste vara bra och vad som händer när en text blir för lång för en språkmodell.',
   'コンピューターが{例|れい}からどう{学|まな}ぶのか、なぜデータの{質|しつ}が{大切|たいせつ}なのか、そして{文章|ぶんしょう}が{言語|げんご}モデルにとって{長|なが}すぎるとどうなるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'ai', 'data'])
