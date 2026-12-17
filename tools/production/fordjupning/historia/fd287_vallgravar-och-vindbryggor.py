import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vägen in i borgen', [
 'Porten var den svagaste delen av en borg, eftersom det måste finnas en öppning där människor kunde komma in. Därför byggde man många hinder framför den. Den som ville in i borgen måste först ta sig över vallgraven, som ofta var full av vatten.',
 'Över vallgraven låg en vindbrygga. På dagen kunde man fälla ner den, så att människor, vagnar och djur kunde komma in. Om fienden kom drog man upp den med en vinsch, ett stort hjul med kedjor. På så sätt kunde man spärra vägen in. Bakom vindbryggan hängde ett fällgaller av trä eller järn, som man snabbt kunde släppa ner om fienden redan var nära.',
 'Vid stora borgar fanns det också en barbakan framför porten. Det var ett extra försvar, ett smalt område med murar på båda sidor. Om fienden tog sig in där kunde försvararna skjuta mot den från flera håll, innan den ens kom fram till själva porten. Bara den som fick tillträde av vakterna kom in.',
 'Innanför muren låg borggården, den öppna platsen mitt i borgen. Runt den stod husen, och här fanns ofta en brunn. Om borgen inte hade någon brunn samlade man regnvatten från taken i en cistern under marken. Under en belägring kunde det vattnet avgöra om man klarade sig.',
 'Borgens starkaste torn var kärntornet. Om fienden ändå tog sig in genom porten kunde borgens folk dra sig tillbaka dit och försvara sig. I en del borgar bodde borgens herre och hans familj i ett bostadstorn, där rummen låg på flera våningar ovanpå varandra. Tornet var på så sätt både ett hem och ett skydd.',
 ], [
  ch('q1', 'detail', 'Hur drog man upp vindbryggan?', ['Med en vinsch', 'Med händerna', 'Med hästar', 'Med ett fällgaller'],
     'Om fienden kom drog man upp den med en vinsch, ett stort hjul med kedjor.', '{敵|てき}が{来|く}ると、くさりのついた{大|おお}きな{車輪|しゃりん}、つまりウインチではね{橋|ばし}を{引|ひ}き{上|あ}げました。'),
  ch('q2', 'usage', 'Vad var en barbakan?', ['Ett extra försvar framför porten', 'Ett torn där familjen bodde', 'En plats för regnvatten', 'En grind av järn'],
     'Det var ett extra försvar, ett smalt område med murar på båda sidor.', '{馬出|うまだ}しは、{両側|りょうがわ}に{壁|かべ}のある{狭|せま}い{場所|ばしょ}で、{門|もん}の{前|まえ}の{追加|ついか}の{守|まも}りでした。'),
  tf('q3', 'detail', 'Alla som kom till porten fick komma in i borgen.', False,
     'Bara den som fick tillträde av vakterna kom in.', '{見張|みは}りに{入|はい}ることを{許|ゆる}された{人|ひと}だけが{中|なか}に{入|はい}れました。'),
  ch('q4', 'inference', 'Varför var en cistern viktig under en belägring?', ['Människorna i borgen behövde vatten', 'Den skyddade porten', 'Man kunde gömma sig i den', 'Den gjorde vallgraven djupare'],
     'Under en belägring kunde det vattnet avgöra om man klarade sig.', '{包囲|ほうい}の{間|あいだ}、その{水|みず}が{生|い}き{延|の}びられるかどうかを{決|き}めることもありました。'),
  tf('q5', 'detail', 'Kärntornet var borgens starkaste torn.', True,
     'Borgens starkaste torn var kärntornet.', '{城|しろ}でいちばん{頑丈|がんじょう}な{塔|とう}は{主塔|しゅとう}でした。'),
 ])
conv = ('Ni pratar om hur man skyddade ingången till en borg.',
 ['Vilket av hindren vid porten tycker du var smartast? Varför?', 'Finns det något som liknar en vallgrav eller en barbakan vid japanska slott?', 'Hur skulle det vara att bo i ett bostadstorn?', 'Hur skyddar man ingången till viktiga byggnader i dag?'])
fd(287, 'vallgravar-och-vindbryggor', 'Vallgravar och vindbryggor', '{堀|ほり}とはね{橋|ばし}',
   'Lär dig beskriva hur man skyddade porten till en medeltida borg och vad som fanns innanför muren. Du kan också förklara på svenska hur människorna i borgen klarade sig under en belägring.',
   '{中世|ちゅうせい}の{城|しろ}の{門|もん}がどのように{守|まも}られていたか、{城壁|じょうへき}の{内側|うちがわ}に{何|なに}があったかを{説明|せつめい}できるようになります。また、{包囲|ほうい}の{間|あいだ}{城|しろ}の{人々|ひとびと}がどう{持|も}ちこたえたかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'medeltid', 'borgar'])
