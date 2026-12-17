import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.brandfarlig.1', examples=[{'sv': 'Vissa tyger är brandfarliga.', 'ja': '{一部|いちぶ}の{布|ぬの}は{燃|も}えやすいです。'},
 {'sv': 'Bensin är mycket brandfarligt.', 'ja': 'ガソリンはとても{燃|も}えやすいです。'}])
reading = ('Mer än det man dricker', [
 'I vardagen betyder alkohol oftast öl och vin. Men i kemin är alkoholer en hel grupp ämnen. De liknar kolväten, men på minst ett ställe i molekylen sitter en syreatom och en väteatom ihop. Den lilla gruppen gör att alkoholer löser sig bättre i vatten och kokar vid högre temperatur än kolväten av samma storlek.',
 'Den minsta alkoholen är metanol, med bara en kolatom. Den luktar nästan som etanol, men den är mycket giftig. Redan lite metanol kan göra en människa blind. Etanol har två kolatomer och är den alkohol som finns i öl och vin.',
 'Etanol bildas vid jäsning. Då bryter jäst ner socker utan syre, och det blir etanol och koldioxid. Alkoholhalten visar hur stor del av en dryck som är etanol. Ett vanligt vin har en alkoholhalt på ungefär tolv procent.',
 'Etanol används också på många andra sätt. Den dödar bakterier och virus, och därför desinficerar man händerna med handsprit, som till stor del är etanol. Rödsprit är etanol med röd färg och dålig smak, så att ingen ska dricka den. Man gör rent fönster med den och använder den i små kök när man är ute i naturen. Etanol är brandfarlig, och man ska hålla den borta från eld.',
 'Etanol kan även ersätta bensin i bilar. Bensin och diesel är fossila bränslen, men etanol kan göras av växter. Därför ger den mindre ny koldioxid till luften. En annan alkohol, glykol, har två grupper av syre och väte. Den fryser inte lätt, och därför har man den i bilens kylarvätska. Glykol smakar sött, men den är också giftig.'],
 [ch('q1', 'detail', 'Vad har alla alkoholer, enligt texten?', ['En syreatom och en väteatom som sitter ihop', 'Bara kol och väte', 'Två kolatomer', 'En röd färg'],
     'De liknar kolväten, men på minst ett ställe i molekylen sitter en syreatom och en väteatom ihop.', 'アルコールの{分子|ぶんし}には、{酸素|さんそ}{原子|げんし}と{水素|すいそ}{原子|げんし}がつながった{部分|ぶぶん}が{少|すく}なくとも{一|ひと}つあります。'),
  tf('q2', 'detail', 'Metanol är ofarlig att dricka.', False,
     'Redan lite metanol kan göra en människa blind.', 'メタノールは{少|すこ}し{飲|の}んだだけでも、{目|め}が{見|み}えなくなることがあります。'),
  ch('q3', 'detail', 'Vad bildas vid jäsning?', ['Etanol och koldioxid', 'Metanol och syre', 'Glykol och vatten', 'Socker och jäst'],
     'Då bryter jäst ner socker utan syre, och det blir etanol och koldioxid.', '{発酵|はっこう}では、{酵母|こうぼ}が{糖|とう}を{分解|ぶんかい}してエタノールと{二酸化炭素|にさんかたんそ}ができます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Sjuksköterskan … händerna med handsprit.”', ['desinficerar', 'jäser', 'fryser', 'bränner'],
     'Den dödar bakterier och virus, och därför desinficerar man händerna med handsprit, som till stor del är etanol.', '{手指|しゅし}{消毒|しょうどく}{液|えき}で{手|て}を「desinficera（{消毒|しょうどく}する）」と{言|い}います。'),
  tf('q5', 'inference', 'Rödsprit har röd färg för att varna människor.', True,
     'Rödsprit är etanol med röd färg och dålig smak, så att ingen ska dricka den.', '{燃料用|ねんりょうよう}アルコールは、{誰|だれ}も{飲|の}まないように{赤|あか}い{色|いろ}とまずい{味|あじ}がつけてあります。')])
conv = ('Ni pratar om alkoholer i vardagen.',
 ['Var använder du handsprit i vardagen?', 'Vilken mat och vilka drycker görs med jäsning i Japan?',
  'Vad tycker du om att bilar kör på etanol i stället för bensin?', 'Hur förvarar du brandfarliga vätskor hemma?'])
fd(189, 'alkoholer', 'Alkoholer', 'アルコール{類|るい}',
   'Lär dig förklara vad en alkohol är i kemin, hur etanol bildas och hur olika alkoholer används i vardagen och som bränsle.',
   '{化学|かがく}でいうアルコールとは{何|なに}か、エタノールがどのようにできるか、そしていろいろなアルコールが{日常|にちじょう}や{燃料|ねんりょう}としてどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'organisk kemi'])
