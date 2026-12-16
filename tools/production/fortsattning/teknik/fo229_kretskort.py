import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.överhettningsskydd.1',
 examples=[{'sv': 'Vattenkokaren har ett överhettningsskydd.', 'ja': 'この{電気|でんき}ケトルには{過熱防止装置|かねつぼうしそうち}がついています。'},
  {'sv': 'Kaffebryggaren slutade fungera, men det var bara överhettningsskyddet som hade stängt av den.', 'ja': 'コーヒーメーカーが{止|と}まりましたが、{過熱防止装置|かねつぼうしそうち}が{電気|でんき}を{切|き}っただけでした。'}],
 explanation={
 'sv': 'Om man sätter på en tom vattenkokare blir den snabbt mycket varm. Då stänger överhettningsskyddet av den, så att den inte börjar brinna. Ordet finns ofta i bruksanvisningar till vattenkokare och kaffebryggare. Ett nödstopp är något annat: det är en knapp som en människa trycker på, medan överhettningsskyddet fungerar av sig självt.',
 'ja': '{空|から}の{電気|でんき}ケトルのスイッチを{入|い}れると、すぐにとても{熱|あつ}くなります。すると{過熱防止装置|かねつぼうしそうち}が{電気|でんき}を{切|き}って、{火|ひ}が{出|で}ないようにします。{電気|でんき}ケトルやコーヒーメーカーの{説明書|せつめいしょ}によく{出|で}てくる{言葉|ことば}です。「nödstopp（{非常停止|ひじょうていし}ボタン）」は{人|ひと}が{押|お}すボタンですが、{過熱防止装置|かねつぼうしそうち}は{自動的|じどうてき}に{働|はたら}きます。'})
fix('s.elektronikmontör.1', defSv='En person som har som yrke att montera och laga kretskort och andra delar i apparater.')
fix('s.antistatisk.1', defSv='Som skyddar mot statisk el, så att den inte skadar komponenter.', explanation={
 'sv': 'Kroppen kan bära statisk el, och en liten gnista som man knappt känner kan förstöra ett mikrochip. Därför har elektronikmontörer ett antistatiskt armband med en sladd som leder bort laddningen. Nya kretskort levereras också i antistatiska påsar. Ordet beskriver alltså saker som skyddar mot statisk el.',
 'ja': '{人|ひと}の{体|からだ}には{静電気|せいでんき}がたまることがあり、ほとんど{感|かん}じないほどの{小|ちい}さな{火花|ひばな}でもマイクロチップが{壊|こわ}れることがあります。そのため、{電子機器|でんしきき}の{組立工|くみたてこう}は、{電気|でんき}を{逃|に}がすコードがついた{静電気防止|せいでんきぼうし}のリストバンドをつけます。{新|あたら}しい{回路基板|かいろきばん}も{静電気防止|せいでんきぼうし}の{袋|ふくろ}に{入|はい}って{届|とど}きます。つまり、この{言葉|ことば}は{静電気|せいでんき}から{守|まも}る{物|もの}を{表|あらわ}します。'})
fix('s.lödtenn.1', defSv='En mjuk metalltråd som man värmer med lödkolven, så att den håller ihop delarna.')
fix('s.kylfläns.1', explanation={
 'sv': 'Vissa komponenter blir så varma att de skulle gå sönder om ingen värme försvann. Därför sitter de under en kylfläns, en metallbit med många tunna plattor som ger stor yta mot luften. Ofta finns det också en liten motor som blåser luft genom kylflänsen. Motorn flyttar luft, medan kylflänsen själv är stilla och bara leder bort värmen.',
 'ja': '{一部|いちぶ}の{部品|ぶひん}はとても{熱|あつ}くなり、{熱|ねつ}を{逃|に}がさないと{壊|こわ}れてしまいます。そのため、{薄|うす}い{板|いた}がたくさんついて{空気|くうき}に{触|ふ}れる{面|めん}が{広|ひろ}い{金属|きんぞく}、つまりヒートシンクの{下|した}に{取|と}り{付|つ}けられています。{小|ちい}さなモーターがヒートシンクに{風|かぜ}を{送|おく}ることもよくあります。モーターは{空気|くうき}を{動|うご}かしますが、ヒートシンクは{動|うご}かずに{熱|ねつ}を{逃|に}がすだけです。'})
reading = ('Inne i en apparat', [
 'Om man plockar isär nästan vilken apparat som helst, från en radio till en dator, hittar man ett kretskort. Det är en platt skiva, ofta grön, där små komponenter sitter och är kopplade till varandra.',
 'Komponenterna kopplas inte ihop med vanliga sladdar. I stället finns det tunna linjer av koppar på kortet, så kallade ledningsbanor, som leder ström mellan dem. Om en ledningsbana spricker kommer strömmen inte fram, och apparaten kan sluta fungera.',
 'Den som har som yrke att montera och laga kretskort kallas elektronikmontör. Arbetet kräver noggrannhet. Många komponenter är så små att man måste lyfta dem med en pincett. När komponenten sitter på rätt plats löder man fast den: lödkolven värmer lödtennet, som rinner runt komponentens ben och sedan blir hårt. En elektronikmontör bär ofta ett antistatiskt armband, eftersom statisk el från kroppen kan förstöra ett mikrochip.',
 'En del komponenter blir mycket varma när de arbetar. På dem sitter en kylfläns, en metallbit med många tunna plattor som leder bort värmen. Många apparater har också ett överhettningsskydd, som stänger av strömmen om apparaten ändå blir för varm.',
 'I en fabrik där kretskort tillverkas finns det maskiner som kan skada människor. Därför finns det ett nödstopp vid varje maskin, en stor röd knapp som stänger av maskinen direkt.'],
 [ch('q1', 'detail', 'Vad gör ledningsbanorna på ett kretskort?', ['De leder ström mellan komponenterna', 'De leder bort värme', 'De skyddar mot statisk el', 'De stänger av maskinen'],
     'I stället finns det tunna linjer av koppar på kortet, så kallade ledningsbanor, som leder ström mellan dem.', '{配線|はいせん}パターンは{部品|ぶひん}の{間|あいだ}に{電気|でんき}を{流|なが}します。'),
  tf('q2', 'detail', 'Statisk el från kroppen kan förstöra ett mikrochip.', True,
     'En elektronikmontör bär ofta ett antistatiskt armband, eftersom statisk el från kroppen kan förstöra ett mikrochip.', '{体|からだ}の{静電気|せいでんき}でマイクロチップが{壊|こわ}れることがあります。'),
  ch('q3', 'usage', 'Vad använder man för att lyfta mycket små komponenter?', ['En pincett', 'En kylfläns', 'En lödkolv', 'Ett nödstopp'],
     'Många komponenter är så små att man måste lyfta dem med en pincett.', 'とても{小|ちい}さな{部品|ぶひん}はピンセットで{持|も}ち{上|あ}げます。'),
  tf('q4', 'inference', 'En kylfläns och ett överhettningsskydd har ungefär samma uppgift: att apparaten inte ska bli för varm.', True,
     'Många apparater har också ett överhettningsskydd, som stänger av strömmen om apparaten ändå blir för varm.', 'どちらも{機器|きき}が{熱|あつ}くなりすぎないようにするためのものです。'),
  ch('q5', 'inference', 'När ska man trycka på nödstoppet?', ['När någon kan skadas av maskinen', 'När man ska löda', 'När kretskortet är klart', 'När apparaten är för varm'],
     'Därför finns det ett nödstopp vid varje maskin, en stor röd knapp som stänger av maskinen direkt.', '{人|ひと}がけがをしそうなとき、{非常停止|ひじょうていし}ボタンで{機械|きかい}をすぐに{止|と}めます。')])
conv = ('Ni pratar om att laga och plocka isär saker.',
 ['Har du plockat isär en apparat för att se hur den ser ut inuti?', 'Lagar du hellre en sak eller köper du en ny? Varför?',
  'Skulle du vilja arbeta som elektronikmontör? Varför eller varför inte?', 'Vilka apparater hemma har ett överhettningsskydd, tror du?'])
fo(229, 'kretskort', 'Kretskort', '{回路基板|かいろきばん}',
   'Lär dig beskriva hur ett kretskort är byggt, hur man monterar komponenter på det och hur man skyddar både komponenterna och sig själv.',
   '{回路基板|かいろきばん}のつくり、{部品|ぶひん}の{取|と}り{付|つ}け{方|かた}、そして{部品|ぶひん}と{自分|じぶん}{自身|じしん}をどう{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'elektronik'])
