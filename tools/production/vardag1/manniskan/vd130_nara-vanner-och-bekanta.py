import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.nära-vän.1', examples=[{'sv': 'Lisa är en nära vän som jag kan prata med om allt.', 'ja': 'リサは{何|なん}でも{話|はな}せる{親|した}しい{友人|ゆうじん}です。'}])
fix('s.ytligt-bekant.1', examples=[
    {'sv': 'Jag är bara ytligt bekant med grannen, men vi hälsar när vi ses.', 'ja': '{隣|となり}の{人|ひと}とはちょっとした{知|し}り{合|あ}いですが、{会|あ}えばあいさつします。'},
    {'sv': 'Jag är bara ytligt bekant med hennes man.', 'ja': '{彼女|かのじょ}のご{主人|しゅじん}とは、ちょっとした{知|し}り{合|あ}いにすぎません。'}],
    explanation={
    'sv': 'Att vara ytligt bekant med någon betyder att man vet vem personen är och kanske hälsar, men att man inte känner varandra på riktigt. Man vet till exempel vad grannen heter, men inte hur hen har det. Motsatsen är en nära vän eller att känna någon väl.',
    'ja': '「ytligt bekant」は、{相手|あいて}が{誰|だれ}かは{知|し}っていて、あいさつぐらいはするけれど、{本当|ほんとう}にはお{互|たが}いを{知|し}らない{関係|かんけい}のことです。たとえば、{隣|となり}の{人|ひと}の{名前|なまえ}は{知|し}っていても、どう{過|す}ごしているかは{知|し}らない、というような{関係|かんけい}です。{反対|はんたい}は「nära vän（{親|した}しい{友人|ゆうじん}）」や「känna någon väl（よく{知|し}っている）」です。'})
fix('s.gäng.1', defSv='En grupp vänner som brukar träffas och göra saker tillsammans.',
    defJa='よく{会|あ}っていっしょに{何|なに}かをする{友達|ともだち}のグループ。')
reading = ('Vänner och bekanta', [
 'Sara har många sorters vänner. Emma är hennes bästa vän, och de kallar varandra bästis. Hon har också en nära vän till, Lisa. Lisa är en barndomsvän som bor kvar i hemstaden, och de ringer varandra varje söndag.',
 'På jobbet har Sara många bekanta. De äter lunch tillsammans ibland, men de pratar inte om viktiga saker. Med några av dem är hon bara ytligt bekant: hon vet vad de heter, och de hälsar på varandra.',
 'När Sara var ung spelade hon handboll. Hennes lagkamrater blev hennes kamrater även utanför planen. Hela gänget, eller kompisgänget som de kallade sig, träffas fortfarande en gång om året. Hennes man Johan har också kvar sina vänner från gymnasiet.',
 'När Sara flyttade till Uppsala kände hon nästan ingen. Nu har hon många vänner där, och hon känner alla grannarna i huset.',
 'En gång bråkade Sara och Emma, men det varade bara en vecka. De har mycket gemensamt, och Sara tror att vänskapen håller hela livet. Aiko säger: – Emma är verkligen en vän för livet.'],
 [ch('q1', 'detail', 'Vem är Saras bästa vän?', ['Emma', 'Lisa', 'Aiko', 'Johan'],
     'Emma är hennes bästa vän, och de kallar varandra bästis.', 'サラの{親友|しんゆう}はエマです。'),
  ch('q2', 'detail', 'Hur ofta ringer Sara och Lisa varandra?', ['Varje söndag', 'Varje dag', 'En gång om året', 'Aldrig'],
     'Lisa är en barndomsvän som bor kvar i hemstaden, och de ringer varandra varje söndag.', '{二人|ふたり}は{毎週日曜日|まいしゅうにちようび}に{電話|でんわ}で{話|はな}します。'),
  ch('q3', 'usage', 'Sara är ”ytligt bekant” med några på jobbet. Vad betyder det?', ['Hon känner dem bara lite', 'Hon känner dem mycket väl', 'Hon tycker inte om dem', 'Hon har aldrig träffat dem'],
     'Med några av dem är hon bara ytligt bekant: hon vet vad de heter, och de hälsar på varandra.', '{名前|なまえ}を{知|し}っていてあいさつする{程度|ていど}の、ちょっとした{知|し}り{合|あ}いです。'),
  tf('q4', 'detail', 'Sara spelade fotboll när hon var ung.', False,
     'När Sara var ung spelade hon handboll.', 'サラは{若|わか}いころ、ハンドボールをしていました。'),
  tf('q5', 'inference', 'Sara har fått fler vänner sedan hon flyttade till Uppsala.', True,
     'Nu har hon många vänner där, och hon känner alla grannarna i huset.', '{引|ひ}っ{越|こ}したときはほとんど{誰|だれ}も{知|し}りませんでしたが、{今|いま}は{友達|ともだち}がたくさんいます。')])
conv = ('Ni pratar om vänner och bekanta.',
 ['Vem är din bästa vän? Hur träffades ni?', 'Har du en barndomsvän som du fortfarande träffar?', 'Har du ett kompisgäng? Vad brukar ni göra?', 'Hur hittar man nya vänner när man flyttar till en ny stad?'])
vd(130, 'nara-vanner-och-bekanta', 'Nära vänner och bekanta', '{親|した}しい{友人|ゆうじん}と{知|し}り{合|あ}い',
   'Lär dig beskriva olika sorters vänner och bekanta, från din bästa vän till dem du bara hälsar på, och berätta hur nära ni står varandra.',
   '{親友|しんゆう}から、あいさつするだけの{知|し}り{合|あ}いまで、いろいろな{友人|ゆうじん}や{知|し}り{合|あ}いについて{説明|せつめい}し、どのくらい{親|した}しいかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vänskap', 'vänner', 'bekanta'])
