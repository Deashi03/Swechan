import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kraftvärmeverk.1', defSv='Ett kraftverk som gör både el och varmt vatten som värmer husen i en stad, så att man utnyttjar mer av energin.',
 defJa='{電気|でんき}と、{町|まち}の{家|いえ}を{温|あたた}めるお{湯|ゆ}の{両方|りょうほう}をつくり、エネルギーをむだなく{使|つか}う{発電所|はつでんしょ}。',
 explanation={'sv': 'I många kraftverk blir en stor del av energin spillvärme. Ett kraftvärmeverk utnyttjar den värmen: varmt vatten går i rör till husen i staden och värmer dem. Därför är verkningsgraden mycket högre. Kraftvärmeverk är vanliga i svenska städer och eldar ofta sopor eller rester från skogen.',
  'ja': '{多|おお}くの{発電所|はつでんしょ}では、エネルギーの{大部分|だいぶぶん}が{廃熱|はいねつ}になります。{熱電併給|ねつでんへいきゅう}プラントはその{熱|ねつ}を{利用|りよう}し、お{湯|ゆ}を{管|かん}で{町|まち}の{家々|いえいえ}に{送|おく}って{温|あたた}めます。そのため、{効率|こうりつ}がずっと{高|たか}くなります。スウェーデンの{町|まち}によくあり、ごみや{森林|しんりん}の{残|のこ}りを{燃|も}やしていることが{多|おお}いです。'})
fix('s.energisystem.1', defSv='Alla delar som tillsammans ger ett land energi: kraftverk, ledningar för el, bränslen och de som använder energin.',
 defJa='{発電所|はつでんしょ}、{送電線|そうでんせん}、{燃料|ねんりょう}、そしてエネルギーを{使|つか}う{人|ひと}など、{国|くに}にエネルギーを{供給|きょうきゅう}するすべての{部分|ぶぶん}を{合|あ}わせたもの。')
fix('s.fossilfri.1', defSv='Som inte använder kol, olja eller naturgas.',
 defJa='{石炭|せきたん}、{石油|せきゆ}、{天然|てんねん}ガスを{使|つか}わない。',
 explanation={'sv': 'Fossilfri betyder utan kol, olja och naturgas. Fossilfri energi kan komma från vatten, vind, sol eller kärnkraft. Ordet förnybar betyder något annat: kärnkraft är fossilfri men inte förnybar.',
  'ja': '「fossilfri」は、{石炭|せきたん}、{石油|せきゆ}、{天然|てんねん}ガスを{使|つか}わないという{意味|いみ}です。{水|みず}、{風|かぜ}、{太陽|たいよう}、{原子力|げんしりょく}からのエネルギーがそうです。「förnybar（{再生可能|さいせいかのう}な）」は{別|べつ}の{意味|いみ}で、{原子力|げんしりょく}は{化石燃料|かせきねんりょう}を{使|つか}いませんが、{再生可能|さいせいかのう}ではありません。'})
fix('s.livscykel.2', defSv='Alla steg i en varas liv, från råvaran till dess att den slängs eller blir nytt material.')
reading = ('Energi och miljö', [
 'Ett lands energisystem består av allt som ger energi till människor, hem och företag: kraftverk, ledningar, bränslen och de som använder energin. All energi har någon form av miljöpåverkan. Frågan är hur stor den är och var den syns.',
 'Elmixen visar hur stor del av elen som kommer från olika energikällor. I Sverige består elmixen mest av vattenkraft, kärnkraft och vindkraft, och nästan all el är fossilfri. I många andra länder kommer en stor del av elen från kol och gas, som ger stora utsläpp av koldioxid.',
 'Fossilfri el kan ändå påverka naturen. En damm i en älv eller en vindpark med nya vägar i skogen är ingrepp i naturen, och de kan göra att djur och växter försvinner. När man ska bygga ett nytt kraftverk måste man därför jämföra fördelarna med det som går förlorat.',
 'För att förstå hela miljöpåverkan tittar man på ett kraftverks eller en varas livscykel, alltså alla steg från råvaran till dess att den inte används längre. Ett vindkraftverk ger inga utsläpp när det snurrar, men det har gett utsläpp när stålet och betongen tillverkades. Det är också viktigt om man kan återvinna delarna när verket är för gammalt.',
 'Ett annat sätt att minska miljöpåverkan är att utnyttja energin bättre. I ett vanligt kraftverk blir mycket av energin värme som går förlorad. I ett kraftvärmeverk tar man vara på den värmen och skickar varmt vatten i rör till husen i staden. Det är vanligt i svenska städer.'],
 [ch('q1', 'detail', 'Vad visar elmixen?', ['Hur stor del av elen som kommer från olika energikällor', 'Hur mycket el ett hus använder', 'Vad elen kostar', 'Var kraftverken ligger'],
     'Elmixen visar hur stor del av elen som kommer från olika energikällor.', '{電源構成|でんげんこうせい}は、{電気|でんき}のどれだけがどのエネルギー{源|げん}から{来|き}ているかを{示|しめ}します。'),
  tf('q2', 'detail', 'Nästan all el i Sverige är fossilfri.', True,
     'I Sverige består elmixen mest av vattenkraft, kärnkraft och vindkraft, och nästan all el är fossilfri.', 'スウェーデンの{電気|でんき}は、ほとんどすべて{化石燃料|かせきねんりょう}を{使|つか}わずに{作|つく}られています。'),
  ch('q3', 'usage', 'Vilket ord passar? En ny väg genom skogen är ett stort … i naturen.', ['ingrepp', 'energisystem', 'kraftvärmeverk', 'elmix'],
     'En damm i en älv eller en vindpark med nya vägar i skogen är ingrepp i naturen, och de kan göra att djur och växter försvinner.', '「ingrepp i naturen」は、{人|ひと}が{自然|しぜん}に{手|て}を{加|くわ}えて{変|か}えることです。'),
  tf('q4', 'inference', 'Ett vindkraftverk har ingen miljöpåverkan alls.', False,
     'Ett vindkraftverk ger inga utsläpp när det snurrar, men det har gett utsläpp när stålet och betongen tillverkades.', '{風力発電機|ふうりょくはつでんき}は{回|まわ}っているときは{排出|はいしゅつ}しませんが、{鋼鉄|こうてつ}やコンクリートを{作|つく}るときに{排出|はいしゅつ}があります。'),
  ch('q5', 'inference', 'Varför utnyttjar ett kraftvärmeverk energin bättre än ett vanligt kraftverk?', ['Det tar vara på värmen och värmer husen med den', 'Det använder bara vind', 'Det har ingen livscykel', 'Det släpper ut mer värme i luften'],
     'I ett kraftvärmeverk tar man vara på den värmen och skickar varmt vatten i rör till husen i staden.', '{熱電併給|ねつでんへいきゅう}プラントでは{廃熱|はいねつ}を{利用|りよう}し、お{湯|ゆ}を{町|まち}の{家|いえ}に{送|おく}ります。')])
conv = ('Ni pratar om energi och miljö i Sverige och i Japan.',
 ['Vet du hur elmixen ser ut i Japan?', 'Vilken energikälla tycker du att man borde bygga mer av? Varför?',
  'Vad gör du själv för att minska din miljöpåverkan?', 'Är det viktigare att skydda naturen eller att få billig el?'])
fd(114, 'energisystemets-miljopaverkan', 'Energisystemets miljöpåverkan', 'エネルギーシステムの{環境|かんきょう}への{影響|えいきょう}',
   'Lär dig jämföra hur olika sätt att göra el och värme påverkar miljön, och förklara varför man behöver se på hela livscykeln.',
   '{電気|でんき}や{熱|ねつ}のさまざまなつくり{方|かた}が{環境|かんきょう}にどう{影響|えいきょう}するかを{比|くら}べ、なぜライフサイクル{全体|ぜんたい}を{見|み}る{必要|ひつよう}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'miljö'])
