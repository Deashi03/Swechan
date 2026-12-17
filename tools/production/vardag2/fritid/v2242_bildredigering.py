import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.framkalla.2', explanation={'sv': 'När man tog bilder med film såg man inte bilderna direkt. Man fick framkalla filmen, antingen själv i ett mörkrum eller i en fotoaffär. I dag framkallar bara de som tycker om att ta bilder med film. Att redigera en bild är något annat: då ändrar man en bild som redan finns.',
    'ja': 'フィルムで{写真|しゃしん}を{撮|と}っていたころは、{写真|しゃしん}をすぐに{見|み}ることはできませんでした。{暗室|あんしつ}で{自分|じぶん}で、または{写真|しゃしん}{屋|や}でフィルムを{現像|げんしょう}する{必要|ひつよう}がありました。{今|いま}{現像|げんしょう}するのは、フィルムで{撮|と}るのが{好|す}きな{人|ひと}だけです。「redigera（{編集|へんしゅう}する）」は{別|べつ}のことで、すでにある{写真|しゃしん}に{手|て}を{加|くわ}えることです。'})

reading = ('Gamla och nya bilder', [
 'Yuki har varit i Abisko och tagit hundratals bilder. Hon tycker mest om naturfotografi: fjäll, sjöar och djur. Nu sitter hon vid datorn med ett program för bildredigering. Hennes granne Per, som är 78 år, tittar nyfiket på.',
 'Bilderna av fjällen har hon tagit på bredden, så att hela landskapet kommer med. En bild av en stor björk har hon tagit underifrån, och då ser trädet mycket högt ut. På en annan bild glömde hon att zooma ut, så toppen av berget saknas.',
 'Först ska Yuki räta upp horisonten, som lutar lite. Sedan höjer hon mättnaden lite. – Inte för mycket, säger hon. Annars ser färgerna konstiga ut.',
 'Per berättar att han tog många bilder på sextiotalet. – Då fanns det inga program. Jag framkallade filmen själv i ett mörkrum i källaren. Allt var svartvitt, och det tog en hel kväll att göra några bilder.',
 'Till sist vill Yuki skriva ut de bästa bilderna och sätta upp dem på väggen. Per vill gärna ha en, men i svartvitt, förstås.',
 ], [
  ch('q1', 'detail', 'Var har Yuki tagit bilderna?', ['I Abisko', 'I Göteborg', 'I Japan', 'Hemma hos Per'],
     'Yuki har varit i Abisko och tagit hundratals bilder.', 'アビスコで{撮|と}りました。'),
  ch('q2', 'usage', 'Varför har Yuki tagit bilderna av fjällen på bredden?', ['Så att hela landskapet kommer med', 'Så att trädet ser högt ut', 'Så att färgerna blir starkare', 'Så att bilden blir svartvit'],
     'Bilderna av fjällen har hon tagit på bredden, så att hela landskapet kommer med.', '{風景|ふうけい}{全体|ぜんたい}が{入|はい}るように、{横|よこ}{向|む}きで{撮|と}りました。'),
  ch('q3', 'detail', 'Vad gjorde Per i mörkrummet?', ['Han framkallade filmen.', 'Han redigerade på datorn.', 'Han skrev ut bilder från mobilen.', 'Han tog bilder av fjällen.'],
     'Jag framkallade filmen själv i ett mörkrum i källaren.', '{地下室|ちかしつ}の{暗室|あんしつ}で、フィルムを{自分|じぶん}で{現像|げんしょう}しました。'),
  tf('q4', 'inference', 'Hela berget syns på en av bilderna där Yuki inte zoomade ut.', False,
     'På en annan bild glömde hon att zooma ut, så toppen av berget saknas.', 'ズームアウトし{忘|わす}れたので、{山|やま}の{頂上|ちょうじょう}が{写|うつ}っていません。'),
  tf('q5', 'inference', 'Per vill ha en bild utan färger.', True,
     'Per vill gärna ha en, men i svartvitt, förstås.', 'ペールは{白黒|しろくろ}の{写真|しゃしん}をほしがっています。'),
 ])
conv = ('Ni pratar om att ta och redigera bilder.',
 ['Brukar du redigera dina bilder innan du visar dem för andra?', 'Tar du oftast bilder på bredden eller på höjden?', 'Har du sett någon framkalla bilder i ett mörkrum?', 'Tycker du om svartvita bilder? Varför eller varför inte?'])
v2(242, 'bildredigering', 'Bildredigering', '{画像|がぞう}{編集|へんしゅう}',
   'Lär dig berätta hur du tar och redigerar en bild, och hur man gjorde förr, när bilderna framkallades i ett mörkrum.',
   '{写真|しゃしん}の{撮|と}り{方|かた}と{編集|へんしゅう}のしかた、そして{暗室|あんしつ}で{写真|しゃしん}を{現像|げんしょう}していた{昔|むかし}のやり{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'fotografi', 'dator'])
