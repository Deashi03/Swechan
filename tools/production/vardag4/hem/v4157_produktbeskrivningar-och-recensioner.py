import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En ryggsäck på nätet', [
 'Aiko vill köpa en ny ryggsäck på nätet. Hon läser produktbeskrivningen. Där står det att väskan väger ett kilo och är vattentät.',
 'Sedan läser hon kundomdömena. Väskan har fyra av fem stjärnor. Ett omdöme säger: ”Färgen stämmer med bilden.” Ett annat säger: ”Världens bästa väska!” Det låter lite överdrivet.',
 'Vid vissa omdömen står det ”verifierat köp”. De verkar mer trovärdiga. En recension på en annan sida var sponsrad, alltså hade företaget betalat för den.',
 'Butiken säljer också saker för hygien, så Aiko lägger tamponger och två ansiktsmasker i varukorgen. Väskan är dyr, och hon kan välja delbetalning. Hon betalar allt på en gång i stället, för delbetalning kostar extra.',
 'Efter några minuter kommer en orderbekräftelse med mejl. Där står vad hon har köpt och ett ordernummer. Hon sparar mejlet.',
 'När paketet kommer är väskan bra, men den är inte helt vattentät. Aiko skriver ett eget kundomdöme och ger väskan tre stjärnor. Sedan har hon en ansiktsmask och vilar i soffan.'],
 [ch('q1', 'detail', 'Vad står det i produktbeskrivningen?', ['Att väskan väger ett kilo', 'Att väskan är blå', 'Att väskan är billig', 'Att väskan har fem stjärnor'],
     'Där står det att väskan väger ett kilo och är vattentät.', '{商品説明|しょうひんせつめい}には、リュックは1キロで{防水|ぼうすい}だと{書|か}いてあります。'),
  ch('q2', 'usage', 'Vad betyder det att färgen stämmer med bilden?', ['Färgen är samma som på bilden.', 'Färgen är fel.', 'Det finns ingen bild.', 'Färgen är sponsrad.'],
     'Ett omdöme säger: ”Färgen stämmer med bilden.”', '「stämma med」は「〜と{一致|いっち}する」という{意味|いみ}です。{実際|じっさい}の{色|いろ}が{写真|しゃしん}と{同|おな}じだということです。'),
  tf('q3', 'detail', 'Recensionen på den andra sidan var sponsrad.', True,
     'En recension på en annan sida var sponsrad, alltså hade företaget betalat för den.', '{別|べつ}のサイトのレビューは、{会社|かいしゃ}がお{金|かね}を{払|はら}ったスポンサーつきのものでした。'),
  tf('q4', 'inference', 'Aiko väljer delbetalning.', False,
     'Hon betalar allt på en gång i stället, för delbetalning kostar extra.', '{分割払|ぶんかつばら}いは{余分|よぶん}にお{金|かね}がかかるので、アイコは{一括|いっかつ}で{払|はら}います。'),
  tf('q5', 'inference', 'Aiko är helt nöjd med väskan.', False,
     'När paketet kommer är väskan bra, men den är inte helt vattentät.', 'リュックは{悪|わる}くありませんが、{完全|かんぜん}には{防水|ぼうすい}ではないので、{星|ほし}は3つです。')])
conv = ('Ni pratar om att handla på nätet: att läsa produktbeskrivningar och kundomdömen, att betala och att skriva egna omdömen.',
 ['Läser du kundomdömen innan du köper något?', 'Hur ser du om ett omdöme är trovärdigt?',
  'Har du köpt något på delbetalning? Varför eller varför inte?', 'Har en vara någon gång inte stämt med beskrivningen?'])
v4(157, 'produktbeskrivningar-och-recensioner', 'Produktbeskrivningar och recensioner', '{商品|しょうひん}{説明|せつめい}とレビュー',
   'Lär dig läsa produktbeskrivningar och kundomdömen kritiskt, välja hur du betalar och förstå mejlet som kommer efter köpet.',
   '{商品説明|しょうひんせつめい}やレビューを{注意深|ちゅういぶか}く{読|よ}み、{支払|しはら}い{方法|ほうほう}を{選|えら}んで、{買|か}ったあとに{届|とど}くメールを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['handel', 'internet'])
