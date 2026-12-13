import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Stegen och boken', [
 'Yuki bor i ett hus med trädgård. En lördag ringer grannen Lars på dörren. – Hej! Får jag låna din stege? Jag ska tvätta fönstren på övervåningen. – Visst, jag lånar ut den, säger Yuki. Men var rädd om den. Den är ny.',
 'Tre dagar senare har Lars fortfarande stegen. Nu behöver Yuki den själv. Hon skickar ett meddelande: ”Kan du ge tillbaka stegen i dag?” Lars kommer med den på en gång. – Förlåt! Jag har tagit hand om den. Den är som ny, säger han. Yuki är glad att hon fick tillbaka den.',
 'Som tack ger Lars henne en bok om trädgårdar. – Du får behålla den. Jag har redan läst den två gånger.',
 'Yuki tycker mycket om boken och vill läsa mer. På hennes jobb finns ett litet rum med böcker som alla får låna. Där letar hon efter nästa bok av samma författare. – Tyvärr, den är utlånad, säger hennes kollega Ida. Men den kommer tillbaka om två veckor.',
 'Till slut får Yuki boken. På en lapp i boken står det: ”Återlämna boken senast den 20 maj.” Hon lämnar tillbaka den i tid, för hon vet hur det känns att vänta.'],
 [ch('q1', 'detail', 'Varför vill Lars låna stegen?', ['Han ska tvätta fönster.', 'Han ska plocka äpplen.', 'Han ska byta en lampa.', 'Han ska måla taket.'],
     'Jag ska tvätta fönstren på övervåningen.', 'ラーシュは2{階|かい}の{窓|まど}を{洗|あら}うためにはしごを{借|か}りたいのです。'),
  tf('q2', 'detail', 'Stegen var skadad när Lars kom tillbaka med den.', False,
     'Den är som ny, säger han.', 'ラーシュははしごを{大事|だいじ}に{使|つか}ったので、{新品|しんぴん}のようです。'),
  ch('q3', 'usage', 'Lars säger: ”Du får behålla den.” Vad betyder det?', ['Yuki behöver inte ge tillbaka boken.', 'Yuki ska lämna boken till Ida.', 'Yuki får låna boken i två veckor.', 'Yuki ska vara rädd om stegen.'],
     '– Du får behålla den.', '「behålla」は{返|かえ}さずに{持|も}っておくことです。{本|ほん}はユキへのお{礼|れい}です。'),
  ch('q4', 'detail', 'Varför kan Yuki inte låna nästa bok på jobbet direkt?', ['Någon annan har lånat den.', 'Rummet är stängt.', 'Ida vill inte låna ut den.', 'Boken har gått sönder.'],
     '– Tyvärr, den är utlånad, säger hennes kollega Ida.', '{本|ほん}は{貸|か}し{出|だ}し{中|ちゅう}で、ほかの{人|ひと}が{借|か}りています。'),
  tf('q5', 'inference', 'Yuki vill inte att andra ska behöva vänta på boken.', True,
     'Hon lämnar tillbaka den i tid, för hon vet hur det känns att vänta.', 'ユキは{待|ま}つ{気持|きも}ちを{知|し}っているので、{期限|きげん}までに{返|かえ}します。')])
conv = ('Ni pratar om att låna och låna ut saker: av grannar, av vänner, på jobbet och på biblioteket.',
 ['Vad brukar du låna av andra? Vad lånar du ut?', 'Har du någon gång inte fått tillbaka något som du lånade ut?',
  'Vad gör du om du har gjort något sönder som du har lånat?', 'Hur ofta går du till biblioteket? Vad lånar du där?'])
vd(137, 'lana-och-lana-ut-saker', 'Låna och låna ut saker', '{物|もの}を{借|か}りる・{貸|か}す',
   'Lär dig be att få låna något, låna ut dina saker och säga när något ska lämnas tillbaka.',
   '{物|もの}を{借|か}りたいと{頼|たの}んだり、{自分|じぶん}の{物|もの}を{貸|か}したり、いつ{返|かえ}すかを{伝|つた}えたりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'grannar', 'saker'])
