import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från gasmoln till planetsystem', [
 'Mellan stjärnorna finns stora gasmoln. De består mest av väte, men de innehåller också stoft, alltså mycket små bitar av sten, kol och is. Ett sådant moln kan vara många ljusår stort och ändå vara tunnare än luften på jorden.',
 'Om en del av molnet blir tätare, börjar tyngdkraften dra ihop gasen. Gasen faller in mot mitten och blir varmare. Så bildas en protostjärna. Den lyser svagt, men den är ännu inte en riktig stjärna, och den är ofta gömd bakom stoft.',
 'När temperaturen i protostjärnans kärna blir över tio miljoner grader börjar kärnfusion. Väte blir till helium, och det frigörs mycket energi. Nu är stjärnan född. Forskare försöker göra samma sak på jorden i en fusionsreaktor, men det är mycket svårt att hålla en så het gas på plats.',
 'Stjärnor får olika färg efter sin temperatur. De hetaste lyser blåvitt, medan svalare stjärnor är gula eller röda. Runt många unga stjärnor roterar en platt skiva av gas och stoft, och där kan planeter bildas. Så uppstod också vårt eget planetsystem.',
 'Människor har länge använt stjärnorna. Polstjärnan står nästan rakt i norr, och sjömän har hittat rätt med hjälp av den. Med en sextant mätte de vinkeln mellan en stjärna eller solen och horisonten och kunde räkna ut var de var. I dag mäter vi tiden med atomur, men ibland lägger man ändå till en skottsekund, eftersom jorden roterar lite ojämnt.'],
 [ch('q1', 'detail', 'Vad innehåller gasmolnen mellan stjärnorna förutom väte?', ['Stoft', 'Vatten', 'Luft', 'Metall'],
     'De består mest av väte, men de innehåller också stoft, alltså mycket små bitar av sten, kol och is.', '{星|ほし}の{間|あいだ}のガス{雲|うん}は、おもに{水素|すいそ}でできていますが、{塵|ちり}も{含|ふく}んでいます。'),
  tf('q2', 'detail', 'En protostjärna är redan en riktig stjärna.', False,
     'Den lyser svagt, men den är ännu inte en riktig stjärna, och den är ofta gömd bakom stoft.', '{原始星|げんしせい}は{弱|よわ}く{光|ひか}りますが、まだ{本当|ほんとう}の{星|ほし}ではありません。'),
  ch('q3', 'inference', 'Vilken stjärna är hetast?', ['En blåvit stjärna', 'En gul stjärna', 'En röd stjärna', 'En stjärna utan färg'],
     'De hetaste lyser blåvitt, medan svalare stjärnor är gula eller röda.', 'もっとも{熱|あつ}い{星|ほし}は{青白|あおじろ}く{光|ひか}り、{温度|おんど}の{低|ひく}い{星|ほし}は{黄色|きいろ}や{赤|あか}です。'),
  tf('q4', 'usage', 'Med en sextant kunde sjömän räkna ut var de var.', True,
     'Med en sextant mätte de vinkeln mellan en stjärna eller solen och horisonten och kunde räkna ut var de var.', '{船乗|ふなの}りは{六分儀|ろくぶんぎ}で{星|ほし}や{太陽|たいよう}と{水平線|すいへいせん}の{角度|かくど}を{測|はか}り、{自分|じぶん}の{位置|いち}を{計算|けいさん}しました。'),
  ch('q5', 'usage', 'Varför lägger man ibland till en skottsekund?', ['Jorden roterar lite ojämnt', 'Atomur går fel', 'Solen blir varmare', 'Polstjärnan flyttar sig'],
     'I dag mäter vi tiden med atomur, men ibland lägger man ändå till en skottsekund, eftersom jorden roterar lite ojämnt.', '{地球|ちきゅう}の{自転|じてん}が{少|すこ}し{不規則|ふきそく}なので、ときどきうるう{秒|びょう}を{加|くわ}えます。')])
conv = ('Ni pratar om stjärnhimlen och om hur stjärnor föds.',
 ['Har du sett Polstjärnan? Hur hittar man den?', 'Tror du att vi en dag får energi från en fusionsreaktor?',
  'Vad tycker du om tanken att vi själva består av stjärnstoft?', 'Skulle du vilja lära dig att navigera med stjärnorna?'])
fd(469, 'stjarnors-fodelse', 'Stjärnors födelse', '{星|ほし}の{誕生|たんじょう}',
   'Lär dig förklara hur en stjärna och ett planetsystem bildas ur gas och stoft, och hur människor har använt stjärnorna för att hitta rätt och mäta tiden.',
   'ガスと{塵|ちり}から{星|ほし}や{惑星系|わくせいけい}がどのようにできるか、また{人|ひと}が{方角|ほうがく}を{知|し}ったり{時間|じかん}を{測|はか}ったりするために{星|ほし}をどう{使|つか}ってきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'stjärnor'])
