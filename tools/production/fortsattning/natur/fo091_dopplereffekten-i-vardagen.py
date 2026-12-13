import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.avlägsna-sig.1', examples=[
 {'sv': 'När tåget avlägsnar sig blir ljudet svagare och mörkare.', 'ja': '{電車|でんしゃ}が{遠|とお}ざかると、{音|おと}は{弱|よわ}く、{低|ひく}くなります。'},
 {'sv': 'Båten avlägsnade sig långsamt från land.', 'ja': '{船|ふね}はゆっくりと{陸|りく}から{遠|とお}ざかっていきました。'}],
 explanation={
 'sv': 'Avlägsna sig är motsatsen till närma sig. Uttrycket är ganska formellt och används i nyheter och i fysik: Bilen avlägsnar sig från oss. I vardagen säger man oftare att något åker bort eller kör iväg.',
 'ja': '「avlägsna sig」は「närma sig（{近|ちか}づく）」の{反対|はんたい}です。かなりかたい{表現|ひょうげん}で、ニュースや{物理|ぶつり}で「{車|くるま}が{私|わたし}たちから{遠|とお}ざかる」のように{使|つか}われます。ふだんは「åka bort」や「köra iväg」とよく{言|い}います。'})
fix('s.radar.1', defSv='En apparat som skickar ut signaler som man inte kan se och visar var flygplan och fartyg finns, även i mörker och dåligt väder.',
 defJa='{目|め}に{見|み}えない{信号|しんごう}を{出|だ}して、{暗闇|くらやみ}や{悪天候|あくてんこう}の{中|なか}でも{飛行機|ひこうき}や{船|ふね}がどこにいるかを{示|しめ}す{装置|そうち}。',
 examples=[{'sv': 'Radarn visade att fiendens plan var på väg.', 'ja': 'レーダーで、{敵機|てっき}が{近|ちか}づいていることがわかりました。'},
  {'sv': 'Fartyget syntes på radarn trots mörkret.', 'ja': '{暗|くら}かったにもかかわらず、{船|ふね}はレーダーに{映|うつ}りました。'}])
fix('s.väderradar.1', explanation={
 'sv': 'En väderradar skickar ut radiovågor, och en del av dem kommer tillbaka när de träffar regn och snö. Datorn gör om svaret till en karta där man ser var det regnar och hur mycket. SMHI har radar på flera platser i Sverige, och bilderna kan man se i appar och på nätet.',
 'ja': '「väderradar（{気象|きしょう}レーダー）」は{電波|でんぱ}を{出|だ}し、{雨|あめ}や{雪|ゆき}にはね{返|かえ}ってきた{電波|でんぱ}を{受|う}け{取|と}ります。コンピューターがそれを{地図|ちず}にして、どこでどれくらい{降|ふ}っているかを{示|しめ}します。SMHIはスウェーデンの{何|なん}か{所|しょ}にもレーダーを{持|も}っていて、その{画像|がぞう}はアプリやインターネットで{見|み}られます。'})
fix('s.rödförskjutning.1', examples=[
 {'sv': 'Rödförskjutningen visar att stjärnan rör sig bort från oss.', 'ja': '{赤方偏移|せきほうへんい}から、その{星|ほし}が{私|わたし}たちから{遠|とお}ざかっていることがわかります。'},
 {'sv': 'Forskare mäter rödförskjutningen i ljuset för att se hur fort stjärnor rör sig.', 'ja': '{研究者|けんきゅうしゃ}は、{星|ほし}がどれだけ{速|はや}く{動|うご}いているかを{知|し}るために、{光|ひかり}の{赤方偏移|せきほうへんい}を{測|はか}ります。'}],
 explanation={
 'sv': 'Rödförskjutning är dopplereffekten för ljus. När en stjärna avlägsnar sig blir våglängden på ljuset längre, och färgerna flyttas mot det röda. Forskare har sett att ljuset från nästan alla stora grupper av stjärnor långt borta har rödförskjutning. Det visar att avståndet till dem hela tiden blir större.',
 'ja': '「rödförskjutning」は、{光|ひかり}のドップラー{効果|こうか}です。{星|ほし}が{遠|とお}ざかると{光|ひかり}の{波長|はちょう}が{長|なが}くなり、{色|いろ}が{赤|あか}の{方|ほう}へずれます。{研究者|けんきゅうしゃ}は、{遠|とお}くにある{星|ほし}の{大|おお}きな{集|あつ}まりのほとんどの{光|ひかり}に{赤方偏移|せきほうへんい}があることを{発見|はっけん}しました。これは、それらまでの{距離|きょり}がどんどん{大|おお}きくなっていることを{示|しめ}しています。'})
reading = ('Ljud och ljus från saker som rör sig', [
 'Har du stått på en perrong när ett tåg susar förbi? Ljudet låter ljusare när tåget närmar sig och mörkare när det avlägsnar sig. Det kallas dopplereffekten, efter en fysiker som levde på 1800-talet.',
 'När en ljudkälla kommer närmare, trycks ljudvågorna framför den ihop. Då når fler vågor örat varje sekund, och tonen blir högre. När ljudkällan åker bort blir vågorna längre, och tonen blir lägre.',
 'Dopplereffekten gäller också radiovågor. En radar skickar ut radiovågor som studsar tillbaka från en bil. Om bilen rör sig, har vågorna en lite annan frekvens när de kommer tillbaka. Det använder polisen vid fartkontroller. På samma sätt kan en väderradar visa hur regnet rör sig.',
 'På sjukhuset används ultraljud för att se in i kroppen. Med dopplereffekten kan man också se hur fort blodet rör sig.',
 'Till och med ljuset från stjärnor påverkas. Ljus från en stjärna som avlägsnar sig blir lite rödare. Det kallas rödförskjutning, och det visar att stjärnan rör sig bort från oss.'],
 [ch('q1', 'detail', 'Hur låter tåget när det närmar sig?', ['Ljusare', 'Mörkare', 'Svagare', 'Precis som vanligt'],
     'Ljudet låter ljusare när tåget närmar sig och mörkare när det avlägsnar sig.', '{近|ちか}づくときは、{音|おと}が{高|たか}く{聞|き}こえます。'),
  tf('q2', 'inference', 'Tonen blir lägre när ljudvågorna blir längre.', True,
     'När ljudkällan åker bort blir vågorna längre, och tonen blir lägre.', '{波|なみ}が{長|なが}くなると、{音|おと}は{低|ひく}くなります。'),
  ch('q3', 'usage', 'Vad använder polisen dopplereffekten till?', ['Fartkontroller', 'Att se in i kroppen', 'Att mäta regn', 'Att se stjärnor'],
     'Det använder polisen vid fartkontroller.', '{警察|けいさつ}は、ドップラー{効果|こうか}をスピード{違反|いはん}の{取|と}り{締|し}まりに{使|つか}います。'),
  ch('q4', 'detail', 'Vad kan man se med ultraljud och dopplereffekten?', ['Hur fort blodet rör sig', 'Hur regnet rör sig', 'Hur fort bilen kör', 'Hur långt bort en stjärna är'],
     'Med dopplereffekten kan man också se hur fort blodet rör sig.', '{血液|けつえき}がどれくらい{速|はや}く{流|なが}れているかがわかります。'),
  tf('q5', 'detail', 'Ljus från en stjärna som avlägsnar sig blir blåare.', False,
     'Ljus från en stjärna som avlägsnar sig blir lite rödare.', '{遠|とお}ざかる{星|ほし}の{光|ひかり}は、{少|すこ}し{赤|あか}っぽくなります。')])
conv = ('Ni pratar om ljud och apparater som använder dopplereffekten.',
 ['När har du hört att ljudet från en bil eller ett tåg ändrade ton?', 'Brukar du titta på väderradarn i en app? När?',
  'Vad tycker du om fartkontroller? Behövs de?', 'Vad skulle du vilja veta om stjärnorna?'])
fo(91, 'dopplereffekten-i-vardagen', 'Dopplereffekten i vardagen', '{身|み}の{回|まわ}りのドップラー{効果|こうか}',
   'Lär dig förklara varför ljudet från något som rör sig ändrar ton och hur man använder samma effekt i radar, sjukvård och forskning om stjärnor.',
   '{動|うご}いているものの{音|おと}の{高|たか}さがなぜ{変|か}わるのか、そして{同|おな}じ{効果|こうか}がレーダーや{医療|いりょう}、{星|ほし}の{研究|けんきゅう}にどう{使|つか}われているかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'fysik', 'vågor'])
