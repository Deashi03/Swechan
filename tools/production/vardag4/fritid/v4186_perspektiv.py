import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.räfflad.1', explanation={'sv': 'En räfflad yta har spår eller små ryggar som man kan känna med fingrarna, till exempel kanten på ett mynt eller ett gammaldags dricksglas. En yta med ränder har linjer i olika färg som man ser, men räfflad handlar om formen på själva ytan.',
  'ja': '「räfflad」な{表面|ひょうめん}には、{指|ゆび}でさわってわかる{溝|みぞ}や{細|ほそ}い{盛|も}り{上|あ}がりがあります。たとえば、{硬貨|こうか}のふちや{昔|むかし}ながらのコップです。{縞|しま}のある{面|めん}は{色|いろ}の{線|せん}が{目|め}に{見|み}えるだけですが、「räfflad」は{表面|ひょうめん}そのものの{形|かたち}のことです。'})
fix('s.patina.1', examples=[
  {'sv': 'Det gamla taket av koppar har fått en vacker grön patina.', 'ja': '{銅|どう}の{古|ふる}い{屋根|やね}には、きれいな{緑|みどり}の{緑青|ろくしょう}が{出|で}ています。'},
  {'sv': 'Det gamla bordet har en fin patina efter hundra år.', 'ja': 'その{古|ふる}いテーブルは、{百年|ひゃくねん}たって{味|あじ}わいのある{風合|ふうあ}いになっています。'}])

reading = ('Kenji ritar fjällen', [
 'Kenji är på semester i fjällen i Jämtland. Han brukar fotografera, men i år vill han också rita. Första morgonen sätter han sig vid en lång, rak väg som går mot bergen.',
 'Vägens kanter är parallella i verkligheten, men på papperet möts de i en försvinningspunkt på horisonten. Det är perspektiv, tänker Kenji. Saker på avstånd ska ritas mindre, och linjerna ska gå mot samma punkt.',
 'Han ritar en stuga i förgrunden och en tall som överlappar berget bakom. Bergen längst bort gör han blekare, och det ger djupverkan. Papperet är tvådimensionellt, men bilden ser nästan tredimensionell ut.',
 'Andra dagen regnar det, och Kenji stannar inne på hotellet. Elin ger honom tunt papper och en tjock penna. – Prova frottage, säger hon. Kenji lägger papperet mot den knottriga stenväggen och gnuggar med pennan. Sedan gnuggar han fram mönstret från en räfflad dörr av trä. Vid dörren hänger en gammal skylt av koppar med en spiral på. Den har fått en vacker grön patina.',
 'Svårast är proportionerna. När Kenji ritar en ren framifrån blir huvudet alldeles för stort. Han försöker igen, och den andra renen blir mer realistisk.',
 'På kvällen visar han sina teckningar och foton för Elin, som jobbar på hotellet. Hon har en bild av byn i fågelperspektiv, tagen ovanifrån från ett litet flygplan.',
 ],
 [
  ch('q1', 'detail', 'Vad gör Kenji när det regnar?', ['Han gnuggar fram mönster med en penna', 'Han fotograferar bergen', 'Han går en lång promenad', 'Han sover hela dagen'],
     'Kenji lägger papperet mot den knottriga stenväggen och gnuggar med pennan.', '{雨|あめ}の{日|ひ}、ケンジはぶつぶつした{石|いし}の{壁|かべ}に{紙|かみ}を{当|あ}てて、{鉛筆|えんぴつ}でこすります。'),
  ch('q2', 'usage', 'Var möts vägens kanter på papperet?', ['I en försvinningspunkt på horisonten', 'I förgrunden', 'Mitt i stugan', 'Längst ner på papperet'],
     '… men på papperet möts de i en försvinningspunkt på horisonten.', '{紙|かみ}の{上|うえ}では、{地平線|ちへいせん}の{消失点|しょうしつてん}で{出会|であ}います。'),
  ch('q3', 'cause', 'Hur skapar Kenji djupverkan?', ['Han gör bergen längst bort blekare', 'Han ritar allt lika stort', 'Han ritar bara i förgrunden', 'Han använder ett foto'],
     'Bergen längst bort gör han blekare, och det ger djupverkan.', 'いちばん{遠|とお}くの{山|やま}を{淡|あわ}くして、{奥行|おくゆ}き{感|かん}を{出|だ}しています。'),
  tf('q4', 'detail', 'Kenjis första ren får rätt proportioner.', False,
     'När Kenji ritar en ren framifrån blir huvudet alldeles för stort.', '{最初|さいしょ}のトナカイは{頭|あたま}が{大|おお}きすぎました。'),
  tf('q5', 'inference', 'Elins bild av byn är tagen från luften.', True,
     'Hon har en bild av byn i fågelperspektiv, tagen ovanifrån från ett litet flygplan.', '{小|ちい}さな{飛行機|ひこうき}から{上|うえ}から{撮|と}った{写真|しゃしん}です。'),
 ])
conv = ('Ni pratar om perspektiv i bilder och om att se saker från olika håll.',
 ['Har du försökt rita en väg eller en gata i perspektiv?', 'Var har du sett en stad i fågelperspektiv?', 'Varför tror du att fotografer ibland tar bilder i grodperspektiv?', 'Tycker du bäst om realistiska bilder eller bilder som förenklar?'])
fs = [{'text': 'Linjer som är parallella i verkligheten ritas mot en gemensam försvinningspunkt i centralperspektiv.', 'source': 'Nationalencyklopedin, uppslaget ”perspektiv”', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(186, 'perspektiv', 'Perspektiv och ytor', '{遠近法|えんきんほう}と{表面|ひょうめん}',
   'Lär dig tala om djup i en bild – att rita i perspektiv, skapa djupverkan och få rätt proportioner – och beskriva hur en yta ser ut och känns när du ritar av den.',
   '{絵|え}の{奥行|おくゆ}きについて、{遠近法|えんきんほう}で{描|か}くこと、{奥行|おくゆ}き{感|かん}を{出|だ}すこと、{正|ただ}しい{比率|ひりつ}にすることを{話|はな}し、{描|か}き{写|うつ}すものの{表面|ひょうめん}の{見|み}た{目|め}や{手|て}ざわりを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['konst', 'kultur', 'fritid'], factSources=fs)
