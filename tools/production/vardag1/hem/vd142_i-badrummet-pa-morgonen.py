import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Två personer och ett badrum', [
 'Takeshi och Simon delar en lägenhet. De har bara ett badrum, och på morgonen vill båda vara där samtidigt.',
 'Simon är alltid först. Han duschar länge med sin duschtvål som luktar citron och tvättar håret med schampo och balsam. Sedan står han vid handfatet med sin rakhyvel i tio minuter.',
 'Takeshi står utanför och väntar. – Jag måste också borsta tänderna! ropar han. – Snart klar! svarar Simon.',
 'När Takeshi till slut kommer in är det fullt av saker runt handfatet. Där ligger två tandborstar, en hårborste, en kam och en deodorant. – Vems kam är det här? frågar Takeshi. – Min, säger Simon. Men hårborsten är din.',
 'På kvällen pratar de om problemet. De köper en liten hylla, så att var och en har en egen plats för sina saker. Och Simon lovar att duscha på kvällen i stället. Nu blir det inte lika mycket bråk om badrummet på morgonen.'],
 [ch('q1', 'detail', 'Vad gör Simon vid handfatet?', ['Han tar bort hår i ansiktet.', 'Han tvättar kläder.', 'Han borstar håret.', 'Han diskar.'],
     'Sedan står han vid handfatet med sin rakhyvel i tio minuter.', 'サイモンは{洗面台|せんめんだい}の{前|まえ}で10{分|ぷん}かみそりを{使|つか}います。'),
  ch('q2', 'usage', 'Vad använder man efter schampot, så att håret blir mjukt?', ['Balsam', 'Deodorant', 'Duschtvål', 'En kam'],
     'Han duschar länge med sin duschtvål som luktar citron och tvättar håret med schampo och balsam.', 'シャンプーのあとに{髪|かみ}をやわらかくするのは「balsam」（コンディショナー）です。'),
  tf('q3', 'detail', 'Kammen är Takeshis.', False,
     '– Min, säger Simon.', 'くしはサイモンのものです。ヘアブラシがタケシのものです。'),
  tf('q4', 'inference', 'Takeshi tycker att Simon är för länge i badrummet.', True,
     '– Jag måste också borsta tänderna! ropar han.', 'タケシは{外|そと}で{待|ま}っていて、「ぼくも{歯|は}をみがかなきゃ！」と{叫|さけ}んでいます。'),
  ch('q5', 'detail', 'Hur löser de problemet?', ['De köper en hylla, och Simon duschar på kvällen.', 'De bygger ett badrum till.', 'Takeshi flyttar.', 'De duschar båda på kvällen.'],
     'De köper en liten hylla, så att var och en har en egen plats för sina saker.', '{小|ちい}さな{棚|たな}を{買|か}って、それぞれ{自分|じぶん}の{物|もの}を{置|お}く{場所|ばしょ}を{作|つく}ります。サイモンは{夜|よる}にシャワーを{浴|あ}びることにします。')])
conv = ('Ni pratar om morgonen i badrummet och om saker som man använder varje dag.',
 ['Vad gör du först i badrummet på morgonen?', 'Duschar du hellre på morgonen eller på kvällen?',
  'Har du delat badrum med någon? Hur gick det?', 'Badar man på ett annat sätt i Japan än i Sverige? Hur?'])
vd(142, 'i-badrummet-pa-morgonen', 'I badrummet på morgonen', '{朝|あさ}のバスルームで',
   'Lär dig prata om saker du använder i badrummet och berätta vad du gör när du gör dig i ordning på morgonen.',
   'バスルームで{使|つか}う{物|もの}について{話|はな}し、{朝|あさ}の{身支度|みじたく}で{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hem', 'badrum', 'hygien'])
