import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Där vägar möts', [
 'Varje bilresa börjar och slutar någonstans, ofta på en uppfart, den korta vägen från gatan fram till ett hus eller ett garage. Många uppfarter har marksten, stenar av betong som ligger tätt intill varandra på ett lager av sand och makadam. Fördelen är att man kan ta upp stenarna och lägga tillbaka dem när något under ska lagas.',
 'Ute på gatorna möts vägarna i korsningar. Där måste trafiken styras, annars blir det olyckor. Vid ett trafikljus eller en stoppskylt finns en stopplinje, en bred vit linje över körfältet där man ska stanna. Före större korsningar finns ofta ett svängfält, ett extra körfält för den som ska svänga. Då kan de andra bilarna köra rakt fram utan att vänta. Pilar på vägen visar körriktningen i varje körfält.',
 'Mitt i en korsning eller på en bred gata ligger ofta en trafikö, en liten upphöjd yta som skiljer körfälten åt. Den gör det också lättare för gående att korsa gatan, eftersom man bara behöver gå över ett körfält i taget.',
 'På motorvägar finns inga vanliga korsningar. Alla korsningar är planskilda, vilket betyder att den ena vägen går över eller under den andra, med en bro eller en tunnel. En sådan plats kallas en trafikplats. Där kan man köra av och på motorvägen utan att stanna. På påfarten ska man öka farten, så att man kan köra in bland bilarna på motorvägen.',
 'När två körfält blir ett, till exempel vid ett vägarbete, gäller blixtlåsprincipen. Man kör fram till slutet av det körfält som tar slut, och sedan turas bilarna om att köra in, en från varje körfält. Många tycker att det känns fult att köra förbi kön, men på det sättet blir kön kortare och trafiken flyter jämnare.'],
 [ch('q1', 'detail', 'Varför är marksten praktiskt på en uppfart?', ['Man kan ta upp stenarna och lägga tillbaka dem', 'Det behövs ingen sand under', 'Den är alltid billigare än asfalt', 'Den visar körriktningen'],
     'Fördelen är att man kan ta upp stenarna och lägga tillbaka dem när något under ska lagas.', '{敷石|しきいし}は、{下|した}を{直|なお}すときに{取|と}り{外|はず}して、また{戻|もど}すことができます。'),
  ch('q2', 'usage', 'Var ska man stanna vid en stoppskylt?', ['Vid stopplinjen', 'På trafikön', 'I svängfältet', 'På påfarten'],
     'Vid ett trafikljus eller en stoppskylt finns en stopplinje, en bred vit linje över körfältet där man ska stanna.', '{停止線|ていしせん}は、{止|と}まらなければならない{場所|ばしょ}を{示|しめ}す{白|しろ}い{線|せん}です。'),
  tf('q3', 'inference', 'En trafikö gör det lättare att gå över en bred gata.', True,
     'Den gör det också lättare för gående att korsa gatan, eftersom man bara behöver gå över ett körfält i taget.', '{交通島|こうつうとう}があれば、{一度|いちど}に{一|ひと}つの{車線|しゃせん}だけを{渡|わた}ればよいので、{歩行者|ほこうしゃ}にとって{楽|らく}になります。'),
  ch('q4', 'inference', 'Varför behöver man inte stanna vid en trafikplats?', ['Vägarna möts på olika höjd', 'Det finns ett trafikljus där', 'Alla bilar kör långsamt', 'Det finns en stopplinje där'],
     'Alla korsningar är planskilda, vilket betyder att den ena vägen går över eller under den andra, med en bro eller en tunnel.', 'インターチェンジは{立体交差|りったいこうさ}なので、{道路|どうろ}が{違|ちが}う{高|たか}さで{交|まじ}わり、{止|と}まる{必要|ひつよう}がありません。'),
  tf('q5', 'detail', 'Enligt blixtlåsprincipen ska man byta körfält så tidigt som möjligt.', False,
     'Man kör fram till slutet av det körfält som tar slut, och sedan turas bilarna om att köra in, en från varje körfält.', 'ファスナー{合流|ごうりゅう}では、なくなる{車線|しゃせん}の{終|お}わりまで{進|すす}んでから、{交互|こうご}に{合流|ごうりゅう}します。')])
conv = ('Ni pratar om trafik och om att köra bil i olika länder.',
 ['Har du kört bil i Sverige? Vad var annorlunda jämfört med Japan?', 'Vad tycker du om blixtlåsprincipen? Följer folk den där du bor?',
  'Vilken sorts korsning tycker du är svårast att köra i?', 'Hur kan man göra korsningar säkrare för gående och cyklister?'])
fd(345, 'korsningar-och-trafikplatser', 'Korsningar och trafikplatser', '{交差点|こうさてん}とインターチェンジ',
   'Lär dig förklara hur trafiken styrs där vägar möts, från en vanlig korsning till en trafikplats vid motorvägen.',
   '{普通|ふつう}の{交差点|こうさてん}から{高速道路|こうそくどうろ}のインターチェンジまで、{道路|どうろ}が{交|まじ}わる{場所|ばしょ}で{交通|こうつう}がどう{整理|せいり}されているかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['väg', 'trafik'])
