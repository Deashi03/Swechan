import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.spjälka.2', examples=[
 {'sv': 'Han spjälkade en bit trä till små stickor.', 'ja': '{彼|かれ}は{木|き}の{塊|かたまり}を{細|ほそ}い{焚|た}きつけに{割|わ}りました。'}])
reading = ('Kolhydrater och fett i maten', [
 'Kolhydrater och fett är två av de viktigaste ämnena i vår mat. Båda ger kroppen energi, men de är byggda på olika sätt.',
 'Socker är de minsta kolhydraterna. Det vanliga sockret som man har i kaffet heter sackaros i kemin. En molekyl sackaros består av en molekyl druvsocker och en molekyl fruktsocker som sitter ihop. Om man värmer socker i en stekpanna, smälter det och blir brunt. Man säger att man karamelliserar sockret. Det är en kemisk reaktion, och man kan inte få tillbaka det vita sockret.',
 'Stärkelse och cellulosa är långa kedjor av druvsocker. Växterna sparar stärkelse som näring i till exempel potatis, ris och vete. Potatismjöl är nästan ren stärkelse och används för att göra såser tjocka. När vi äter stärkelse, spjälkar enzymer kedjorna till druvsocker, som kroppen kan ta upp. Cellulosa gör växterna starka, men människan kan inte spjälka den. Därför kan vi inte äta gräs eller trä.',
 'Fett består till stor del av fettsyror, som har en lång kolkedja. Om kedjan bara har enkelbindningar, kallas fettet mättat fett. Kedjorna är raka och kan ligga tätt, och därför är mättat fett fast, som smör. I omättat fett har kedjorna en eller flera dubbelbindningar. Kedjorna böjer sig, och fettet blir flytande, som olivolja.',
 'Vilket fett man äter kan påverka hälsan. Mycket mättat fett kan höja kolesterolet i blodet, och för mycket kolesterol är dåligt för hjärtat. Därför rekommenderar man att byta en del av smöret mot oljor med omättat fett.'],
 [ch('q1', 'detail', 'Vad består en molekyl sackaros av?', ['Druvsocker och fruktsocker', 'Stärkelse och cellulosa', 'Fettsyror och socker', 'Bara druvsocker'],
     'En molekyl sackaros består av en molekyl druvsocker och en molekyl fruktsocker som sitter ihop.', 'ショ{糖|とう}の{分子|ぶんし}は、ブドウ{糖|とう}と{果糖|かとう}の{分子|ぶんし}がつながってできています。'),
  tf('q2', 'inference', 'Man kan få tillbaka vitt socker från karamelliserat socker.', False,
     'Det är en kemisk reaktion, och man kan inte få tillbaka det vita sockret.', 'カラメル{化|か}は{化学反応|かがくはんのう}なので、{白|しろ}い{砂糖|さとう}には{戻|もど}りません。'),
  ch('q3', 'usage', 'Vad gör enzymerna med stärkelse när vi äter?', ['De spjälkar den till druvsocker', 'De gör den till fett', 'De gör den till cellulosa', 'De karamelliserar den'],
     'När vi äter stärkelse, spjälkar enzymer kedjorna till druvsocker, som kroppen kan ta upp.', '{酵素|こうそ}がでんぷんの{鎖|くさり}をブドウ{糖|とう}に{分解|ぶんかい}します。'),
  ch('q4', 'detail', 'Varför är mättat fett fast?', ['Kedjorna är raka och kan ligga tätt', 'Kedjorna har dubbelbindningar', 'Det innehåller mycket socker', 'Det kommer från växter'],
     'Kedjorna är raka och kan ligga tätt, och därför är mättat fett fast, som smör.', '{鎖|くさり}がまっすぐで、すき{間|ま}なく{並|なら}ぶので、{飽和脂肪|ほうわしぼう}は{固体|こたい}です。'),
  tf('q5', 'detail', 'Mycket mättat fett kan höja kolesterolet i blodet.', True,
     'Mycket mättat fett kan höja kolesterolet i blodet, och för mycket kolesterol är dåligt för hjärtat.', '{飽和脂肪|ほうわしぼう}を{多|おお}くとると、{血液|けつえき}のコレステロールが{上|あ}がることがあります。')])
conv = ('Ni pratar om kolhydrater och fett i maten ni äter.',
 ['Vilken mat med mycket stärkelse äter du oftast?', 'Lagar du mat med smör eller med olja? Varför?',
  'Vad används potatismjöl och katakuriko till i japansk och svensk matlagning?', 'Tänker du på hur mycket socker och fett du äter? Hur?'])
fd(261, 'socker-starkelse-och-fett', 'Socker, stärkelse och fett', '{糖|とう}、でんぷん、{脂肪|しぼう}',
   'Lär dig förklara hur socker, stärkelse och fett är byggda och vad som händer med dem i köket och i kroppen.',
   '{糖|とう}、でんぷん、{脂肪|しぼう}がどのようにできているか、そして{台所|だいどころ}や{体|からだ}の{中|なか}でどうなるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'näring'])
