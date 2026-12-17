import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Hiroshi lär sig spela piano', [
 'Hiroshi är fyrtio år och har alltid velat spela piano. I januari började han ta lektioner hos en lärare i Göteborg. Han lägger ner tid på att öva varje kväll efter jobbet.',
 'De första månaderna ser han att det börjar gå framåt. Hiroshi övar in en enkel vals och spelar den för sin fru Naoko. – Jag känner igen den! säger hon. Den spelade min mormor.',
 'Men i maj hamnar han på en platå. Han övar lika mycket som förut, men han blir inte bättre. Han börjar tröttna och vill nästan sluta.',
 'Läraren säger att det är normalt. – Nu får du ligga i lite extra, säger hon. Öva upp fingrarna med korta övningar varje dag, så kommer det att lossna.',
 'Efter några veckor har hans spel förbättrats mycket. Till sommaren finslipar han valsen inför en liten konsert på musikskolan. När han har spelat klart klappar Naoko längst fram.',
 ], [
  ch('q1', 'detail', 'När övar Hiroshi?', ['Varje kväll efter jobbet', 'Varje morgon före jobbet', 'Bara på helgen', 'En gång i månaden'],
     'Han lägger ner tid på att öva varje kväll efter jobbet.', 'ヒロシは{毎晩|まいばん}、{仕事|しごと}のあとで{練習|れんしゅう}に{時間|じかん}をかけています。'),
  tf('q2', 'detail', 'Naoko känner igen valsen.', True,
     '– Jag känner igen den! säger hon.', 'ナオコは「この{曲|きょく}、{知|し}ってる！」と{言|い}います。'),
  ch('q3', 'usage', 'Vad betyder det att Hiroshi hamnar på en platå?', ['Han övar men blir inte bättre.', 'Han flyttar till ett berg.', 'Han slutar spela.', 'Han får en ny lärare.'],
     'Han övar lika mycket som förut, men han blir inte bättre.', 'ヒロシは{前|まえ}と{同|おな}じだけ{練習|れんしゅう}しても、{上達|じょうたつ}しません。'),
  ch('q4', 'detail', 'Vad säger läraren att han ska göra?', ['Öva upp fingrarna med korta övningar', 'Sluta öva en tid', 'Spela en ny sång', 'Köpa ett nytt piano'],
     'Öva upp fingrarna med korta övningar varje dag, så kommer det att lossna.', '{先生|せんせい}は、{毎日短|まいにちみじか}い{練習|れんしゅう}で{指|ゆび}を{鍛|きた}えるように{言|い}います。'),
  tf('q5', 'inference', 'Hiroshi slutade spela piano i maj.', False,
     'Efter några veckor har hans spel förbättrats mycket.', '{数週間後|すうしゅうかんご}、ヒロシの{演奏|えんそう}はずっとよくなりました。やめてはいません。'),
 ])
conv = ('Ni pratar om att lära sig något nytt och om att öva.',
 ['Vad har du lagt ner mycket tid på att lära dig?', 'Har du hamnat på en platå någon gång? Vad gjorde du då?', 'Vad gör du när du börjar tröttna på något?', 'Hur övar du upp din svenska?'])
v2(104, 'bli-battre-genom-att-ova', 'Bli bättre genom att öva', '{練習|れんしゅう}して{上達|じょうたつ}する',
   'Lär dig berätta hur du övar, säga att det går framåt eller står still och beskriva hur du blir bättre på något.',
   'どのように{練習|れんしゅう}しているか、{上達|じょうたつ}しているか{伸|の}び{悩|なや}んでいるかを{伝|つた}え、どうやって{何|なに}かが{上手|じょうず}になるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'lärande', 'musik'])
