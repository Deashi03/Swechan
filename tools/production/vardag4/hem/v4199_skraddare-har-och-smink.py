import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Majas stora dag', [
 'Maja ska gifta sig i juni. Hon har en gammal klänning efter sin mormor, men den är för stor och har en reva i kjolen. Hon tar med den till en skräddare.',
 '– Klänningen är lagningsbar, säger skräddaren Omar. Jag kan också ändra den, så att den blir nästan som måttsydd. Kom tillbaka på en provning om två veckor.',
 'Vid provningen sitter klänningen perfekt. Maja är så glad att hon nästan gråter.',
 'På bröllopsdagen hjälper hennes syster Ida till med håret. Först sprayar hon värmeskydd i håret. Sedan gör hon det rakt med en plattång, och till sist gör hon stora lockar med en locktång.',
 'Sedan hjälper Ida henne att sminka sig. Med en mjuk sminkborste tar hon lite rouge på kinderna. Maja vill inte ha rött läppstift, så hon tar läppglans i stället.',
 'Sent på natten, efter festen, står Maja trött vid spegeln. Sminkborttagningen står på hyllan. – Det var den bästa dagen i mitt liv, säger hon.'],
 [ch('q1', 'detail', 'Varför går Maja till skräddaren?', ['Klänningen är för stor och har en reva.', 'Hon vill köpa en ny klänning.', 'Hon ska börja jobba där.', 'Klänningen är för liten.'],
     'Hon har en gammal klänning efter sin mormor, men den är för stor och har en reva i kjolen.', 'おばあさんのドレスはマヤには{大|おお}きすぎて、スカートに{裂|さ}け{目|め}もあるからです。'),
  ch('q2', 'usage', 'Vad betyder det att klänningen är lagningsbar?', ['Den går att laga.', 'Den är ny.', 'Den måste slängas.', 'Den är sydd efter Majas mått.'],
     '– Klänningen är lagningsbar, säger skräddaren Omar.', '「lagningsbar」は{直|なお}せるという{意味|いみ}です。ドレスは{捨|す}てずに{修理|しゅうり}できます。'),
  tf('q3', 'inference', 'Maja är nöjd när hon provar klänningen.', True,
     'Maja är så glad att hon nästan gråter.', '{試着|しちゃく}のとき、ドレスがぴったりで、マヤは{泣|な}きそうなほど{喜|よろこ}んでいます。'),
  ch('q4', 'detail', 'Vad gör Ida först med håret?', ['Hon sprayar värmeskydd i det.', 'Hon gör lockar med locktången.', 'Hon gör det rakt med plattången.', 'Hon tvättar det.'],
     'Först sprayar hon värmeskydd i håret.', 'イーダはまず、{髪|かみ}に{熱|ねつ}ダメージ{防止剤|ぼうしざい}をスプレーします。'),
  tf('q5', 'detail', 'Maja har rött läppstift på bröllopet.', False,
     'Maja vill inte ha rött läppstift, så hon tar läppglans i stället.', 'マヤは{赤|あか}い{口紅|くちべに}ではなく、リップグロスをつけます。')])
conv = ('Ni pratar om att förbereda sig inför en fest: kläder hos skräddaren, håret och sminket.',
 ['Har du lämnat kläder till en skräddare? Vad gjorde hen?', 'Använder du plattång eller locktång?',
  'Vad gör du med håret och ansiktet före en stor fest?', 'Hur förbereder man sig inför ett bröllop i Japan?'])
v4(199, 'skraddare-har-och-smink', 'Skräddare, hår och smink', '{仕立|した}て{屋|や}、{髪|かみ}、メイク',
   'Lär dig prata med en skräddare om att laga och ändra kläder, och berätta hur du gör i ordning håret och ansiktet inför en fest.',
   '{仕立|した}て{屋|や}で{服|ふく}の{修理|しゅうり}や{直|なお}しについて{話|はな}し、パーティーの{前|まえ}に{髪|かみ}や{顔|かお}をどう{整|ととの}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kläder', 'skönhet'])
