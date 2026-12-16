import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tyfon.2', examples=[
 {'sv': 'Föraren ger signal med tyfonen innan tåget kör in i tunneln.', 'ja': '{運転士|うんてんし}は、{列車|れっしゃ}がトンネルに{入|はい}る{前|まえ}に{警笛|けいてき}を{鳴|な}らします。'},
 {'sv': 'Vi hörde tyfonen långt bortifrån.', 'ja': '{遠|とお}くから{警笛|けいてき}が{聞|き}こえました。'}])
reading = ('Berg, öar och slätter i öst', [
 'Östasien är den östra delen av Asien. Här ligger Kina, Mongoliet, Nordkorea, Sydkorea, Japan och Taiwan. Kina och Mongoliet ligger på fastlandet, medan Japan och Taiwan är östater. Havet omger dem på alla sidor.',
 'Mellan Kina och Japan ligger Koreahalvön. En halvö har vatten på nästan alla sidor, men den sitter ihop med fastlandet i norr. Längs kusterna i Östasien finns också många landtungor, alltså smala bitar land som sticker ut i havet. Ett näs är en smal bit land som binder ihop två större landområden.',
 'Japan består av fler än 14 000 öar, men de flesta människorna bor på de fyra huvudöarna. Mellan huvudöarna finns i dag fast förbindelse, alltså broar och tunnlar, så att man kan åka tåg eller bil från en ö till en annan. Till fastlandet finns ingen fast förbindelse, så dit åker man med båt eller flyg.',
 'Eftersom Japan är så bergigt bor de flesta japaner på kustslätterna. Den största är slätten runt Tokyo. Där är marken platt, och det är lätt att bygga städer, vägar och järnvägar. Därför är kusten mycket tätbefolkad.',
 'Kina är mycket större än Japan. I väster ligger Tibet, en hög platå med berg runt omkring. Platån ligger i genomsnitt mer än 4 000 meter över havet, och där är luften tunn och kall.',
 'På sommaren och hösten kommer ofta tyfoner till Östasien. En tyfon bildas över det varma havet och för med sig hårda vindar och mycket regn. Kustslätterna drabbas ofta hårdast, eftersom vattnet kan stiga högt och rinna in över det låga landet.'],
 [ch('q1', 'detail', 'Var sitter Koreahalvön ihop med fastlandet?', ['I norr', 'I söder', 'I öster', 'I väster'],
     'En halvö har vatten på nästan alla sidor, men den sitter ihop med fastlandet i norr.', '{朝鮮半島|ちょうせんはんとう}は{北|きた}で{大陸|たいりく}とつながっています。'),
  ch('q2', 'usage', 'Vad kallas en smal bit land som binder ihop två större landområden?', ['Ett näs', 'En platå', 'En kustslätt', 'En östat'],
     'Ett näs är en smal bit land som binder ihop två större landområden.', '{二|ふた}つの{大|おお}きな{陸地|りくち}をつなぐ{細|ほそ}い{陸地|りくち}を「näs（{地峡|ちきょう}）」と{言|い}います。'),
  tf('q3', 'detail', 'Man kan åka tåg från Japan till fastlandet.', False,
     'Till fastlandet finns ingen fast förbindelse, så dit åker man med båt eller flyg.', '{日本|にほん}から{大陸|たいりく}へは{橋|はし}やトンネルがないので、{船|ふね}か{飛行機|ひこうき}で{行|い}きます。'),
  tf('q4', 'inference', 'Det är svårare att bygga städer i bergen än på kustslätterna.', True,
     'Där är marken platt, och det är lätt att bygga städer, vägar och järnvägar.', '{海岸平野|かいがんへいや}は{土地|とち}が{平|たい}らなので、{町|まち}や{道路|どうろ}を{作|つく}りやすいです。'),
  ch('q5', 'inference', 'Varför drabbas kustslätterna ofta hårdast av en tyfon?', ['Landet är lågt och vattnet kan rinna in över det', 'Luften är tunn och kall', 'Där finns inga människor', 'De ligger långt från havet'],
     'Kustslätterna drabbas ofta hårdast, eftersom vattnet kan stiga högt och rinna in över det låga landet.', '{海岸平野|かいがんへいや}は{低|ひく}いので、{海|うみ}の{水|みず}があふれて{被害|ひがい}が{大|おお}きくなりやすいです。')])
conv = ('Ni pratar om naturen och landskapen i Östasien.',
 ['Vilka platser i Östasien har du besökt? Hur såg landskapet ut?', 'Hur reser du helst mellan Japans huvudöar: med tåg, bil, båt eller flyg?',
  'Har du varit med om en tyfon? Hur förberedde du dig?', 'Skulle du vilja bo på en hög platå? Varför eller varför inte?'])
fd(129, 'ostasiens-geografi', 'Östasiens geografi', '{東|ひがし}アジアの{地理|ちり}',
   'Lär dig beskriva landskapen i Östasien, förklara hur öar och fastland hänger ihop och berätta varför tyfoner drabbar kusterna.',
   '{東|ひがし}アジアの{地形|ちけい}を{説明|せつめい}し、{島|しま}と{大陸|たいりく}がどうつながっているか、そして{台風|たいふう}がなぜ{海岸|かいがん}に{被害|ひがい}を{与|あた}えるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['geografi', 'asien'])
