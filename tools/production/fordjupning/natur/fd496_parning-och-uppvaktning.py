import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att vinna en partner och försvara ett revir', [
 'Många djur har ett revir, ett område som de försvarar mot andra av samma art. I reviret finns mat och en plats för ungarna. Om en inkräktare kommer in, försöker ägaren först att se hotfull ut. Fåglar sjunger högt, och däggdjur visar tänderna. Oftast räcker det för att jaga bort den andra, och då slipper båda att bli skadade.',
 'På våren börjar parningstiden. Hanarna hos många arter måste visa upp sig för honorna. Ett känt exempel i Sverige är orren. Tidigt på morgnarna i april samlas hanarna på en spelplats, ofta på en myr eller på isen på en sjö. Där blåser de upp sig, sprider ut de vita fjädrarna under stjärten och låter med bubblande läten. Honorna kommer och tittar och väljer den hane som de tycker bäst om.',
 'Parningsleken ser olika ut hos olika arter. Tranorna dansar, hoppar och slår med vingarna, och kronhjortarna brölar högt på hösten för att visa hur starka de är. Ibland slåss två hanar, men det är ovanligt att någon dör.',
 'Hos de flesta däggdjur stannar hanen inte kvar när de har parat sig. Men många fåglar och några däggdjur är monogama och lever med samma partner i många år. Svanar och tranor är kända exempel. Båda föräldrarna hjälper då till att ta hand om ungarna.',
 'Andra djur lever i en flock. Hos vargen är flocken oftast en familj: ett par som får ungar, och ungarna från de senaste åren. Bara paret parar sig, och resten av flocken hjälper till att jaga och vakta reviret.'],
 [ch('q1', 'detail', 'Vad gör ägaren av ett revir först när en inkräktare kommer?', ['Den försöker se hotfull ut', 'Den slåss direkt', 'Den flyttar till ett nytt revir', 'Den visar upp sig för honorna'],
     'Om en inkräktare kommer in, försöker ägaren först att se hotfull ut.', '{侵入者|しんにゅうしゃ}が{来|く}ると、なわばりの{持|も}ち{主|ぬし}はまず{威嚇|いかく}するような{態度|たいど}をとります。'),
  ch('q2', 'usage', 'Var samlas orrarna på våren?', ['På en spelplats', 'I en flock i skogen', 'I sitt revir', 'Vid havet'],
     'Tidigt på morgnarna i april samlas hanarna på en spelplats, ofta på en myr eller på isen på en sjö.', '4{月|がつ}の{早朝|そうちょう}、オスは{湿原|しつげん}や{凍|こお}った{湖|みずうみ}の{上|うえ}の{求愛|きゅうあい}の{場|ば}に{集|あつ}まります。'),
  tf('q3', 'detail', 'Honorna hos orren väljer vilken hane de vill ha.', True,
     'Honorna kommer och tittar och väljer den hane som de tycker bäst om.', 'メスはやって{来|き}て{見|み}て、いちばん{気|き}に{入|い}ったオスを{選|えら}びます。'),
  ch('q4', 'inference', 'Varför brölar kronhjortarna?', ['För att visa hur starka de är', 'För att jaga bort vargar', 'För att hitta sin flock', 'För att varna för fara'],
     'Tranorna dansar, hoppar och slår med vingarna, och kronhjortarna brölar högt på hösten för att visa hur starka de är.', 'アカシカは、{自分|じぶん}の{強|つよ}さを{見|み}せるために{秋|あき}に{大声|おおごえ}で{鳴|な}きます。'),
  tf('q5', 'detail', 'I en vargflock parar sig alla vargar.', False,
     'Bara paret parar sig, och resten av flocken hjälper till att jaga och vakta reviret.', '{群|む}れの{中|なか}で{繁殖|はんしょく}するのは1{組|くみ}のつがいだけで、ほかのオオカミは{狩|か}りやなわばりの{見張|みは}りを{手伝|てつだ}います。')])
conv = ('Ni pratar om hur djur hittar en partner och försvarar sitt område.',
 ['Har du sett eller hört ett djur som visar upp sig, till exempel en fågel som sjunger?', 'Vilka djur i Japan är kända för att vara monogama?',
  'Varför tror du att honorna ofta är de som väljer?', 'Skulle du vilja se orrspel en tidig morgon i april?'])
fd(496, 'parning-och-uppvaktning', 'Parning och uppvaktning', '{交尾|こうび}と{求愛|きゅうあい}',
   'Lär dig beskriva hur djur försvarar sitt revir, hur de visar upp sig för att få en partner och hur de lever i par och flockar.',
   '{動物|どうぶつ}がなわばりをどう{守|まも}るか、{相手|あいて}を{得|え}るために{自分|じぶん}をどう{見|み}せるか、そしてつがいや{群|む}れでどう{暮|く}らすかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'djur'])
