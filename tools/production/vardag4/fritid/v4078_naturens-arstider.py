import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.ta-ut-riktningen.1', explanation={
    'sv': 'När man tar ut riktningen lägger man kompassen på kartan mellan den plats där man är och den plats dit man vill. Sedan vrider man kompassen tills nålen visar norr, och pilen på kompassen visar åt vilket håll man ska gå. Det är inte samma sak som att bara vrida kartan så att den ligger rätt.',
    'ja': '「ta ut riktningen」では、{今|いま}いる{場所|ばしょ}と{行|い}きたい{場所|ばしょ}を{結|むす}ぶように、コンパスを{地図|ちず}の{上|うえ}に{置|お}きます。それから{針|はり}が{北|きた}を{指|さ}すようにコンパスを{回|まわ}すと、コンパスの{矢印|やじるし}が{進|すす}む{方向|ほうこう}を{示|しめ}します。{地図|ちず}を{回|まわ}して{向|む}きを{合|あ}わせるだけのこととは{違|ちが}います。'})
reading = ('Hiroshis år i Sverige', [
 'Hiroshi kommer från Osaka och har bott ett år i Umeå. Han skriver om naturen under året. ”I mars såg jag det första vårtecknet: solen värmde, fast det låg mycket snö. Det kallas vårvinter. På morgnarna bar skaren, och jag kunde gå på snön. En helg åkte jag skidor över sjön med karta och kompass. Det var första gången jag tog ut riktningen själv.”',
 '”I april kom snösmältningen. Det var töväder i flera veckor, och vattnet rann överallt. En dag hörde jag ett högt ljud från älven. Det var isen som gick sönder. I maj började löven spricka ut på björkarna. Det kallas lövsprickning, och plötsligt var allt grönt.”',
 '”I juni var det nästan ljust hela natten. Längre norrut har de midnattssol, men även här var nätterna ljusa. På sensommaren blev kvällarna mörka igen, och i september började löven gulna. Höstfärgerna var fantastiska, nästan som hemma i Japan.”',
 '”Sedan kom höstrusket. Det regnade och blåste i flera veckor. På senhösten var träden kala, och höstmörkret kom. I november var det mörkt redan klockan tre. Det var den svåraste tiden.”',
 '”I december började sjön frysa till, och det kom snö. Mina grannars barn byggde en snögubbe av kramsnö. Nu förstår jag varför svenskarna pratar så mycket om väder och årstider.”'],
 [ch('q1', 'usage', 'Vad betyder det att skaren bar?', ['Hiroshi kunde gå på snön utan att sjunka ner', 'Snön var borta', 'Det snöade hela dagen', 'Hiroshi åkte skidor'],
     'På morgnarna bar skaren, och jag kunde gå på snön.', '{雪|ゆき}の{上|うえ}を{沈|しず}まずに{歩|ある}けました。'),
  ch('q2', 'detail', 'Vad hörde Hiroshi från älven?', ['Isen som gick sönder', 'Fåglar', 'Barn som badade', 'En båt'],
     'Det var isen som gick sönder.', '{川|かわ}の{氷|こおり}が{割|わ}れる{音|おと}でした。'),
  ch('q3', 'detail', 'Vilken tid tyckte Hiroshi var svårast?', ['Senhösten med höstmörkret', 'Vårvintern', 'Sensommaren', 'Snösmältningen'],
     'I november var det mörkt redan klockan tre. Det var den svåraste tiden.', '{暗|くら}い{晩秋|ばんしゅう}がいちばんつらかったです。'),
  tf('q4', 'detail', 'Hiroshi tyckte att höstfärgerna liknade dem i Japan.', True,
     'Höstfärgerna var fantastiska, nästan som hemma i Japan.', '{日本|にほん}の{紅葉|こうよう}に{似|に}ていると{思|おも}いました。'),
  tf('q5', 'inference', 'I Umeå har man midnattssol på sommaren.', False,
     'Längre norrut har de midnattssol, men även här var nätterna ljusa.', 'ウーメオでは{真夜中|まよなか}の{太陽|たいよう}は{見|み}られませんが、{夜|よる}は{明|あか}るいです。')])
conv = ('Ni pratar om årstiderna i naturen, i Sverige och i Japan.',
 ['Vilken årstid tycker du bäst om? Varför?', 'Vad är ditt första vårtecken?', 'Hur klarar du höstmörkret och höstrusket?', 'Vad är skillnaden mellan höstfärgerna i Sverige och i Japan?'])
v4(78, 'naturens-arstider', 'Naturens årstider', '{自然|しぜん}の{四季|しき}',
   'Hur man beskriver hur naturen förändras under året: hur vintern blir vår när snö och is smälter, hur löven växer, ändrar färg och faller, och hur ljus, mörker och väder känns i de olika delarna av året.',
   '{一年|いちねん}を{通|とお}して{自然|しぜん}がどう{変|か}わるかを{説明|せつめい}できるようになります。{雪|ゆき}や{氷|こおり}が{解|と}けて{冬|ふゆ}が{春|はる}になる{様子|ようす}、{葉|は}が{出|で}て{色|いろ}を{変|か}え、{落|お}ちていく{様子|ようす}、そして{一年|いちねん}のそれぞれの{時期|じき}の{明|あか}るさ、{暗|くら}さ、{天気|てんき}の{感|かん}じ{方|かた}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'friluftsliv', 'årstider'],
   factSources=[('Midnattssol finns bara norr om polcirkeln; Umeå ligger söder om polcirkeln.', 'SMHI: Midnattssol och polarnatt', 'aldrig')])
