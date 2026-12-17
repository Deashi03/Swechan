import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Nötter i skogen', [
 'En dag i september går Aiko, Mia och Leo till skogen bakom huset. Där växer det hasselnötter, och barnen fyller en hel påse.',
 'Hemma sätter de sig vid köksbordet och knäcker nötterna. Leo slår för hårt, och nötterna går sönder. Mia är lugnare. – Man måste vara försiktig, säger hon.',
 'Aiko rostar några av nötterna i ugnen. Då blir de bruna och får mer smak. Hon lägger dem i en kaka, tillsammans med valnötter och mandlar från affären.',
 'Mia har en kompis i klassen som blir sjuk av jordnötter. – Därför får vi inte ta med jordnötter till skolan, berättar hon. Inte ens i godis.',
 'I oktober köper familjen en stor pumpa. Erik tar ut alla frön, och Aiko rostar dem med lite salt. Fröna från solrosorna i trädgården ger de till fåglarna i vinter.',
 'Leo vill prova en kokosnöt också. – Den kan vi köpa nästa vecka, säger Aiko. Men den är mycket svårare att knäcka än en hasselnöt.',
 ], [
  ch('q1', 'detail', 'Vad växer i skogen bakom huset?', ['Hasselnötter', 'Valnötter', 'Mandlar', 'Kokosnötter'],
     'Där växer det hasselnötter, och barnen fyller en hel påse.', '{森|もり}にはヘーゼルナッツが{生|は}えています。'),
  tf('q2', 'detail', 'Leo knäcker nötterna försiktigt.', False,
     'Leo slår för hårt, och nötterna går sönder.', 'レオは{強|つよ}くたたきすぎて、ナッツが{割|わ}れてしまいます。'),
  ch('q3', 'usage', 'Vad händer med nötterna när Aiko rostar dem?', ['De blir bruna och får mer smak.', 'De blir mjuka.', 'De blir vita.', 'De går sönder.'],
     'Då blir de bruna och får mer smak.', 'ナッツを{煎|い}ると、{茶色|ちゃいろ}になって{香|かお}りが{強|つよ}くなります。'),
  ch('q4', 'inference', 'Varför får barnen inte ta med jordnötter till skolan?', ['En kompis blir sjuk av jordnötter.', 'Jordnötter är för dyra.', 'Läraren tycker inte om dem.', 'Det är förbjudet i hela Sverige.'],
     'Mia har en kompis i klassen som blir sjuk av jordnötter.', 'ミアのクラスにピーナッツを{食|た}べられない{友|とも}だちがいるからです。'),
  tf('q5', 'detail', 'Familjen ger solrosfrön till fåglarna.', True,
     'Fröna från solrosorna i trädgården ger de till fåglarna i vinter.', 'ひまわりの{種|たね}は、{冬|ふゆ}に{鳥|とり}にあげます。'),
 ])
conv = ('Ni pratar om nötter och frön, och om mat från skogen.',
 ['Vilka nötter tycker du bäst om?', 'Har du plockat något i skogen, till exempel bär eller nötter?', 'Äter man pumpa ofta i Japan? Hur lagar man den?', 'Vet du någon som inte tål nötter?'])
v2(106, 'notter-och-fron', 'Nötter och frön', 'ナッツと{種|たね}',
   'Lär dig säga vad olika nötter och frön heter, berätta hur man tar hand om dem i köket och prata om att vissa blir sjuka av nötter.',
   'いろいろなナッツや{種|たね}の{名前|なまえ}を{言|い}い、{台所|だいどころ}でどう{扱|あつか}うかを{説明|せつめい}して、ナッツが{食|た}べられないことについても{話|はな}せるようになります。',
   'A2', reading, conv, tags=['mat', 'natur', 'hösten'])
