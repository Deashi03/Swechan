import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.barnlös.1', examples=[{'sv': 'Moster var barnlös men hade många syskonbarn.', 'ja': 'おばには{子|こ}どもがいませんでしたが、おいやめいがたくさんいました。'},
                             {'sv': 'Paret var barnlöst i många år innan de fick sitt första barn.', 'ja': 'その{夫婦|ふうふ}は、{初|はじ}めての{子|こ}どもが{生|う}まれるまで{何年|なんねん}も{子|こ}どもがいませんでした。'}])
fix('s.släktgren.1', usageNote={'sv': 'En släktgren är en del av släktträdet. Alla som kommer efter en person, som barn och barnbarn, kan finnas i flera släktgrenar.',
    'ja': '「släktgren」は{家系図|かけいず}の{一部|いちぶ}です。ある{人|ひと}の{子|こ}どもや{孫|まご}など、その{人|ひと}の{子孫|しそん}は、いくつもの{枝|えだ}に{分|わ}かれていることがあります。'},
    synonyms=[{'senseId': 's.efterkommande.1', 'relation': 'near'}])

reading = ('Saras släktträd', [
 'Sara går i nian och ska rita ett släktträd i skolan. Hon frågar sin mormor Ingrid om hjälp. Ingrid tar fram gamla foton och en bok med namn.',
 '– Skriv födelseår och dödsår vid varje person, säger Ingrid. Min mamma var född 1925. Hon var gift med min pappa i sextio år. Båda är avlidna nu.',
 'Saras egna föräldrar är skilda. Hennes pappa är omgift och har två små barn med sin nya fru. – Hur ska jag rita det? frågar Sara. – Rita en linje till varje fru, säger Ingrid. Barnen är dina halvsyskon.',
 'Ingrids syster Elsa var ogift och barnlös hela livet. Men hon reste mycket och skrev långa brev till alla i släkten. – Hon var den roligaste av oss, säger Ingrid.',
 'Till sist berättar Ingrid om en släktgren som Sara aldrig har hört talas om. På 1800-talet flyttade Ingrids farfars bror till Amerika. – Kanske har du kusiner där som du inte känner, säger hon.',
 ], [
  ch('q1', 'detail', 'Vad ska Sara skriva vid varje person?', ['Födelseår och dödsår', 'Adress och telefon', 'Yrke och lön', 'Ålder och favoritmat'],
     '– Skriv födelseår och dödsår vid varje person, säger Ingrid.', 'イングリッドは、{一人|ひとり}ひとりに{生|う}まれた{年|とし}と{亡|な}くなった{年|とし}を{書|か}くように{言|い}います。'),
  tf('q2', 'detail', 'Saras föräldrar är fortfarande gifta med varandra.', False,
     'Saras egna föräldrar är skilda.', 'サラの{両親|りょうしん}は{離婚|りこん}しています。'),
  ch('q3', 'usage', 'Vad betyder det att Saras pappa är ”omgift”?', ['Han har gift sig igen.', 'Han har aldrig varit gift.', 'Han har flyttat.', 'Han har inga barn.'],
     'Hennes pappa är omgift och har två små barn med sin nya fru.', 'サラのお{父|とう}さんは{再婚|さいこん}して、{新|あたら}しい{奥|おく}さんとの{間|あいだ}に{小|ちい}さな{子|こ}どもが{二人|ふたり}います。'),
  ch('q4', 'detail', 'Vad gjorde Ingrids syster Elsa?', ['Hon reste mycket och skrev brev.', 'Hon hade fem barn.', 'Hon flyttade till Amerika.', 'Hon var lärare i skolan.'],
     'Men hon reste mycket och skrev långa brev till alla i släkten.', 'エルサはたくさん{旅行|りょこう}をして、{親戚|しんせき}みんなに{長|なが}い{手紙|てがみ}を{書|か}きました。'),
  tf('q5', 'inference', 'Sara kan ha släktingar i Amerika.', True,
     '– Kanske har du kusiner där som du inte känner, säger hon.', 'イングリッドは、アメリカにサラの{知|し}らないいとこがいるかもしれないと{言|い}っています。'),
 ])
conv = ('Ni pratar om er släkt och om släktträd.',
 ['Hur många generationer bakåt känner du till i din släkt?', 'Har du släktingar som bor i ett annat land?', 'Hur ritar man ett släktträd när föräldrar är skilda eller omgifta?', 'Finns det en person i din släkt som du skulle vilja veta mer om?'])
v2(60, 'rita-ett-slakttrad', 'Rita ett släktträd', '{家系図|かけいず}を{描|か}く',
   'Lär dig berätta om din släkt: vem som är gift, skild eller omgift, när personer föddes och dog och var de bodde.',
   '{自分|じぶん}の{親戚|しんせき}について、{誰|だれ}が{結婚|けっこん}・{離婚|りこん}・{再婚|さいこん}しているか、いつ{生|う}まれていつ{亡|な}くなったか、どこに{住|す}んでいたかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'släkt'])
