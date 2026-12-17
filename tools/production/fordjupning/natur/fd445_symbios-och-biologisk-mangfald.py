import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.clownfisk.1', defSv='En liten orange fisk med vita ränder som bor bland de mjuka armarna på ett djur som ser ut som en blomma.',
 defJa='{花|はな}のように{見|み}える{動物|どうぶつ}のやわらかい{腕|うで}の{間|あいだ}にすむ、{白|しろ}い{縞|しま}のある{小|ちい}さなオレンジ{色|いろ}の{魚|さかな}。')
reading = ('Arter som lever tillsammans', [
 'Inga arter lever helt ensamma. De äter varandra, tävlar om mat och ibland hjälper de varandra. Biologerna skiljer mellan tre sätt att leva tillsammans: med ömsesidig nytta, som parasit och genom kommensalism.',
 'På ett korallrev lever clownfisken bland armarna på en havsanemon. Armarna bränns, och de flesta fiskar håller sig borta, men clownfisken tål det. Den får skydd, och havsanemonen får mat som fisken lämnar efter sig. Båda har nytta av samlivet. Ett annat exempel är städarfisken, en liten fisk som äter parasiter och döda hudbitar från större fiskar. Den stora fisken blir ren, och städarfisken får mat.',
 'En parasit tar däremot näring från sin värd. Loppan suger blod från katter och hundar. Misteln är en växt som växer på grenarna hos lövträd och tar vatten och näring från trädet, fast den också gör en del av sin mat själv. Vid kommensalism har bara den ena arten nytta, medan den andra varken får nytta eller skada. Ett exempel är en fågel som bygger bo i ett stort träd.',
 'Alla dessa samband är en del av naturens biodiversitet, alltså att det finns många olika arter, ekosystem och gener. Vissa arter är särskilt viktiga. En sådan nyckelart är bävern, som bygger dammar som blir nya våtmarker för grodor, fåglar och insekter. Om en nyckelart försvinner kan hela ekosystemet förändras.',
 'Ett stort hot mot den biologiska mångfalden är fragmentering. När vägar, hus och åkrar delar upp en stor skog eller en blomsteräng i små bitar, kan djuren inte längre röra sig mellan dem. Bitarna blir för små för många arter. Därför bygger man ibland broar och tunnlar för djur över och under vägarna.'],
 [ch('q1', 'detail', 'Vad får clownfisken av havsanemonen?', ['Skydd', 'Blod', 'Vatten', 'Ingenting'],
     'Den får skydd, och havsanemonen får mat som fisken lämnar efter sig.', 'クマノミはイソギンチャクに{守|まも}ってもらえます。'),
  ch('q2', 'usage', 'Vad kallas det när bara den ena arten har nytta och den andra inte påverkas?', ['Kommensalism', 'Massförökning', 'Fragmentering', 'Biodiversitet'],
     'Vid kommensalism har bara den ena arten nytta, medan den andra varken får nytta eller skada.', '{一方|いっぽう}だけが{得|とく}をして、もう{一方|いっぽう}は{影響|えいきょう}を{受|う}けない{関係|かんけい}を「kommensalism（{片利共生|へんりきょうせい}）」と{言|い}います。'),
  tf('q3', 'detail', 'Misteln tar vatten och näring från trädet som den växer på.', True,
     'Misteln är en växt som växer på grenarna hos lövträd och tar vatten och näring från trädet, fast den också gör en del av sin mat själv.', 'ヤドリギは、{生|は}えている{木|き}から{水|みず}と{栄養|えいよう}を{取|と}ります。'),
  ch('q4', 'inference', 'Varför kallas bävern en nyckelart?', ['Dess dammar blir hem för många andra arter', 'Den är det största djuret i skogen', 'Den är en parasit', 'Den äter parasiter från fiskar'],
     'En sådan nyckelart är bävern, som bygger dammar som blir nya våtmarker för grodor, fåglar och insekter.', 'ビーバーのダムは、カエルや{鳥|とり}や{昆虫|こんちゅう}のすむ{湿地|しっち}になるからです。'),
  tf('q5', 'inference', 'Fragmentering gör det lättare för djuren att röra sig.', False,
     'När vägar, hus och åkrar delar upp en stor skog eller en blomsteräng i små bitar, kan djuren inte längre röra sig mellan dem.', '{分断|ぶんだん}されると、{動物|どうぶつ}は{部分|ぶぶん}と{部分|ぶぶん}の{間|あいだ}を{移動|いどう}できなくなります。')])
conv = ('Ni pratar om hur arter lever tillsammans och om biologisk mångfald.',
 ['Känner du till något annat exempel där två arter hjälper varandra?', 'Har du haft ett husdjur som har fått loppor?',
  'Finns det vägar eller järnvägar där du bor som delar upp naturen?', 'Vilken art tycker du är viktigast i den japanska naturen? Varför?'])
fd(445, 'symbios-och-biologisk-mangfald', 'Symbios och biologisk mångfald', '{共生|きょうせい}と{生物多様性|せいぶつたようせい}',
   'Lär dig förklara olika sätt som arter lever tillsammans på och varför vissa arter och stora sammanhängande områden är viktiga för naturen.',
   '{種|しゅ}どうしがいっしょに{生|い}きるいろいろな{形|かたち}と、ある{種|しゅ}や{広|ひろ}くつながった{地域|ちいき}がなぜ{自然|しぜん}にとって{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
