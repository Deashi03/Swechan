import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Badrumskö på morgonen', [
 'Per och Eva bor i ett radhus med sina två barn, Sofia och Olle. De har bara ett badrum. Varje vardagsmorgon klockan sju blir det badrumskö, eftersom alla vill in samtidigt.',
 'Per går upp först. Han kommer ut nyduschad redan tio över sex och gör kaffe. Sedan går Eva in. Hon borstar tänderna, använder tandtråd och tar lite munskölj, för tandläkaren har sagt att hon ska göra det.',
 'Sofia är femton och vill fixa håret i minst tjugo minuter. Olle bankar på dörren. – Jag måste bara borsta tänderna! ropar han. – Skynda dig, Sofia!',
 'Olle vill aldrig kamma sig. Eva får jaga honom med en kam i hallen. – Du kan inte gå till skolan så där, säger hon. Men Olle springer ut till bussen med håret åt alla håll.',
 'På kvällen ska Eva på ett möte i stan. Hon vill åka hem efter jobbet och fräscha upp sig först. – Men om tåget sinkar mig får du äta med barnen utan mig, säger hon till Per i telefonen.',
 ], [
  ch('q1', 'detail', 'Varför blir det badrumskö hemma hos Per och Eva?', ['De har bara ett badrum.', 'Badrummet är trasigt.', 'De går upp för sent.', 'Per duschar länge.'],
     'De har bara ett badrum.', 'ペールとエヴァの{家|いえ}には{浴室|よくしつ}が{一|ひと}つしかないので、{順番待|じゅんばんま}ちになります。'),
  tf('q2', 'detail', 'Per är nyduschad innan de andra går upp.', True,
     'Han kommer ut nyduschad redan tio över sex och gör kaffe.', 'ペールは6{時|じ}10{分|ぷん}にはもうシャワーを{浴|あ}びて{出|で}てきます。'),
  ch('q3', 'detail', 'Vad gör Eva i badrummet?', ['Borstar tänderna och använder tandtråd och munskölj', 'Fixar håret i tjugo minuter', 'Duschar och gör kaffe', 'Kammar Olle'],
     'Hon borstar tänderna, använder tandtråd och tar lite munskölj, för tandläkaren har sagt att hon ska göra det.', 'エヴァは{歯|は}をみがき、デンタルフロスとマウスウォッシュを{使|つか}います。'),
  ch('q4', 'inference', 'Hur ser Olles hår ut när han går till bussen?', ['Det är inte kammat.', 'Det är kort.', 'Det är blött.', 'Det är fint och kammat.'],
     'Men Olle springer ut till bussen med håret åt alla håll.', 'オッレは{髪|かみ}をとかさずに、ぼさぼさの{髪|かみ}でバスに{走|はし}っていきます。'),
  tf('q5', 'usage', 'Eva tror att tåget kanske gör henne sen.', True,
     '– Men om tåget sinkar mig får du äta med barnen utan mig, säger hon till Per i telefonen.', 'エヴァは、{電車|でんしゃ}のせいで{遅|おく}れるかもしれないと{思|おも}っています。'),
 ])
conv = ('Ni pratar om hur ni gör er i ordning på morgonen.',
 ['Hur lång tid tar det för dig att göra dig i ordning på morgonen?', 'Har ni badrumskö hemma? Hur löser ni det?', 'Duschar du hellre på morgonen eller på kvällen?', 'Vad gör du för att fräscha upp dig innan du går ut på kvällen?'])
v3(234, 'gora-sig-i-ordning', 'Göra sig i ordning', '{身支度|みじたく}をする',
   'Lär dig berätta hur du gör dig i ordning på morgonen och säga till när du har bråttom.',
   '{朝|あさ}の{身支度|みじたく}の{仕方|しかた}を{話|はな}し、{急|いそ}いでいるときにそれを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'hygien', 'morgon'])
