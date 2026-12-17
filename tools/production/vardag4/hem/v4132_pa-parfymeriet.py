import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.rouge.1', defSv='Röd eller rosa färg som man har på kinderna när man sminkar sig.',
    explanation={'sv': 'Rouge är röd eller rosa färg som man har på kinderna när man sminkar sig, så att man ser lite friskare och gladare ut. Ordet kommer från franska och betyder röd.',
                 'ja': '「rouge」は、{化粧|けしょう}をするときにほおにつける{赤|あか}やピンクの{色|いろ}で、{少|すこ}し{健康|けんこう}そうで{明|あか}るく{見|み}えます。フランス{語|ご}から{来|き}た{言葉|ことば}で、「{赤|あか}」という{意味|いみ}です。'})
fix('s.mascara.1', defSv='Färg som gör de små håren vid ögonen längre och mörkare.', defJa='{目|め}のまわりの{毛|け}を{長|なが}く{黒|くろ}く{見|み}せる{化粧品|けしょうひん}。')
fix('s.parfymeri.1', explanation={'sv': 'Ett parfymeri är en butik som säljer parfym, kosmetika och hudvård. Ofta kan man testa dofterna och få råd av personalen. Det är ett vanligt ställe att köpa presenter.',
    'ja': '「parfymeri」は{香水|こうすい}や{化粧品|けしょうひん}、スキンケア{用品|ようひん}を{売|う}る{店|みせ}です。たいてい{香|かお}りを{試|ため}したり、{店員|てんいん}にアドバイスをもらったりできます。プレゼントを{買|か}うのによく{行|い}く{店|みせ}です。'})
reading = ('En present till mamma', [
 'Jonas mamma fyller sextio år på lördag, och han vill köpa en parfym till henne. Han går till ett parfymeri i stan. Där är det ljust, och det doftar starkt av blommor.',
 'En kvinna i butiken, Elin, frågar vad han letar efter. – Min mamma gillar friska dofter, säger Jonas. – Då passar en parfym med citrus, säger Elin. Hon sprayar lite på ett papper.',
 'Elin förklarar att parfymen har flera doftnoter. Först känner man citron och apelsin, sedan blommor och till sist trä. Citrusen försvinner efter några minuter, men träet stannar kvar länge.',
 'Jonas tittar på priset och blir lite förvånad. – Finns det något billigare? frågar han. – Ja, samma doft finns som eau de toilette. Den är inte lika stark, men den passar bra till sommaren.',
 'Han köper en eau de toilette i en vacker blå parfymflaska. Elin ger honom också tre doftprov, så att mamma kan testa andra dofter hemma.',
 'På väg ut ser han hyllorna med ögonskugga, kajal, mascara och rouge i alla färger. Hans syster Sara sminkar sig ofta, men Jonas vet inte vad hon vill ha. – Hon får ett presentkort nästa gång, tänker han.'],
 [ch('q1', 'detail', 'Varför går Jonas till parfymeriet?', ['Han vill köpa en present till sin mamma.', 'Han vill köpa något till sin syster.', 'Han arbetar där.', 'Han vill testa mascara.'],
     'Jonas mamma fyller sextio år på lördag, och han vill köpa en parfym till henne.', 'お{母|かあ}さんが{土曜日|どようび}に60{歳|さい}になるので、ヨナスは{香水|こうすい}をプレゼントしたいと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad är en doftnot?', ['En del av en doft, till exempel trä', 'Ett litet papper med priset', 'En stor parfymflaska', 'Något man har på ögonen'],
     'Elin förklarar att parfymen har flera doftnoter.', '「doftnot」は{香|かお}りの{一部|いちぶ}のことです。この{香水|こうすい}では、シトラス、{花|はな}、{木|き}の{香|かお}りが{順番|じゅんばん}に{感|かん}じられます。'),
  tf('q3', 'inference', 'Eau de toilette kostar mindre än parfymen.', True,
     '– Finns det något billigare? frågar han.', 'ヨナスがもっと{安|やす}いものを{聞|き}くと、エリンはオードトワレをすすめるので、そちらのほうが{安|やす}いとわかります。'),
  tf('q4', 'detail', 'Jonas köper något till sin syster.', False,
     '– Hon får ett presentkort nästa gång, tänker han.', 'サラが{何|なに}をほしいかわからないので、{今回|こんかい}は{何|なに}も{買|か}わず、{次|つぎ}はギフトカードにしようと{思|おも}っています。'),
  ch('q5', 'detail', 'Vad får Jonas gratis av Elin?', ['Tre doftprov', 'En parfymflaska', 'En mascara', 'Ett presentkort'],
     'Elin ger honom också tre doftprov, så att mamma kan testa andra dofter hemma.', 'お{母|かあ}さんが{家|いえ}でほかの{香|かお}りも{試|ため}せるように、エリンは{香水|こうすい}のサンプルを3つくれます。')])
conv = ('Ni pratar om parfym och smink: vad ni tycker om, var ni köper det och om det är en bra present.',
 ['Använder du parfym? Vilka dofter tycker du om?', 'Har du köpt parfym som present någon gång?',
  'Vad tycker du om dofter med citrus?', 'Är det vanligt att män och kvinnor använder parfym i Japan?'])
v4(132, 'pa-parfymeriet', 'På parfymeriet', '{化粧品店|けしょうひんてん}で',
   'Lär dig beskriva en doft, fråga om råd i en butik med parfym och smink och välja en present.',
   '{香|かお}りを{言葉|ことば}で{説明|せつめい}し、{香水|こうすい}や{化粧品|けしょうひん}の{店|みせ}でアドバイスを{求|もと}めて、プレゼントを{選|えら}べるようになります。',
   'B2', reading, conv, tags=['handel', 'hygien'])
