import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.gammastrålning.1', defSv='Strålning av vågor med mycket energi från atomkärnor, som bara stoppas av en tjock vägg av tung metall eller betong.',
 defJa='{原子核|げんしかく}から{出|で}る、とてもエネルギーの{大|おお}きい{電磁波|でんじは}で、{重|おも}い{金属|きんぞく}やコンクリートの{厚|あつ}い{壁|かべ}でしか{止|と}まらないもの。',
 explanation={'sv': 'Gammastrålning är inte partiklar med massa, utan vågor, som ljus men med mycket mer energi. Den går lätt igenom kroppen, väggar och tunn metall. För att stoppa den behöver man tjocka lager av tung metall eller mycket betong. Gammastrålning används också på sjukhus, till exempel för att behandla cancer.',
  'ja': '「gammastrålning（ガンマ{線|せん}）」は{質量|しつりょう}をもつ{粒子|りゅうし}ではなく、{光|ひかり}と{同|おな}じ{電磁波|でんじは}ですが、ずっと{大|おお}きなエネルギーをもっています。{体|からだ}、{壁|かべ}、{薄|うす}い{金属|きんぞく}を{簡単|かんたん}に{通|とお}りぬけます。{止|と}めるには{重|おも}い{金属|きんぞく}の{厚|あつ}い{層|そう}や{大量|たいりょう}のコンクリートが{必要|ひつよう}です。ガンマ{線|せん}は、がんの{治療|ちりょう}など{病院|びょういん}でも{使|つか}われています。'})
reading = ('Atomkärnor och tidens gång', [
 'Vissa atomkärnor är instabila och faller sönder av sig själva. Då sänds strålning ut. Betastrålning består av snabba elektroner. Den går igenom papper och kläder, men en tunn plåt av metall räcker för att stoppa den. Gammastrålning består av vågor med mycket energi och går lätt igenom kroppen. För att stoppa den behöver man tjockt bly eller betong. Bly är en tung metall, men den är också giftig.',
 'Strålning kan man inte se eller känna, men man kan mäta den med en geigermätare. Varje gång strålning träffar mätaren hörs ett litet knäpp. I Sverige mäter många radon i sina hus. Radon är en radioaktiv gas utan lukt och färg. Den kommer från marken och kan öka risken för lungcancer.',
 'Atomkärnor kan också delas med avsikt. Vid kärnklyvning träffas en tung atomkärna av en neutron och delas i två mindre kärnor. Då frigörs mycket energi. Det är så man gör el i ett kärnkraftverk.',
 'Att det finns så mycket energi i en liten massa kan förklaras med relativitetsteorin, som Albert Einstein lade fram i början av 1900-talet. Teorin visar också att tid och rum inte är lika för alla. För den som rör sig mycket snabbt går tiden långsammare. Det kallas tidsdilatation. För en astronaut som bor ett halvår på rymdstationen går det därför lite mindre tid än för oss på jorden, även om skillnaden bara är några tusendels sekunder.',
 'På samma sätt blir något som rör sig nästan lika fort som ljuset kortare i den riktning som det rör sig, sett av någon som står still. Det kallas längdkontraktion. I vardagen märks den inte alls.'],
 [ch('q1', 'detail', 'Vad kan stoppa betastrålning?', ['En tunn plåt av metall', 'Ett papper', 'Bara tjock betong', 'Ingenting'],
     'Den går igenom papper och kläder, men en tunn plåt av metall räcker för att stoppa den.', 'ベータ{線|せん}は{紙|かみ}や{服|ふく}は{通|とお}りぬけますが、{薄|うす}い{金属|きんぞく}の{板|いた}で{止|と}まります。'),
  ch('q2', 'usage', 'Vad använder man en geigermätare till?', ['Att mäta strålning', 'Att stoppa strålning', 'Att mäta tid', 'Att göra el'],
     'Strålning kan man inte se eller känna, men man kan mäta den med en geigermätare.', 'ガイガーカウンターで{放射線|ほうしゃせん}を{測|はか}ることができます。'),
  tf('q3', 'detail', 'Radon är en gas som man kan känna lukten av.', False,
     'Radon är en radioaktiv gas utan lukt och färg.', 'ラドンは、においも{色|いろ}もない{放射性|ほうしゃせい}の{気体|きたい}です。'),
  ch('q4', 'detail', 'Vad händer vid kärnklyvning?', ['En tung atomkärna delas i två mindre', 'Två lätta kärnor slås ihop', 'Elektroner lämnar atomen', 'Tiden går långsammare'],
     'Vid kärnklyvning träffas en tung atomkärna av en neutron och delas i två mindre kärnor.', '{核分裂|かくぶんれつ}では、{重|おも}い{原子核|げんしかく}に{中性子|ちゅうせいし}が{当|あ}たり、{二|ふた}つの{小|ちい}さな{原子核|げんしかく}に{分|わ}かれます。'),
  tf('q5', 'inference', 'En astronaut på rymdstationen åldras lite långsammare än vi på jorden.', True,
     'För en astronaut som bor ett halvår på rymdstationen går det därför lite mindre tid än för oss på jorden, även om skillnaden bara är några tusendels sekunder.', '{宇宙|うちゅう}ステーションの{宇宙飛行士|うちゅうひこうし}にとっては、{地球|ちきゅう}より{少|すこ}しだけ{時間|じかん}が{短|みじか}く{過|す}ぎます。')])
conv = ('Ni pratar om strålning, kärnkraft och Einsteins idéer.',
 ['Har du mätt radon där du bor, eller vet du hur man gör?', 'Vad tycker du om kärnkraft? Varför?',
  'Skulle du vilja bli astronaut och bo på en rymdstation?', 'Vad tycker du är svårast att förstå i relativitetsteorin?'])
fd(382, 'stralning-och-relativitetsteori', 'Strålning och relativitetsteori', '{放射線|ほうしゃせん}と{相対性理論|そうたいせいりろん}',
   'Lär dig beskriva olika slags strålning och hur man skyddar sig mot den, och förklara några grundidéer i relativitetsteorin om tid och rum.',
   'いろいろな{種類|しゅるい}の{放射線|ほうしゃせん}と、それからどう{身|み}を{守|まも}るかを{説明|せつめい}し、{時間|じかん}と{空間|くうかん}についての{相対性理論|そうたいせいりろん}の{基本的|きほんてき}な{考|かんが}え{方|かた}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'strålning'])
