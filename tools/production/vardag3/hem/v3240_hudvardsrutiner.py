import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Hudvård i två länder', [
 'Naoko och Ingrid är kollegor. En dag i fikarummet börjar de prata om hudvård. Ingrid säger att hennes hy har blivit torr nu när det är vinter.',
 '– Vilken hudtyp har du? frågar Naoko. – Torr, tror jag, säger Ingrid. Jag tvättar bara ansiktet med vatten och tar lite fuktkräm på morgonen.',
 'Naoko berättar om hur många i Japan gör. Först kommer rengöring, så att porerna blir rena. Sedan tar man ansiktsvatten, och efter det en kräm. – I Japan har nästan alla ansiktsvatten i badrummet, säger hon.',
 'På kvällen har Naoko en nattkräm, och en gång i veckan gör hon peeling. – Men inte oftare, säger hon. Annars blir huden röd. Och på sommaren använder hon alltid solkräm med hög solskyddsfaktor, även när hon bara går till jobbet.',
 'Ingrid lyssnar och skrattar. – Det låter som mycket jobb. Men jag ska nog köpa en nattkräm. Naoko lovar att följa med till affären och hjälpa henne att välja en som passar torr hy.',
 ], [
  ch('q1', 'detail', 'Varför har Ingrids hy blivit torr?', ['Det är vinter.', 'Hon har gjort peeling för ofta.', 'Hon har varit i solen.', 'Hon har bytt kräm.'],
     'Ingrid säger att hennes hy har blivit torr nu när det är vinter.', 'イングリッドは、{冬|ふゆ}になって{肌|はだ}が{乾燥|かんそう}してきたと{言|い}っています。'),
  ch('q2', 'detail', 'Vad gör Ingrid med ansiktet på morgonen?', ['Hon tvättar det med vatten och tar fuktkräm.', 'Hon tar ansiktsvatten och nattkräm.', 'Hon gör peeling.', 'Hon tar solkräm.'],
     'Jag tvättar bara ansiktet med vatten och tar lite fuktkräm på morgonen.', 'イングリッドは{水|みず}で{顔|かお}を{洗|あら}い、{朝|あさ}に{少|すこ}し{保湿|ほしつ}クリームをつけるだけです。'),
  ch('q3', 'usage', 'Vad kommer först i den japanska rutinen som Naoko berättar om?', ['Rengöring', 'Ansiktsvatten', 'Nattkräm', 'Peeling'],
     'Först kommer rengöring, så att porerna blir rena.', '{最初|さいしょ}はクレンジングで、{毛穴|けあな}をきれいにします。'),
  tf('q4', 'detail', 'Naoko gör peeling varje dag.', False,
     'På kvällen har Naoko en nattkräm, och en gång i veckan gör hon peeling.', 'ナオコがピーリングをするのは{週|しゅう}に1{回|かい}だけです。'),
  tf('q5', 'inference', 'Ingrid vill pröva något av det som Naoko berättar om.', True,
     'Men jag ska nog köpa en nattkräm.', 'イングリッドはナイトクリームを{買|か}ってみようと{思|おも}っています。'),
 ])
conv = ('Ni pratar om att ta hand om huden.',
 ['Hur ser din hudvård ut på morgonen och på kvällen?', 'Vilken hudtyp har du? Ändras den under året?', 'Använder du solkräm i vardagen?', 'Varför tror du att hudvård är så viktigt för många i Japan?'])
v3(240, 'hudvardsrutiner', 'Hudvårdsrutiner', 'スキンケアの{習慣|しゅうかん}',
   'Lär dig berätta hur du tar hand om huden och jämföra hudvård i Japan och Sverige.',
   '{自分|じぶん}の{肌|はだ}の{手入|てい}れの{仕方|しかた}を{話|はな}し、{日本|にほん}とスウェーデンのスキンケアを{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['vardag', 'hudvård', 'kultur'])
