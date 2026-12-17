import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Robotar, försvar och fred', [
 'Under andra världskriget började Tyskland skjuta en ny sorts vapen mot London: robotar. En robot, eller missil, är ett vapen med egen motor som flyger mot ett mål. De första var inte särskilt bra på att träffa, men de visade vart utvecklingen var på väg.',
 'Man brukar dela in robotarna i olika sorter. En ballistisk robot flyger högt upp i en båge, ibland ända ut i rymden, och faller sedan ner mot målet i mycket hög fart. En kryssningsrobot flyger i stället lågt och långt, nästan som ett litet flygplan utan pilot. Den är svår att upptäcka, eftersom den flyger nära marken.',
 'Längst fram på roboten sitter stridsspetsen, den del som är farlig. De farligaste robotarna kan bära kärnvapen i sin stridsspets. Många moderna robotar är målsökande: de hittar själva sitt mål och följer det hela vägen fram, till exempel ett fartyg eller ett flygplan som försöker fly.',
 'För att skydda sig bygger länder upp ett luftförsvar, med radar som upptäcker fiendens flygplan och robotar, och luftvärnsrobotar som skjuts från marken för att träffa dem. Men inget luftförsvar är helt säkert. Om fienden skjuter många robotar på en gång, kan några komma igenom.',
 'Krig förs i dag också med ord. I ett informationskrig kan en trollfabrik, en grupp som får betalt för att skriva falska inlägg på nätet, försöka få människor att tro på lögner. Men det finns också soldater som arbetar för fred. Sverige har i många år skickat soldater till FN:s fredsstyrkor, till exempel i Afrika och Mellanöstern. Deras uppgift är inte att vinna ett krig, utan att hålla freden.'],
 [ch('q1', 'usage', 'Vad är en robot i militär mening?', ['Ett vapen med egen motor som flyger mot ett mål', 'En maskin som arbetar i en fabrik', 'Ett flygplan med pilot', 'En soldat som spanar'],
     'En robot, eller missil, är ett vapen med egen motor som flyger mot ett mål.', 'ミサイル（robot）とは、{自分|じぶん}のエンジンで{目標|もくひょう}に{向|む}かって{飛|と}ぶ{兵器|へいき}です。'),
  ch('q2', 'detail', 'Hur flyger en kryssningsrobot?', ['Lågt och långt, nästan som ett litet flygplan', 'Högt upp i en båge', 'Rakt upp i rymden', 'Under vattnet'],
     'En kryssningsrobot flyger i stället lågt och långt, nästan som ett litet flygplan utan pilot.', '{巡航|じゅんこう}ミサイルは、パイロットのいない{小|ちい}さな{飛行機|ひこうき}のように、{低|ひく}く{遠|とお}くまで{飛|と}びます。'),
  tf('q3', 'inference', 'En målsökande robot kan följa ett flygplan som försöker fly.', True,
     'Många moderna robotar är målsökande: de hittar själva sitt mål och följer det hela vägen fram, till exempel ett fartyg eller ett flygplan som försöker fly.', '{多|おお}くの{現代|げんだい}のミサイルは{自分|じぶん}で{目標|もくひょう}を{見|み}つけ、{逃|に}げようとする{飛行機|ひこうき}などを{最後|さいご}まで{追|お}います。'),
  tf('q4', 'detail', 'Ett bra luftförsvar kan alltid stoppa alla robotar.', False,
     'Men inget luftförsvar är helt säkert.', 'しかし、{完全|かんぜん}に{安全|あんぜん}な{防空|ぼうくう}はありません。'),
  ch('q5', 'detail', 'Vad är uppgiften för en fredsstyrka?', ['Att hålla freden', 'Att vinna ett krig', 'Att skriva inlägg på nätet', 'Att bygga robotar'],
     'Deras uppgift är inte att vinna ett krig, utan att hålla freden.', '{平和維持軍|へいわいじぐん}の{任務|にんむ}は{戦争|せんそう}に{勝|か}つことではなく、{平和|へいわ}を{保|たも}つことです。')])
conv = ('Ni pratar om nya vapen och om arbetet för fred.',
 ['Varför tror du att robotar har blivit så viktiga i moderna krig?', 'Hur kan man känna igen falska inlägg på nätet?',
  'Vad tycker du om att Sverige skickar soldater till FN:s fredsstyrkor?', 'Hur ser man på försvar och fred i Japan i dag?'])
fd(482, 'luftforsvar-och-robotar', 'Luftförsvar och robotar', '{防空|ぼうくう}とミサイル',
   'Lär dig förklara vilka sorters robotar som finns och hur länder försöker skydda sig mot dem. Du kan också beskriva hur krig förs med ord på nätet och vad fredsstyrkor gör.',
   'どんな{種類|しゅるい}のミサイルがあり、{国|くに}がそれからどう{身|み}を{守|まも}ろうとしているかを{説明|せつめい}できるようになります。また、ネット{上|じょう}で{言葉|ことば}を{使|つか}ってどう{戦争|せんそう}が{行|おこな}われるか、{平和維持軍|へいわいじぐん}が{何|なに}をするかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'krig', 'försvar'])
