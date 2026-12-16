import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Jonas och pengarna', [
 'Jonas har haft sitt första jobb i ett halvår. Han försörjer sig själv nu, och han vill vara ansvarsfull. Hans mamma försörjde tre barn ensam, så han vet hur viktiga pengar är.',
 'Varje månad på löning betalar Jonas sina räkningar. Han kollar alltid förfallodagen, och hyran och elen betalar han med autogiro.',
 'Jonas sätter undan 1 500 kronor till sin sparbuffert varje månad. Han är ganska sparsam och vill inte slösa. Men i slutet av månaden är han ändå ofta pank.',
 'Hans kompis Oskar har svårare att få det att gå ihop. Han köpte en dator och en soffa och betalar lite varje månad. När pengarna inte räckte, lånade han pengar på nätet med hög ränta.',
 'Nu är Oskar skuldsatt och har fått en betalningsanmärkning. Han kommer inte att få ett förstahandskontrakt på flera år. Jonas hjälper honom att göra en plan.',
 'När Jonas syster får en bebis köper han en begagnad pekbok på loppis. – Sparsam även med presenterna, säger systern och skrattar.'],
 [ch('q1', 'detail', 'Hur betalar Jonas hyran och elen?', ['Med autogiro', 'Med kontanter', 'Med ett lån', 'Hos banken varje vecka'],
     'Han kollar alltid förfallodagen, och hyran och elen betalar han med autogiro.', '{家賃|やちん}と{電気代|でんきだい}は{自動|じどう}{引|ひ}き{落|お}としで{払|はら}っています。'),
  ch('q2', 'usage', 'Vad är Jonas sparbuffert till för?', ['Att kunna betala om något oväntat händer', 'Att köpa en ny dator', 'Att betala hyran', 'Att låna ut till Oskar'],
     'Jonas sätter undan 1 500 kronor till sin sparbuffert varje månad.', '「sparbuffert」は、{思|おも}いがけないことが{起|お}きたときのために{貯|た}めておくお{金|かね}です。'),
  tf('q3', 'usage', 'Den som är pank har mycket pengar på kontot.', False,
     'Men i slutet av månaden är han ändå ofta pank.', '「pank」は、お{金|かね}がほとんどない{状態|じょうたい}です。'),
  ch('q4', 'detail', 'Varför blev Oskar skuldsatt?', ['Han lånade pengar på nätet med hög ränta', 'Han hade en för stor sparbuffert', 'Han betalade allt med autogiro', 'Han var för sparsam'],
     'När pengarna inte räckte, lånade han pengar på nätet med hög ränta.', 'お{金|かね}が{足|た}りなくなって、ネットで{高|たか}い{利息|りそく}のお{金|かね}を{借|か}りたからです。'),
  tf('q5', 'inference', 'Jonas är sparsam också när han köper presenter.', True,
     'När Jonas syster får en bebis köper han en begagnad pekbok på loppis.', '{赤|あか}ちゃんへのプレゼントも、フリーマーケットで{中古|ちゅうこ}の{絵本|えほん}を{買|か}いました。'),
 ])
conv = ('Ni pratar om pengar, räkningar och att spara.',
 ['Hur betalar du dina räkningar?', 'Har du en sparbuffert? Hur stor tycker du att den ska vara?',
  'Är du sparsam eller tycker du om att handla?', 'Vilka råd skulle du ge någon som har sitt första jobb?'])
v2(237, 'rakningar-och-sparbuffert', 'Ekonomiskt ansvar', 'お{金|かね}の{責任|せきにん}',
   'Lär dig prata om hur du betalar räkningar, sparar pengar och tar ansvar för din egen ekonomi.',
   '{請求書|せいきゅうしょ}の{払|はら}い{方|かた}やお{金|かね}の{貯|た}め{方|かた}、{自分|じぶん}のお{金|かね}に{責任|せきにん}を{持|も}つことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['ekonomi', 'vuxenliv', 'pengar'])
