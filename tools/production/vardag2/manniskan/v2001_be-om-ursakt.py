import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.göra-bort-sig.1', examples=[{'sv': 'Han gjorde bort sig när han sa fel namn på sin nya chef.', 'ja': '{彼|かれ}は{新|あたら}しい{上司|じょうし}の{名前|なまえ}を{間違|まちが}えて、{恥|はじ}をかきました。'}])

reading = ('Ett samtal i köket', [
 'Sara och Johan har en son, Nils. De är en vanlig kärnfamilj: mamma, pappa och ett barn. Nils är enda barn, och ibland tycker han att det är tråkigt.',
 'En kväll blir Nils arg på sin pappa. Johan har sagt till Nils kompisar att Nils fortfarande är rädd för mörkret. Nils går till sitt rum och stänger dörren hårt.',
 'Johan knackar på dörren och säger förlåt, men han tittar på telefonen samtidigt. – Det låter halvhjärtat, säger Nils. Johan förstår att han har gjort bort sig. Han sätter sig på sängen och lägger bort telefonen.',
 '– Jag erkänner att det var dumt sagt. Det var inte meningen att göra dig ledsen. Jag trodde att dina kompisar redan visste det, men jag hade fel. Jag lovar bättring.',
 'Senare berättar Johan för Sara att han misstog sig om kompisarna. – När jag växte upp sa mina föräldrar nästan aldrig förlåt, säger han. Jag vill göra det på ett annat sätt med Nils.',
 ], [
  ch('q1', 'detail', 'Hur många barn har Sara och Johan?', ['Ett', 'Två', 'Tre', 'Inga'],
     'Nils är enda barn, och ibland tycker han att det är tråkigt.', 'ニルスはひとりっ{子|こ}です。{子|こ}どもは{一人|ひとり}だけです。'),
  tf('q2', 'detail', 'Johan säger förlåt första gången utan att titta på telefonen.', False,
     'Johan knackar på dörren och säger förlåt, men han tittar på telefonen samtidigt.', 'ヨハンは{最初|さいしょ}、{電話|でんわ}を{見|み}ながら{謝|あやま}りました。'),
  ch('q3', 'usage', 'Varför säger Nils att ursäkten låter halvhjärtad?', ['Johan menar den inte riktigt.', 'Johan säger den för högt.', 'Johan säger den på engelska.', 'Johan säger den många gånger.'],
     'Johan knackar på dörren och säger förlåt, men han tittar på telefonen samtidigt.', '{電話|でんわ}を{見|み}ながら{謝|あやま}るので、{本気|ほんき}で{謝|あやま}っているように{聞|き}こえません。'),
  ch('q4', 'inference', 'Vad trodde Johan om Nils kompisar?', ['Att de redan visste att han är rädd för mörkret.', 'Att de inte tyckte om Nils.', 'Att de skulle komma på besök.', 'Att de också var rädda för mörkret.'],
     'Jag trodde att dina kompisar redan visste det, men jag hade fel.', 'ヨハンは、{友|とも}だちがもうニルスが{暗|くら}いところを{怖|こわ}がることを{知|し}っていると{思|おも}い{込|こ}んでいました。'),
  tf('q5', 'inference', 'Johan vill vara en annan sorts förälder än sina egna föräldrar.', True,
     'Jag vill göra det på ett annat sätt med Nils.', 'ヨハンの{両親|りょうしん}はあまり{謝|あやま}りませんでしたが、ヨハンはニルスには{違|ちが}うやり{方|かた}をしたいと{思|おも}っています。'),
 ])
conv = ('Ni pratar om att be om ursäkt i familjen och med vänner.',
 ['När sa du förlåt senast? Vad hade hänt?', 'Hur ber man om ursäkt i Japan? Finns det skillnader mot Sverige?', 'Vad gör en ursäkt halvhjärtad, tycker du?', 'Ber föräldrar om ursäkt till sina barn där du växte upp?'])
v2(1, 'be-om-ursakt', 'Be om ursäkt', '{謝|あやま}る',
   'Lär dig säga förlåt på riktigt, erkänna ett fel och lova att göra bättre, och berätta lite om din familj.',
   '{心|こころ}から{謝|あやま}り、{間違|まちが}いを{認|みと}めて、これからは{改|あらた}めると{約束|やくそく}する{言|い}い{方|かた}を{学|まな}び、{自分|じぶん}の{家族|かぞく}について{少|すこ}し{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'relationer', 'familj'])
