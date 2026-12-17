import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Middag på krogen', [
 'Maria fyller fyrtio år och bjuder sin familj på middag på en restaurang i Gamla stan i Stockholm. Hennes vän Kenji från Japan är också med. De är sju personer, och två av dem är barn.',
 'Servitören ger dem menyerna. Där finns förrätter, varmrätter och efterrätter, och längst bak en barnmeny med köttbullar och pannkakor. Urvalet är stort, och Kenji vet inte vad han ska välja.',
 '– Vad är husets specialitet? frågar Maria. – Fläsk med rotmos, svarar servitören. Det är en gammal svensk rätt. Kenji vill gärna pröva den. Rotmos är gjort av kålrot, potatis och morötter, förklarar Maria.',
 'Till förrätt beställer de några smårätter som alla kan dela: sill, ägg och lite rökt lax. Marias bror ber att få se vinlistan, men de flesta dricker vatten eller öl utan alkohol.',
 'Efter varmrätten är alla mätta. – Vill ni ha dessert? frågar servitören. Barnen vill ha glass, och Maria tar en kaka med kaffe. – Det finns alltid plats för efterrätt, skrattar hon.',
 ], [
  ch('q1', 'detail', 'Vad finns på barnmenyn?', ['Köttbullar och pannkakor', 'Sill och ägg', 'Fläsk med rotmos', 'Glass och kaka'],
     'Där finns förrätter, varmrätter och efterrätter, och längst bak en barnmeny med köttbullar och pannkakor.', 'お{子様|こさま}メニューにはミートボールとパンケーキがあります。'),
  ch('q2', 'usage', 'Vad betyder ”husets specialitet”?', ['Den rätt som restaurangen är känd för', 'Den billigaste rätten', 'En rätt för barn', 'En liten rätt att dela'],
     '– Vad är husets specialitet? frågar Maria.', '「husets specialitet」は、その{店|みせ}の{名物|めいぶつ}{料理|りょうり}のことです。'),
  tf('q3', 'detail', 'Rotmos är gjort av kålrot, potatis och morötter.', True,
     'Rotmos är gjort av kålrot, potatis och morötter, förklarar Maria.', 'マリアは、{根菜|こんさい}のマッシュはスウェーデンかぶ、じゃがいも、にんじんで{作|つく}ると{説明|せつめい}します。'),
  tf('q4', 'inference', 'Alla vid bordet dricker vin.', False,
     'Marias bror ber att få se vinlistan, men de flesta dricker vatten eller öl utan alkohol.', 'ほとんどの{人|ひと}は{水|みず}かノンアルコールビールを{飲|の}んでいます。'),
  ch('q5', 'detail', 'Vad tar Maria efter varmrätten?', ['En kaka med kaffe', 'Glass', 'Inget', 'Fler smårätter'],
     'Barnen vill ha glass, och Maria tar en kaka med kaffe.', 'マリアはケーキとコーヒーを{頼|たの}みます。'),
 ])
conv = ('Ni pratar om att äta på restaurang.',
 ['Äter du förrätt, varmrätt och efterrätt när du går på restaurang?', 'Har du ätit en svensk specialitet? Vad tyckte du?', 'Vad är en typisk barnmeny i Japan?', 'Delar man ofta smårätter när man äter ute i Japan?'])
v3(257, 'restaurangmenyer', 'Restaurangmenyer', 'レストランのメニュー',
   'Lär dig förstå en svensk restaurangmeny, fråga om rätterna och beställa en middag i flera steg.',
   'スウェーデンのレストランのメニューを{理解|りかい}し、{料理|りょうり}について{質問|しつもん}して、コース{形式|けいしき}の{夕食|ゆうしょく}を{注文|ちゅうもん}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'restaurang'])
