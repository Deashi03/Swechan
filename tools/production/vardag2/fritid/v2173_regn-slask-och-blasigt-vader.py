import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.halt-adj.1', examples=[{'sv': 'Gå försiktigt, det är halt på gatan.', 'ja': '{気|き}をつけて{歩|ある}いて。{道|みち}がすべりやすいよ。'}])
fix('s.vindjacka.1', examples=[{'sv': 'Ta med vindjackan, det blåser mycket vid havet.', 'ja': '{海|うみ}のそばは{風|かぜ}が{強|つよ}いから、ウインドブレーカーを{持|も}っていって。'}])

reading = ('En vecka i november', [
 'På måndagen är det soligt men blåsigt. Sara tar på sig vindjackan och cyklar till jobbet. Hon har medvind hela vägen och kommer fram på en kvart. Flaggorna utanför kontoret fladdrar i vinden.',
 'Efter jobbet går hon och hennes son Albin till parken för att flyga drake. Draken stiger högt upp i luften, och Albin skrattar. På kvällen börjar det regna. Sara ligger i sängen och lyssnar på regnet som smattrar mot taket.',
 'På onsdagsmorgonen är det dimma. Sara kör bil till ett möte och tänder dimljuset, för hon ser bara några meter framåt.',
 'På torsdagen blir det kallare, och på eftermiddagen faller snöslask från en grå himmel. Snart är gatorna fulla av slask, och skorna blir blöta.',
 'På natten fryser slasket. – Akta dig, det är halt! säger grannen på fredagsmorgonen. Sara går mycket långsamt till bussen. På radion säger de att det är risk för halka på vägarna hela dagen.',
 ], [
  ch('q1', 'detail', 'Varför kommer Sara fram så fort på måndagen?', ['Hon har medvind.', 'Hon tar bilen.', 'Hon åker buss.', 'Det är ingen vind alls.'],
     'Hon har medvind hela vägen och kommer fram på en kvart.', 'ずっと{追|お}い{風|かぜ}だったので、15{分|ふん}で{着|つ}きました。'),
  tf('q2', 'detail', 'Sara hör regnet mot taket på kvällen.', True,
     'Sara ligger i sängen och lyssnar på regnet som smattrar mot taket.', 'サラはベッドで、{雨|あめ}が{屋根|やね}にぱらぱらと{当|あ}たる{音|おと}を{聞|き}いています。'),
  ch('q3', 'usage', 'När tänder man dimljuset?', ['När man ser dåligt på grund av dimma', 'När det är soligt', 'När man parkerar bilen', 'När det blåser mycket'],
     'Sara kör bil till ett möte och tänder dimljuset, för hon ser bara några meter framåt.', '{霧|きり}で{前|まえ}がよく{見|み}えないときに、フォグランプをつけます。'),
  ch('q4', 'usage', 'Vad är slask?', ['Blöt och smutsig snö på marken', 'Torr och kall luft', 'En stark vind', 'Is på en sjö'],
     'Snart är gatorna fulla av slask, och skorna blir blöta.', '「slask」は、{溶|と}けかけて{濡|ぬ}れた{汚|きたな}い{雪|ゆき}のことです。'),
  tf('q5', 'inference', 'Det var halt på fredagen eftersom slasket hade frusit.', True,
     'På natten fryser slasket.', '{夜|よる}にぐちゃぐちゃの{雪|ゆき}が{凍|こお}ったので、{道|みち}がすべりやすくなりました。'),
 ])
conv = ('Ni pratar om väder: vind, regn, slask och halka.',
 ['Vilket väder tycker du bäst om? Varför?', 'Har du flugit drake någon gång? Var?', 'Vad är värst: slask, snöslask eller halka?', 'Hur gör man för att inte halka när det är halt?'])
v2(173, 'regn-slask-och-blasigt-vader', 'Regn, slask och blåsigt väder', '{雨|あめ}、みぞれ、{風|かぜ}の{強|つよ}い{天気|てんき}',
   'Lär dig berätta hur vädret är under en höstvecka, från blåst och regn till dimma, slask och halka, och vad man gör då.',
   '{秋|あき}の{一週間|いっしゅうかん}の{天気|てんき}について、{強|つよ}い{風|かぜ}や{雨|あめ}から{霧|きり}、ぐちゃぐちゃの{雪|ゆき}、{路面|ろめん}の{凍結|とうけつ}まで、そのとき{何|なに}をするかも{含|ふく}めて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'väder'])
