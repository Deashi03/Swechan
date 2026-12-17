import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.snabbtorkande.1', explanation={
    'sv': 'Snabbtorkande kläder torkar på kort tid efter tvätt eller regn. De är ofta inte gjorda av bomull eller ull, och de är bra på resor, när man tränar och när man är ute i naturen.',
    'ja': '「snabbtorkande」な{服|ふく}は、{洗濯|せんたく}や{雨|あめ}のあとすぐに{乾|かわ}きます。{綿|めん}やウールではない{素材|そざい}でできていることが{多|おお}く、{旅行|りょこう}や{運動|うんどう}、アウトドアに{便利|べんり}です。'})
fix('s.klacka-om.1', defSv='Laga skor genom att sätta en ny bit under hälen.',
    defJa='かかとの{下|した}に{新|あたら}しい{部品|ぶひん}をつけて{靴|くつ}を{直|なお}す。',
    explanation={
    'sv': 'När skorna har blivit slitna under hälen kan man lämna dem till en skomakare, som sätter på en ny bit där. Det kallas att klacka om. Det är billigare än att köpa nya skor.',
    'ja': '{靴|くつ}のかかとの{下|した}がすり{減|へ}ったら、{靴|くつ}{屋|や}さんに{出|だ}して、そこに{新|あたら}しい{部品|ぶひん}をつけてもらえます。それを「klacka om」と{言|い}います。{新|あたら}しい{靴|くつ}を{買|か}うより{安|やす}いです。'})

reading = ('Rätt kläder för fjällen', [
 'Ingrid ska vandra i fjällen i augusti och går till en butik som säljer kläder för friluftsliv. En försäljare som heter Jonas hjälper henne.',
 '– Vädret i fjällen kan ändras snabbt, säger Jonas. Du behöver en jacka som är vindtät, men den ska också andas, så att du inte blir svettig när du går uppför. Ingrid provar en grön jacka. Den är lätt och sitter bra.',
 'Under jackan ska hon ha en tröja av ull. – Ull är varmhållande även när den blir blöt, förklarar Jonas. Till de varma dagarna föreslår han en luftig skjorta och ett par snabbtorkande byxor. Byxorna är töjbara, så de är sköna att gå i.',
 '– Är de tåliga också? frågar Ingrid. – Ja, och tyget är smutsavvisande, så du kan bara torka av lera med en våt trasa, säger Jonas.',
 'På vägen hem går Ingrid förbi en skomakare. Hennes gamla stövlar är slitna under hälen, och hon frågar om han kan klacka om dem. Medan hon väntar ser hon en vacker kavaj av sammet i fönstret. – Den passar inte i fjällen, skrattar hon för sig själv.',
 ], [
  ch('q1', 'detail', 'Vilken sorts jacka behöver Ingrid enligt Jonas?', ['En vindtät jacka som andas', 'En tjock jacka av ull', 'En jacka av sammet', 'En regnjacka utan huva'],
     'Du behöver en jacka som är vindtät, men den ska också andas, så att du inte blir svettig när du går uppför.', '{風|かぜ}を{通|とお}さず、しかも{通気性|つうきせい}のあるジャケットが{必要|ひつよう}です。'),
  tf('q2', 'detail', 'Ull håller kroppen varm även när den är blöt.', True,
     '– Ull är varmhållande även när den blir blöt, förklarar Jonas.', 'ウールはぬれても{保温性|ほおんせい}があります。'),
  ch('q3', 'usage', 'Varför är byxorna sköna att gå i?', ['De är töjbara.', 'De är tjocka.', 'De är av sammet.', 'De är vindtäta.'],
     'Byxorna är töjbara, så de är sköna att gå i.', 'ズボンは{伸縮性|しんしゅくせい}があるので{歩|ある}きやすいです。'),
  ch('q4', 'inference', 'Vad betyder det att tyget är smutsavvisande?', ['Smuts fastnar inte så lätt.', 'Det torkar snabbt.', 'Det är varmt.', 'Det går inte sönder.'],
     'Ja, och tyget är smutsavvisande, så du kan bara torka av lera med en våt trasa, säger Jonas.', '{汚|よご}れにくい{布|ぬの}なので、{泥|どろ}はぬれた{布|ぬの}でふくだけで{落|お}ちます。'),
  tf('q5', 'detail', 'Ingrid köper kavajen av sammet.', False,
     '– Den passar inte i fjällen, skrattar hon för sig själv.', 'イングリッドはベルベットのジャケットを{見|み}ただけで、{山|やま}には{合|あ}わないと{笑|わら}っています。'),
 ])
conv = ('Ni pratar om kläder för olika väder och aktiviteter.',
 ['Vilka kläder har du på dig när du är ute i naturen?', 'Tycker du om kläder av ull? Varför eller varför inte?', 'Lagar du dina skor och kläder, eller köper du nya?', 'Vilket väder är svårast att klä sig för i Japan och i Sverige?'])
v3(269, 'tygers-egenskaper', 'Tygers egenskaper', '{布|ぬの}の{性質|せいしつ}',
   'Lär dig beskriva vad olika tyger och kläder klarar av och välja rätt kläder för väder och aktivitet.',
   'いろいろな{布|ぬの}や{服|ふく}の{性質|せいしつ}を{説明|せつめい}し、{天気|てんき}や{活動|かつどう}に{合|あ}った{服|ふく}を{選|えら}べるようになります。',
   'B2', reading, conv, tags=['vardag', 'kläder', 'material'])
