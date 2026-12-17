import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från kraftverk till uttag', [
 'El som görs i ett kraftverk har ofta en lång väg, många mil, innan den kommer fram till ett hem. På vägen förlorar man alltid lite energi, som blir värme i ledningarna. Ju högre spänningen är, desto mindre energi försvinner. Därför använder man högspänning i de stora kraftledningarna.',
 'Vid kraftverket finns en transformator som höjer spänningen. I stamnätet, de största ledningarna i Sverige, är spänningen 400 kilovolt. Närmare städerna transformerar man ner spänningen i flera steg, och till sist kommer lågspänning in i husen. I ett vanligt uttag hemma är spänningen 230 volt.',
 'Transformatorer blir varma när de arbetar. Stora transformatorer behöver därför kylning, ofta med olja. Även hemma finns små apparater som ändrar strömmen. En nätadapter till datorn eller mobilen gör om strömmen från uttaget så att apparaten kan använda den, och därför känns den ibland varm.',
 'När elen har kommit ut på nätet kan man inte se var den kommer ifrån. Därför finns ursprungsgarantier. De visar att en viss mängd el kommer från en viss källa, till exempel vind eller vatten. Ett elbolag som säljer el från vindkraft måste köpa lika många garantier som den el det säljer.',
 'Den som vill göra ett bra val kan också välja miljömärkt el. Då har en organisation kontrollerat att elen kommer från förnybara källor och att den görs på ett sätt som är bättre för naturen. Sverige har som mål att vara klimatneutralt år 2045, och då behövs både ren el och ett elnät som räcker till.'],
 [ch('q1', 'detail', 'Hur hög är spänningen i stamnätet?', ['400 kilovolt', '230 volt', '1 000 volt', '45 kilovolt'],
     'I stamnätet, de största ledningarna i Sverige, är spänningen 400 kilovolt.', 'スウェーデンでいちばん{大|おお}きな{送電網|そうでんもう}の{電圧|でんあつ}は400キロボルトです。'),
  tf('q2', 'detail', 'Stora transformatorer kyls ofta med olja.', True,
     'Stora transformatorer behöver därför kylning, ofta med olja.', '{大|おお}きな{変圧器|へんあつき}は、よくオイルで{冷|ひ}やします。'),
  ch('q3', 'usage', 'Vad visar en ursprungsgaranti?', ['Att en viss mängd el kommer från en viss källa', 'Hur hög spänningen är', 'Att en nätadapter är säker', 'Hur mycket elen kostar'],
     'De visar att en viss mängd el kommer från en viss källa, till exempel vind eller vatten.', '{電源証明|でんげんしょうめい}は、ある{量|りょう}の{電気|でんき}が{風|かぜ}や{水|みず}などどこから{来|き}たかを{示|しめ}します。'),
  ch('q4', 'inference', 'Varför använder man högspänning i de stora kraftledningarna?', ['För att mindre energi försvinner på vägen', 'För att det är mindre farligt för människor', 'För att husen behöver 400 kilovolt', 'För att transformatorerna ska bli varma'],
     'Ju högre spänningen är, desto mindre energi försvinner.', '{電圧|でんあつ}が{高|たか}いほど、{失|うしな}われるエネルギーは{少|すく}なくなります。'),
  tf('q5', 'inference', 'Man kan se på elen i uttaget om den kommer från vindkraft.', False,
     'När elen har kommit ut på nätet kan man inte se var den kommer ifrån.', '{送電網|そうでんもう}に{入|はい}った{電気|でんき}は、どこから{来|き}たのかわかりません。')])
conv = ('Ni pratar om el i hemmet och om att välja el.',
 ['Vet du vilken sorts el du har hemma? Hur kan man ta reda på det?', 'Skulle du betala mer för miljömärkt el? Varför eller varför inte?',
  'Hur hög är spänningen i uttagen i Japan? Har du behövt en adapter någon gång?', 'Vad tycker du om stora kraftledningar nära där människor bor?'])
fd(154, 'elens-vag-till-hemmet', 'Elens väg till hemmet', '{電気|でんき}が{家|いえ}に{届|とど}くまで',
   'Lär dig förklara hur elen transporteras från kraftverket till uttaget, varför spänningen ändras på vägen och hur man kan välja el som är bättre för miljön.',
   '{電気|でんき}が{発電所|はつでんしょ}からコンセントまでどのように{運|はこ}ばれるか、なぜ{途中|とちゅう}で{電圧|でんあつ}を{変|か}えるか、{環境|かんきょう}によい{電気|でんき}をどう{選|えら}ぶかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi'])
