import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hyrbilen som hjälper till', [
 'Yuki ska köra från Göteborg till Stockholm och hyr en ny bil. När hon hämtar bilen visar Johan hur bilens förarstödssystem fungerar. – Du kan lita på dem, men du måste ändå vara uppmärksam, säger han.',
 'På motorvägen slår Yuki på den adaptiva farthållaren. Den är smartare än en vanlig farthållare: den håller avståndet till bilen framför och saktar ner själv. När hon kommer för nära kanten av körfältet vibrerar ratten, och filhållningsassistenten styr bilen tillbaka.',
 'Efter två timmar vill hon byta körfält. En lampa i spegeln lyser, eftersom en bil är i döda vinkeln. Lite senare tvärbromsar bilen framför. Kollisionsvarningen piper, men Yuki hinner bromsa själv. Annars hade bilen kunnat nödbromsa.',
 'Efter tre timmar visar trötthetsvarnaren en kaffekopp på skärmen. Yuki stannar vid ett kafé och vilar en stund. På parkeringen står några bussar, och hon ser att förarna blåser i ett alkolås innan de kör.',
 'I Stockholm ska hon parkera i ett trångt garage. Parkeringssensorerna piper allt snabbare, och i backkameran ser hon väggen bakom bilen. – Utan all den här tekniken hade det varit mycket svårare, tänker hon.'],
 [ch('q1', 'detail', 'Vad säger Johan om förarstödssystemen?', ['Man kan lita på dem, men man måste vara uppmärksam', 'De fungerar inte på vintern', 'Man behöver inte titta på vägen', 'Man måste betala extra för dem'],
     '– Du kan lita på dem, men du måste ändå vara uppmärksam, säger han.', '{信頼|しんらい}してもいいが、それでも{注意|ちゅうい}しなければならないと{言|い}っています。'),
  ch('q2', 'usage', 'Vad gör en adaptiv farthållare som en vanlig farthållare inte gör?', ['Håller avståndet till bilen framför', 'Parkerar bilen', 'Visar en kaffekopp', 'Låser dörrarna'],
     'Den är smartare än en vanlig farthållare: den håller avståndet till bilen framför och saktar ner själv.', 'アダプティブクルーズコントロールは、{前|まえ}の{車|くるま}との{距離|きょり}を{保|たも}ちます。'),
  ch('q3', 'inference', 'Varför lyser lampan i spegeln?', ['En bil är i döda vinkeln', 'Bensinen håller på att ta slut', 'Yuki är trött', 'En dörr är öppen'],
     'En lampa i spegeln lyser, eftersom en bil är i döda vinkeln.', '{死角|しかく}に{車|くるま}がいるからです。'),
  tf('q4', 'detail', 'Bilen nödbromsade själv på motorvägen.', False,
     'Kollisionsvarningen piper, men Yuki hinner bromsa själv.', 'ユキが{自分|じぶん}でブレーキをかけたので、{車|くるま}は{自動|じどう}で{急|きゅう}ブレーキをかけませんでした。'),
  tf('q5', 'inference', 'Yuki tycker att tekniken hjälpte henne i garaget.', True,
     '– Utan all den här tekniken hade det varit mycket svårare, tänker hon.', '{技術|ぎじゅつ}がなければずっと{難|むずか}しかったと{思|おも}っています。')])
conv = ('Ni pratar om hjälp i bilen och om att köra säkert.',
 ['Vilket förarstödssystem tycker du är mest användbart?', 'Litar du på tekniken i bilen, eller vill du hellre bestämma själv?',
  'Blir man en sämre förare när bilen hjälper till så mycket?', 'Borde alla bilar ha alkolås?'])
fd(408, 'forarstodssystem', 'Förarstödssystem', '{運転支援|うんてんしえん}システム',
   'Du lär dig förstå och beskriva hur tekniken i en modern bil hjälper föraren: vad som händer när bilen varnar, piper eller bromsar, och hur du talar om att köra säkert på motorvägen och i garaget.',
   '{現代|げんだい}の{車|くるま}の{技術|ぎじゅつ}が{運転者|うんてんしゃ}をどのように{助|たす}けるかを{理解|りかい}し、{説明|せつめい}できるようになります。{車|くるま}が{知|し}らせたり、{鳴|な}ったり、ブレーキをかけたりするときに{何|なに}が{起|お}きているのか、また{高速道路|こうそくどうろ}やガレージで{安全|あんぜん}に{運転|うんてん}することについてどう{話|はな}すかを{学|まな}びます。',
   'B2', reading, conv, tags=['fordon', 'teknik', 'bilar'],
   factSources=[{'text': 'Sedan juli 2024 ska alla nya bilar som registreras i EU ha bland annat trötthetsvarnare, automatisk nödbromsning, nödfilhållning och backvarning, och de ska vara förberedda för alkolås.', 'source': 'Förordning (EU) 2019/2144 om typgodkännande av motorfordon (fordonssäkerhetsförordningen); Transportstyrelsen', 'checked': '2026-11-23', 'recheck': 'årligen'},
                {'text': 'Den som har dömts för rattfylleri kan i vissa fall få köra vidare på villkor att bilen har alkolås.', 'source': 'Transportstyrelsen, information om alkolås efter rattfylleri', 'checked': '2026-11-23', 'recheck': 'årligen'}])
