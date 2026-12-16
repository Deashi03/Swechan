import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.lagsport.1', usageNote={'sv': 'Motsatsen är idrott där man är ensam, till exempel på banan eller i vattnet.',
    'ja': '{反対|はんたい}は、トラックや{水|みず}の{中|なか}などで{一人|ひとり}で{競|きそ}うスポーツです。'})
fix('s.elitidrott.1', examples=[
    {'sv': 'Hon har valt elitidrott och tränar varje dag.', 'ja': '{彼女|かのじょ}はトップレベルの{競技|きょうぎ}を{選|えら}び、{毎日|まいにち}{練習|れんしゅう}しています。'},
    {'sv': 'Att kombinera elitidrott med skolan är svårt.', 'ja': 'エリートスポーツと{学校|がっこう}を{両立|りょうりつ}させるのは{難|むずか}しいです。'}])
fix('s.väntelista.1', defSv='En lista med namn på dem som vill ha en tid eller en plats om någon annan inte kan komma.',
    defJa='ほかの{人|ひと}が{来|こ}られなくなったときに、その{時間|じかん}や{席|せき}がほしい{人|ひと}の{名前|なまえ}を{書|か}いたリスト。')

reading = ('En grupp för alla', [
 'I Mias förening finns det många träningsgrupper. De yngsta kallas knattar och är fyra till sex år. Tränarna delar in barnen efter ålder, och varje åldersgrupp har sin egen träningstid i hallen.',
 'Mia är elva år och spelar innebandy i gruppen för flickor som är födda samma år som hon. Hon tycker om lagsport, för det är roligt att vinna tillsammans. Hennes kompis Ida har i stället börjat med simning, där man är ensam i vattnet.',
 'När barnen blir äldre blir de juniorer, och efter det seniorer. I idrott betyder senior en vuxen spelare, inte en gammal människa. Några juniorer väljer elitidrott och tränar nästan varje dag. Men det mesta i klubben är breddidrott: alla får vara med, oavsett nivå.',
 'Aiko vill också börja spela. Klubben har en grupp för vuxna nybörjare, men den är full, så hon hamnar på en väntelista. Under tiden får hon prova på i motionärsgruppen på söndagar. Där spelar Kenji, som är fyrtiotvå och mest vill röra på sig.',
 'Efter några veckor känner Aiko sig hemma i gruppen. Alla hälsar på varandra, och efter träningen fikar de tillsammans. – Jag är inte bra, men det gör ingenting här, säger hon och skrattar.',
 ], [
  ch('q1', 'detail', 'Hur delar tränarna in barnen?', ['Efter ålder', 'Efter hur långa de är', 'Efter vilken skola de går i', 'Efter hur mycket de betalar'],
     'Tränarna delar in barnen efter ålder, och varje åldersgrupp har sin egen träningstid i hallen.', 'コーチは{子|こ}どもたちを{年齢|ねんれい}で{分|わ}けます。'),
  ch('q2', 'usage', 'Vad betyder senior i texten?', ['En vuxen spelare', 'En gammal människa', 'En ny tränare', 'Ett litet barn'],
     'I idrott betyder senior en vuxen spelare, inte en gammal människa.', 'スポーツでは、「senior」は{高齢者|こうれいしゃ}ではなく{大人|おとな}の{選手|せんしゅ}のことです。'),
  ch('q3', 'detail', 'Varför hamnar Aiko på en väntelista?', ['Gruppen för vuxna nybörjare är full', 'Hon är för gammal', 'Hon har inte betalat', 'Hon spelar för dåligt'],
     'Klubben har en grupp för vuxna nybörjare, men den är full, så hon hamnar på en väntelista.', '{大人|おとな}の{初心者|しょしんしゃ}グループがいっぱいなので、キャンセル{待|ま}ちリストに{載|の}ります。'),
  tf('q4', 'detail', 'De flesta i klubben håller på med elitidrott.', False,
     'Men det mesta i klubben är breddidrott: alla får vara med, oavsett nivå.', 'クラブの{活動|かつどう}のほとんどは、{誰|だれ}でも{参加|さんか}できる{市民|しみん}スポーツです。'),
  tf('q5', 'inference', 'Aiko trivs i motionärsgruppen.', True,
     'Efter några veckor känner Aiko sig hemma i gruppen.', '{数週間後|すうしゅうかんご}、アイコはグループに{居心地|いごこち}のよさを{感|かん}じています。'),
 ])
conv = ('Ni pratar om idrottsföreningar och om att träna i grupp.',
 ['Har du tränat i en förening eller en klubb? Vad gjorde ni?', 'Tycker du mer om lagsport eller om att träna ensam?', 'Hur fungerar idrott för barn i Japan, i skolan eller i klubbar?', 'Vad är viktigast för dig när du tränar: att vinna eller att ha roligt?'])
v2(46, 'traningsgrupper', 'Träningsgrupper', '{練習|れんしゅう}グループ',
   'Lär dig berätta hur en svensk idrottsförening delar in sina grupper och hitta en grupp som passar dig.',
   'スウェーデンのスポーツクラブがどのようにグループを{分|わ}けているかを{話|はな}し、{自分|じぶん}に{合|あ}うグループを{見|み}つけられるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'förening'])
