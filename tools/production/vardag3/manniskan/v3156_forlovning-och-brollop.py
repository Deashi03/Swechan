import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Elin och Oskar gifter sig', [
 'För ett år sedan bestämde Elin och Oskar att de skulle gifta sig. Som många i Sverige köpte de förlovningsringar till dem båda. Några veckor senare hade de förlovningsfest hemma, och hela familjen kom.',
 'En lördag i maj ringde det på Elins dörr klockan sju på morgonen. Det var hennes vänner. Det var möhippa! Hela dagen gjorde de roliga saker, och på kvällen åt de middag tillsammans. Samma dag hade Oskars vänner ordnat en svensexa med fotboll och grill.',
 'Elin och Oskar är inte religiösa, så de valde en borgerlig vigsel i en park. Vigselförrättaren var en kvinna från kommunen. Elins syster var tärna, och Oskars bror var marskalk. Han hade ringarna i fickan hela tiden.',
 'Vigseln var kort. Vigselförrättaren frågade om de ville gifta sig med varandra, och båda svarade ja. Sedan var det dags att växla ringar, och alla gästerna klappade händerna.',
 'På festen höll marskalken ett roligt tal. Sent på kvällen kastade Elin sin brudbukett bakåt. Den som fångar den sägs bli nästa att gifta sig. Det blev Elins syster, som skrattade och blev röd i ansiktet.',
 ], [
  ch('q1', 'detail', 'Vad hände när vännerna ringde på Elins dörr?', ['Elin fick en möhippa.', 'Elin fick en förlovningsring.', 'Elin och Oskar gifte sig.', 'Elin fick en brudbukett.'],
     'Det var möhippa!', '{友達|ともだち}がエリンのために{独身最後|どくしんさいご}のパーティーを{開|ひら}きました。'),
  tf('q2', 'detail', 'Elin och Oskar gifte sig i en kyrka.', False,
     'Elin och Oskar är inte religiösa, så de valde en borgerlig vigsel i en park.', '{二人|ふたり}は{公園|こうえん}で{民事婚|みんじこん}をしました。'),
  ch('q3', 'usage', 'Vem är marskalk på bröllopet?', ['Oskars bror', 'Elins syster', 'Vigselförrättaren', 'Elins pappa'],
     'Elins syster var tärna, och Oskars bror var marskalk.', 'オスカルの{兄弟|きょうだい}がベストマンで、{花婿|はなむこ}を{手伝|てつだ}いました。'),
  ch('q4', 'detail', 'Vad gjorde paret efter att de svarat ja?', ['De växlade ringar.', 'De höll ett tal.', 'De kastade buketten.', 'De åkte hem.'],
     'Sedan var det dags att växla ringar, och alla gästerna klappade händerna.', '{二人|ふたり}は{指輪|ゆびわ}を{交換|こうかん}しました。'),
  tf('q5', 'inference', 'Enligt traditionen ska Elins syster gifta sig snart.', True,
     'Den som fångar den sägs bli nästa att gifta sig.', 'ブーケを{取|と}った{人|ひと}は{次|つぎ}に{結婚|けっこん}すると{言|い}われていて、{取|と}ったのはエリンの{姉妹|しまい}でした。'),
 ])
conv = ('Ni pratar om förlovningar och bröllop.',
 ['Har du varit på ett bröllop? Hur var det?', 'Vad tycker du om möhippor och svensexor?', 'Skulle du vilja ha en borgerlig vigsel eller en vigsel i kyrkan?', 'Vad är annorlunda med bröllop i Japan och i Sverige?'])
v3(156, 'forlovning-och-brollop', 'Förlovning och bröllop', '{婚約|こんやく}と{結婚式|けっこんしき}',
   'Lär dig prata om hur svenskar förlovar sig och gifter sig, från festerna före bröllopet till vigseln, och förstå vem som gör vad på dagen.',
   'スウェーデン{人|じん}の{婚約|こんやく}と{結婚|けっこん}について、{結婚式|けっこんしき}の{前|まえ}のパーティーから{式|しき}そのものまで{話|はな}し、その{日|ひ}に{誰|だれ}が{何|なに}をするかを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['relationer', 'bröllop', 'traditioner'])
