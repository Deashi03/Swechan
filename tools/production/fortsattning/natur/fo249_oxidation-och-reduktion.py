import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kolmonoxid.1', examples=[
 {'sv': 'Låt aldrig bilen gå i ett stängt garage – gaserna från motorn innehåller kolmonoxid.', 'ja': '{閉|し}め{切|き}ったガレージで{車|くるま}のエンジンをかけたままにしてはいけません。エンジンから{出|で}るガスには{一酸化炭素|いっさんかたんそ}が{含|ふく}まれています。'},
 {'sv': 'Kolmonoxid bildas när det finns för lite syre.', 'ja': '{酸素|さんそ}が{足|た}りないと、{一酸化炭素|いっさんかたんそ}ができます。'}])
fix('s.fullständig-förbränning.1', explanation={'sv': 'Vid en fullständig förbränning får bränslet så mycket syre som det behöver. Allt kol i bränslet blir koldioxid och allt väte blir vatten. Det bildas nästan ingen svart rök och ingen giftig kolmonoxid. En gasspis med blå låga är ett bra exempel.',
 'ja': '{完全燃焼|かんぜんねんしょう}では、{燃料|ねんりょう}が{必要|ひつよう}なだけの{酸素|さんそ}を{得|え}られます。{燃料|ねんりょう}の{炭素|たんそ}はすべて{二酸化炭素|にさんかたんそ}に、{水素|すいそ}はすべて{水|みず}になります。{黒|くろ}い{煙|けむり}や{有毒|ゆうどく}な{一酸化炭素|いっさんかたんそ}はほとんどできません。{青|あお}い{炎|ほのお}のガスコンロがよい{例|れい}です。'})
fix('s.ofullständig-förbränning.1', defSv='Förbränning när det finns för lite syre. Det bildas svart rök och giftiga gaser, och lågan är gul.',
 defJa='{酸素|さんそ}が{足|た}りないときの{燃焼|ねんしょう}。{黒|くろ}い{煙|けむり}や{有毒|ゆうどく}なガスができ、{炎|ほのお}は{黄色|きいろ}い。',
 examples=[
 {'sv': 'En gul låga med mycket svart rök är ett tecken på ofullständig förbränning.', 'ja': '{黄色|きいろ}くて{黒|くろ}い{煙|けむり}がたくさん{出|で}る{炎|ほのお}は、{不完全燃焼|ふかんぜんねんしょう}のしるしです。'},
 {'sv': 'För lite luft i kaminen ger ofullständig förbränning.', 'ja': 'ストーブの{空気|くうき}が{少|すく}なすぎると、{不完全燃焼|ふかんぜんねんしょう}が{起|お}こります。'}],
 explanation={'sv': 'Vid en ofullständig förbränning räcker inte syret till. En del av kolet blir ett svart pulver, och det bildas också kolmonoxid, som är mycket giftig. Det kan hända när man eldar i ett rum med för lite luft, i en bilmotor eller i ett tält med ett gaskök. Därför är det viktigt att släppa in luft när något brinner inomhus.',
  'ja': '{不完全燃焼|ふかんぜんねんしょう}では{酸素|さんそ}が{足|た}りません。{炭素|たんそ}の{一部|いちぶ}は{黒|くろ}い{粉|こな}になり、とても{有毒|ゆうどく}な{一酸化炭素|いっさんかたんそ}もできます。{空気|くうき}の{少|すく}ない{部屋|へや}で{火|ひ}を{燃|も}やすとき、{車|くるま}のエンジン、ガスこんろを{使|つか}うテントの{中|なか}などで{起|お}こることがあります。そのため、{室内|しつない}で{火|ひ}を{使|つか}うときは{空気|くうき}を{入|い}れることが{大切|たいせつ}です。'})
fix('s.ärg.1', examples=[
 {'sv': 'Det gamla taket är grönt av ärg.', 'ja': 'その{古|ふる}い{屋根|やね}は{緑青|ろくしょう}で{緑色|みどりいろ}になっています。'},
 {'sv': 'Smycket av brons var täckt av ärg.', 'ja': '{青銅|せいどう}のアクセサリーは{緑青|ろくしょう}におおわれていました。'}])
fix('s.reduktion.2', explanation={'sv': 'Vid en reduktion tar ett ämne emot elektroner som ett annat ämne lämnar ifrån sig, så reduktion och oxidation sker alltid samtidigt. I en stor ugn tar man bort syret från sten som innehåller järn, så att det blir rent järn kvar. Det är också en reduktion. Ordet reduktion betyder annars minskning, och i historien betyder det när kungen tog tillbaka jord från adeln.',
 'ja': '{還元|かんげん}では、ある{物質|ぶっしつ}が、{別|べつ}の{物質|ぶっしつ}が{失|うしな}った{電子|でんし}を{受|う}け{取|と}ります。そのため{還元|かんげん}と{酸化|さんか}はいつも{同時|どうじ}に{起|お}こります。{大|おお}きな{炉|ろ}で{鉄|てつ}を{含|ふく}む{石|いし}から{酸素|さんそ}を{取|と}り{除|のぞ}いて、{純粋|じゅんすい}な{鉄|てつ}を{残|のこ}します。これも{還元|かんげん}です。「reduktion」はふつう「{減少|げんしょう}」という{意味|いみ}で、{歴史|れきし}では{国王|こくおう}が{貴族|きぞく}から{土地|とち}を{取|と}り{戻|もど}したことを{指|さ}します。'})
fix('s.svartna.1', explanation={'sv': 'Svartna betyder att något blir svart eller mörkt. Silverskedar svartnar med tiden, och himlen kan svartna innan det börjar regna och blåsa hårt.',
 'ja': '「svartna」は、{何|なに}かが{黒|くろ}く、または{暗|くら}くなることです。{銀|ぎん}のスプーンは{時間|じかん}がたつと{黒|くろ}ずみ、{激|はげ}しい{雨|あめ}や{風|かぜ}の{前|まえ}には{空|そら}が{暗|くら}くなることがあります。'})
fix('s.svartna.2', defSv='I uttrycket det svartnar för ögonen: man ser plötsligt ingenting och är nära att falla ihop.',
 defJa='「det svartnar för ögonen」という{表現|ひょうげん}で：{急|きゅう}に{何|なに}も{見|み}えなくなり、{倒|たお}れそうになる。')
reading = ('När ämnen tar upp och lämnar syre', [
 'När något brinner reagerar bränslet med syre. Om det finns tillräckligt med syre blir det en fullständig förbränning. Då bildas bara koldioxid och vatten, och lågan är ofta blå, som på en gasspis.',
 'Om syret inte räcker till blir det i stället en ofullständig förbränning. Lågan blir gul, och en del av kolet blir sot, ett svart pulver som fastnar på väggar och tak. Det bildas också kolmonoxid, en mycket giftig gas som man varken kan se eller känna lukten av. Därför ska man aldrig låta en bil gå i ett stängt garage.',
 'Att ett ämne reagerar med syre kallas oxidation. Det behöver inte gå fort som i en eld. Järn som får fukt och syre blir långsamt rostigt. Koppar får i stället ett grönt lager, ärg, som faktiskt skyddar metallen under. Silver svartnar med tiden, men det beror på ett annat ämne i luften än syre.',
 'Motsatsen till oxidation är reduktion, när ett ämne lämnar ifrån sig syre. När man gör järn av sten som innehåller järn, tar man bort syret i en stor ugn. Kvar blir rent järn.',
 'I dag beskriver man oxidation och reduktion med elektroner. Vid en oxidation lämnar ett ämne ifrån sig elektroner, och vid en reduktion tar ett annat ämne emot dem. Därför sker de två alltid samtidigt. I ett batteri går elektronerna genom en sladd från det ena ämnet till det andra, och då får vi el.'],
 [ch('q1', 'detail', 'Vilken färg har lågan ofta vid en fullständig förbränning?', ['Blå', 'Gul', 'Röd', 'Svart'],
     'Då bildas bara koldioxid och vatten, och lågan är ofta blå, som på en gasspis.', '{完全燃焼|かんぜんねんしょう}の{炎|ほのお}は、ガスコンロのようにたいてい{青|あお}いです。'),
  tf('q2', 'usage', 'Kolmonoxid har en stark lukt.', False,
     'Det bildas också kolmonoxid, en mycket giftig gas som man varken kan se eller känna lukten av.', '{一酸化炭素|いっさんかたんそ}は{見|み}えず、においもありません。'),
  ch('q3', 'detail', 'Vad händer med järn som får fukt och syre?', ['Det blir rostigt', 'Det blir grönt', 'Det blir rent', 'Det blir till silver'],
     'Järn som får fukt och syre blir långsamt rostigt.', '{湿気|しっけ}と{酸素|さんそ}にふれた{鉄|てつ}は、ゆっくりさびていきます。'),
  tf('q4', 'inference', 'En gul låga med mycket svart rök är ett tecken på att syret inte räcker till.', True,
     'Lågan blir gul, och en del av kolet blir sot, ett svart pulver som fastnar på väggar och tak.', '{酸素|さんそ}が{足|た}りないと{炎|ほのお}が{黄色|きいろ}くなり、すすが{出|で}ます。'),
  ch('q5', 'usage', 'Vad är en reduktion?', ['När ett ämne lämnar ifrån sig syre', 'När ett ämne tar upp syre', 'När något brinner med blå låga', 'När koppar blir grön'],
     'Motsatsen till oxidation är reduktion, när ett ämne lämnar ifrån sig syre.', '{還元|かんげん}は{酸化|さんか}の{反対|はんたい}で、{物質|ぶっしつ}が{酸素|さんそ}を{失|うしな}うことです。')])
conv = ('Ni pratar om rost, eld och säkerhet hemma.',
 ['Har du något hemma som har blivit rostigt eller har svartnat?', 'Vad gör du för att cykeln inte ska rosta?',
  'Har ni en brandvarnare eller en varnare för kolmonoxid hemma?', 'Har du sett gröna koppartak i Sverige eller i Japan?'])
fo(249, 'oxidation-och-reduktion', 'Oxidation och reduktion', '{酸化|さんか}と{還元|かんげん}',
   'Lär dig förklara skillnaden mellan fullständig och ofullständig förbränning och vad som händer när metaller rostar.',
   '{完全燃焼|かんぜんねんしょう}と{不完全燃焼|ふかんぜんねんしょう}の{違|ちが}い、そして{金属|きんぞく}がさびるときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'reaktioner'])
