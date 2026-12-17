import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ska bussen till byn försvinna?', [
 'I en liten by utanför stan har många varit oroliga i flera veckor. Regionen vill dra in busslinje 12, som går till stan fem gånger om dagen. På tisdagen kommer en person från regionen till ett möte i skolan.',
 '– Vi gör om hela linjenätet, förklarar hon. Biljettintäkterna från linje 12 är små, och resten betalas med skatt. Nästa år blir det också en ny upphandling, och då kanske ett annat trafikföretag kör bussarna.',
 'Många på mötet är arga. Karin, som är 80 år, säger att bussen är viktig för henne. – Det är en låggolvsbuss, så jag kommer på fast jag har svårt att gå. Hon har ett biståndsbeslut om hjälp med städning en gång i veckan, och personalen från hemtjänsten kommer också med bussen.',
 'Jonas är 19 år. Han tar bussen in till stan när han ska på konsert eller träffa vänner. – Utan bussen vill inga unga bo kvar här, säger han.',
 'Personen från regionen lyssnar. – Den som inte kan åka buss till vården kan ha rätt till sjukresa, säger hon. Men vi ska tänka på det som ni har sagt. Ett beslut kommer i vår.'],
 [ch('q1', 'detail', 'Vad vill regionen göra med busslinje 12?', ['Dra in den', 'Köra den oftare', 'Byta till låggolvsbussar', 'Göra den gratis'],
     'Regionen vill dra in busslinje 12, som går till stan fem gånger om dagen.', 'レギオンは12{番|ばん}のバス{路線|ろせん}を{廃止|はいし}しようとしています。'),
  tf('q2', 'detail', 'Biljetterna betalar hela kostnaden för linje 12.', False,
     'Biljettintäkterna från linje 12 är små, och resten betalas med skatt.', '12{番|ばん}の{運賃収入|うんちんしゅうにゅう}は{少|すく}なく、{残|のこ}りは{税金|ぜいきん}でまかなわれています。'),
  ch('q3', 'usage', 'Vad kan hända efter en ny upphandling?', ['Ett annat trafikföretag kan köra bussarna.', 'Biljetterna blir gratis.', 'Karin får ett nytt biståndsbeslut.', 'Skolan stänger.'],
     'Nästa år blir det också en ny upphandling, och då kanske ett annat trafikföretag kör bussarna.', '{新|あたら}しい{入札|にゅうさつ}のあと、{別|べつ}の{運行会社|うんこうがいしゃ}がバスを{走|はし}らせるかもしれません。'),
  tf('q4', 'inference', 'Karin skulle få svårt att ta sig in i en buss med trappsteg.', True,
     '– Det är en låggolvsbuss, så jag kommer på fast jag har svårt att gå.', 'カリンは{歩|ある}くのが{難|むずか}しいので、{段差|だんさ}のないノンステップバスでないと{乗|の}るのが{難|むずか}しいとわかります。'),
  ch('q5', 'detail', 'Varför tar Jonas bussen till stan?', ['För att gå på konsert eller träffa vänner', 'För att åka till vården', 'För att städa hos Karin', 'För att gå till skolan'],
     'Han tar bussen in till stan när han ska på konsert eller träffa vänner.', 'ヨナスは、コンサートに{行|い}くときや{友|とも}だちに{会|あ}うときにバスで{町|まち}へ{行|い}きます。')])
conv = ('Du pratar med en granne om bussar och tåg där ni bor.',
 ['Hur ofta åker du buss eller tåg? Vart brukar du åka?', 'Vad skulle hända om din busslinje drogs in?',
  'Vem tycker du ska betala för kollektivtrafiken: resenärerna eller alla genom skatt?', 'Hur är kollektivtrafiken på landet i Japan jämfört med i Sverige?'])
v4(106, 'kollektivtrafikens-ansvar', 'Kollektivtrafikens ansvar', '{公共交通|こうきょうこうつう}の{責任|せきにん}',
   'Lär dig förstå och diskutera hur bussar och tåg ordnas och betalas, och vad det betyder för människor när en linje försvinner.',
   'バスや{電車|でんしゃ}がどのように{運営|うんえい}され、お{金|かね}がどう{払|はら}われているか、{路線|ろせん}がなくなると{人々|ひとびと}にどんな{影響|えいきょう}があるかを{理解|りかい}し、{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['samhälle', 'kollektivtrafik'])
