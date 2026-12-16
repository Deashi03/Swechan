import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.smak.1', explanation={'sv': 'Smak är det som maten känns som i munnen. En smak kan vara söt, salt eller sur, mild eller stark.',
    'ja': '「smak」は、{食|た}べ{物|もの}を{口|くち}に{入|い}れたときに{感|かん}じる{味|あじ}です。{甘|あま}い、しょっぱい、すっぱい、{薄|うす}い、{濃|こ}いなどの{味|あじ}があります。'})
fix('s.delikatess.1', explanation={'sv': 'En delikatess är mat som man äter för att den är extra god, inte för att bli mätt. Det kan vara en ost, en fisk eller något sött som man inte äter varje dag. Något som en ort är känd för behöver inte vara en delikatess: en delikatess är särskilt god och ofta lite dyr.',
    'ja': '「delikatess」は、おなかをいっぱいにするためではなく、{特別|とくべつ}においしいから{食|た}べるものです。チーズや{魚|さかな}、{甘|あま}いものなど、{毎日|まいにち}は{食|た}べないものです。ある{土地|とち}の{名物|めいぶつ}が{必|かなら}ずしも「delikatess」とは{限|かぎ}りません。「delikatess」は{特|とく}においしくて、たいてい{少|すこ}し{高|たか}いものです。'})

reading = ('Att smaka på Öland', [
 'Maja och Omar tycker att man lär känna en plats genom maten. I juli åker de till Öland. Innan de åker läser de en reseguide om ön och gör en lista över vad de vill äta.',
 'Första dagen går de till turistbyrån. Där får de en broschyr med tips om gårdar och restauranger. – Prova den traditionella maten här, säger kvinnan på turistbyrån. Den är gjord av potatis och fläsk.',
 'På kvällen äter de den rätten på en liten restaurang. Omar tycker om smaken, men han blir mycket mätt.',
 'Nästa dag cyklar de till en gårdsbutik. Där säljer bonden grönsaker, ost och honung från gården. Det är säsong för jordgubbar, och de får smaka. – Så söta, säger Maja. Dagen efter går de till en saluhall. Där finns rökt fisk och andra delikatesser.',
 'De har picknick vid havet på kvällen. Det är varmt och fridfullt, och solen går ner bakom vattnet. – Jag vill laga sådan här mat hemma också, säger Omar.',
 ], [
  ch('q1', 'detail', 'Vad får de på turistbyrån?', ['En broschyr med tips', 'En karta över Kalmar', 'En kokbok', 'Ett smakprov på ost'],
     'Där får de en broschyr med tips om gårdar och restauranger.', '{農場|のうじょう}やレストランの{情報|じょうほう}がのったパンフレットをもらいます。'),
  ch('q2', 'detail', 'Vad säljer bonden i gårdsbutiken?', ['Grönsaker, ost och honung', 'Rökt fisk', 'Kläder', 'Böcker'],
     'Där säljer bonden grönsaker, ost och honung från gården.', '{農場|のうじょう}の{野菜|やさい}、チーズ、はちみつを{売|う}っています。'),
  ch('q3', 'usage', 'Var finns rökt fisk och andra delikatesser?', ['I en saluhall', 'På turistbyrån', 'I gårdsbutiken', 'På stranden'],
     'Där finns rökt fisk och andra delikatesser.', '{屋内|おくない}の{食品|しょくひん}マーケットで{売|う}っています。'),
  tf('q4', 'detail', 'Maja och Omar läser om Öland innan de åker.', True,
     'Innan de åker läser de en reseguide om ön och gör en lista över vad de vill äta.', '{出発前|しゅっぱつまえ}に、{島|しま}のガイドブックを{読|よ}みます。'),
  tf('q5', 'inference', 'Omar tycker inte om maten på Öland.', False,
     '– Jag vill laga sådan här mat hemma också, säger Omar.', '{家|いえ}でも{作|つく}りたいと{言|い}っているので、{気|き}に{入|い}っています。'),
 ])
conv = ('Ni pratar om mat som ni har smakat på resor.',
 ['Vilken lokal mat har du smakat på en resa?', 'Vilken traditionell rätt från din hemtrakt skulle du rekommendera till en turist?', 'Handlar du hellre i en saluhall, i en gårdsbutik eller i en vanlig affär?', 'Läser du en reseguide innan du reser, eller frågar du på plats?'])
v2(216, 'mat-och-turistinformation-pa-oland', 'Mat och turistinformation på Öland', 'エーランド{島|とう}の{食|た}べ{物|もの}と{観光案内|かんこうあんない}',
   'Lär dig fråga efter tips på resan, berätta om lokal mat som du har smakat och handla i gårdsbutiker och saluhallar.',
   '{旅先|たびさき}でおすすめを{聞|き}き、{味|あじ}わった{地元|じもと}の{食|た}べ{物|もの}について{話|はな}し、{農場|のうじょう}の{直売所|ちょくばいじょ}や{屋内|おくない}マーケットで{買|か}い{物|もの}ができるようになります。',
   'B1', reading, conv, tags=['fritid', 'resor', 'mat'],
   factSources=[('Kroppkakor (av potatis och fläsk) förknippas särskilt med Öland, Småland och Blekinge.', 'Nationalencyklopedin, uppslagsordet kroppkakor', 'aldrig')])
