import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.distansarbete.1', examples=[{'sv': 'De senaste åren har distansarbete blivit vanligt i Sverige.', 'ja': 'ここ{数年|すうねん}で、スウェーデンではリモートワークが{一般的|いっぱんてき}になりました。'}])
reading = ('Kollegor i tre städer', [
 'Yuki arbetar på en förening som ordnar svenskkurser. Hennes kollegor bor i Malmö, Umeå och Stockholm, så de har mest distansarbete. För att samarbeta använder de ett samarbetsverktyg med chatt, filer och videosamtal.',
 'Varje projekt har en egen kanal. När någon svarar på en fråga gör man det i en tråd, så att chatten inte blir rörig. Vill man att en viss person ska läsa något kan man tagga personen.',
 'Just nu skriver gruppen en ansökan i ett delat dokument. Hennes chef gör ändringsförslag direkt i texten, och Yuki godkänner dem. En gång tar en kollega bort ett helt stycke av misstag. Hon kan ångra det direkt, men annars finns versionshistoriken.',
 'Ibland har gruppen ett hybridmöte: några sitter i samma rum på kontoret i Stockholm, och resten är med via videosamtal. Det kommer också många notiser varje dag. Yuki tystar de kanaler som inte gäller henne, så att hon kan koncentrera sig.',
 'En dag ska Yuki hitta en bild till en affisch för en ny kurs. Hon googlar, men sökförslagen handlar mest om annat. Till slut gör hon en bildsökning och hittar en fin bild av Umeå på vintern. Samma dag bjuder chefen in alla till ett möte på fredag, men Yuki måste tacka nej, eftersom hon har semester.'],
 [ch('q1', 'inference', 'Varför har Yukis grupp mest distansarbete?', ['Kollegorna bor i olika städer.', 'Kontoret är stängt.', 'Yuki är sjuk.', 'Alla vill jobba på ett kafé.'],
     'Hennes kollegor bor i Malmö, Umeå och Stockholm, så de har mest distansarbete.', '{同僚|どうりょう}がそれぞれ{別|べつ}の{町|まち}に{住|す}んでいるからです。'),
  ch('q2', 'detail', 'Var svarar man på en fråga i chatten?', ['I en tråd', 'I ett mejl', 'I det delade dokumentet', 'I versionshistoriken'],
     'När någon svarar på en fråga gör man det i en tråd, så att chatten inte blir rörig.', 'チャットが{散|ち}らからないように、スレッドで{返事|へんじ}をします。'),
  tf('q3', 'detail', 'På ett hybridmöte sitter alla i samma rum.', False,
     'Ibland har gruppen ett hybridmöte: några sitter i samma rum på kontoret i Stockholm, och resten är med via videosamtal.', '{部屋|へや}にいる{人|ひと}とビデオで{参加|さんか}する{人|ひと}がいます。'),
  ch('q4', 'usage', 'Hur hittar Yuki till slut en bild till affischen?', ['Med en bildsökning', 'Med sökförslagen', 'Hon frågar chefen', 'Hon tar ett foto själv'],
     'Till slut gör hon en bildsökning och hittar en fin bild av Umeå på vintern.', '{画像検索|がぞうけんさく}をして、{冬|ふゆ}のウメオのきれいな{写真|しゃしん}を{見|み}つけました。'),
  tf('q5', 'inference', 'Yuki kommer inte på mötet på fredag.', True,
     'Samma dag bjuder chefen in alla till ett möte på fredag, men Yuki måste tacka nej, eftersom hon har semester.', 'ユキは{休暇中|きゅうかちゅう}なので、{金曜日|きんようび}の{会議|かいぎ}を{断|ことわ}りました。')])
conv = ('Ni pratar om hur man arbetar tillsammans med digitala verktyg och hur man söker på nätet.',
 ['Vilka digitala verktyg använder du för att samarbeta med andra?', 'Vad är bra och dåligt med distansarbete?',
  'Har du varit med på ett hybridmöte? Hur fungerade det?', 'Hur gör du när du inte hittar det du söker på nätet?'])
v3(228, 'digitala-samarbetsverktyg', 'Digitala samarbetsverktyg', 'デジタル{共同作業|きょうどうさぎょう}ツール',
   'Du lär dig att arbeta tillsammans med kollegor som sitter på olika platser: hur ni skriver i chattens kanaler, arbetar i samma dokument och söker information på nätet.',
   '{違|ちが}う{場所|ばしょ}にいる{同僚|どうりょう}と{一緒|いっしょ}に{働|はたら}く{方法|ほうほう}を{学|まな}びます。チャットのチャンネルでのやりとり、{同|おな}じ{文書|ぶんしょ}での{共同作業|きょうどうさぎょう}、ネットでの{情報|じょうほう}の{探|さが}し{方|かた}がわかるようになります。',
   'B1', reading, conv, tags=['vardag', 'datorer', 'samarbete'])
