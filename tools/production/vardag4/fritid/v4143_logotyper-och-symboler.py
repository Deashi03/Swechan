import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('En ny logotyp till föreningen', [
 'Kenjis förening i Uppsala, som lagar japansk mat tillsammans, vill ha en ny logotyp. Den gamla är en bild av en skål med ris och många små detaljer, men den syns dåligt när den är liten. Kenji frågar sin vän Sara, som är grafisk formgivare.',
 'Sara säger att föreningen är beställaren. – Ni bestämmer, men jag kommer med förslag, säger hon. Först tittar de på olika symboler: piktogram på stationen, ikoner i mobilen och gamla emblem på kläder. Sara tar också foton av skyltar i staden. Hennes gamla kamera har en ljusmätare, så hon ser direkt om det finns tillräckligt med ljus.',
 'Sara visar också en vapensköld från en svensk stad och ett monogram på en servett. – De gamla japanska märkena för släkter fungerar på samma sätt. De är enkla och lätta att känna igen, säger Kenji.',
 'Sara designar tre förslag. Hon vill att designen ska vara enkel. Hon förenklar skålen till en cirkel och två streck. Den stiliserade skålen är igenkännbar även som en liten ikon. Kenji tycker om att logotypen är så minimalistisk.',
 'På mötet röstar föreningen för den nya, enkla logotypen. – Den känns tidlös. Den kan vi ha i många år, säger ordföranden.',
 ],
 [
  ch('q1', 'detail', 'Varför vill föreningen ha en ny logotyp?', ['Den gamla syns dåligt när den är liten', 'Föreningen har bytt namn', 'Den gamla är för dyr', 'Sara tycker inte om den'],
     'Den gamla är en bild av en skål med ris och många små detaljer, men den syns dåligt när den är liten.', '{古|ふる}いロゴは、{小|ちい}さくするとよく{見|み}えないからです。', correct=3),
  ch('q2', 'detail', 'Vem är beställaren?', ['Föreningen', 'Sara', 'Staden', 'Ordföranden ensam'],
     'Sara säger att föreningen är beställaren.', '{発注者|はっちゅうしゃ}は{会|かい}です。', correct=1),
  ch('q3', 'usage', 'Vad gör Sara med skålen i logotypen?', ['Hon förenklar den till en cirkel och två streck', 'Hon tar bort den', 'Hon ritar fler detaljer', 'Hon byter den mot en fågel'],
     'Hon förenklar skålen till en cirkel och två streck.', 'お{椀|わん}を{円|えん}と{二本|にほん}の{線|せん}に{簡単|かんたん}にしました。', correct=1),
  tf('q4', 'detail', 'Kenji tycker att den nya logotypen är för enkel.', False,
     'Kenji tycker om att logotypen är så minimalistisk.', 'ケンジは、ロゴがとてもシンプルなところが{気|き}に{入|い}っています。'),
  tf('q5', 'inference', 'Föreningen tror att den nya logotypen kan användas länge.', True,
     'Den kan vi ha i många år, säger ordföranden.', '{会長|かいちょう}は、{何年|なんねん}も{使|つか}えると{言|い}っています。'),
 ])
conv = ('Ni pratar om logotyper och symboler som ni ser varje dag.',
 ['Vilken logotyp känner du igen direkt?', 'Vilka piktogram ser du på din station eller i din stad?', 'Har din familj eller din stad en egen symbol?', 'Vad gör en logotyp tidlös, tycker du?'])
v4(143, 'logotyper-och-symboler', 'Logotyper och symboler', 'ロゴとシンボル',
   'Du lär dig att beskriva märken och symboler som du ser i vardagen och att förstå hur en grafisk formgivare arbetar fram en logotyp tillsammans med den som beställer den – från en bild med många detaljer till en enkel form som man känner igen direkt.',
   '{日常|にちじょう}で{目|め}にするマークやシンボルを{説明|せつめい}できるようになります。また、グラフィックデザイナーが{発注者|はっちゅうしゃ}と{一緒|いっしょ}にロゴを{作|つく}り{上|あ}げる{過程|かてい}、つまり{細|こま}かい{絵|え}から、すぐそれとわかるシンプルな{形|かたち}にするまでの{流|なが}れを{理解|りかい}します。',
   'B1', reading, conv, tags=['design', 'konst', 'kultur'], factSources=[('Piktogrammen för sporterna vid de olympiska spelen i Tokyo 1964 blev kända över hela världen och förebild för senare spel.', 'Internationella olympiska kommittén (IOK), om piktogrammens historia', 'aldrig')])
