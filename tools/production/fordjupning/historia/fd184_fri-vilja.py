import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Väljer vi själva?', [
 'Många som läser en roman känner igen sig i huvudpersonen. Hon står inför ett svårt val, och man tänker: ”Jag hade gjort samma sak.” Men hade man kunnat göra något annat? Det är frågan om fri vilja, en av filosofins äldsta frågor.',
 'Att ha en fri vilja betyder att man själv väljer, och att man kunde ha valt annorlunda. När vi agerar känns det nästan alltid så. Vi tänker efter, väger för och emot och bestämmer oss. En handling som man gör med flit, alltså med avsikt, säger vi att man har ansvar för.',
 'Determinismen ger en annan bild. Enligt den har allt som händer en orsak, och varje orsak har i sin tur en orsak. Då är även dina val förutbestämda av det som hände innan: dina gener, din uppväxt och allt du har upplevt. Om två personer vore helt identiska och levde i helt identiska världar, skulle de enligt determinismen välja exakt samma sak.',
 'Försök i psykologin visar att vi ofta styrs av saker som vi inte märker: vanor, känslor och sådant som andra gör omkring oss. Vissa forskare drar därför slutsatsen att den fria viljan är en illusion. Vi tror att vi väljer, men hjärnan har redan bestämt sig.',
 'Andra filosofer menar att frågan är fel ställd. Även om allt har orsaker kan ett val vara fritt, om det kommer från mina egna tankar och värderingar och ingen tvingar mig. Denna fråga är inte bara teoretisk. Lagar och domstolar bygger på tanken att människor kan välja, och därför kan ställas till svars för det de gör.',
 ], [
  ch('q1', 'usage', 'Vad betyder det att ha en fri vilja enligt texten?', ['Att man själv väljer och kunde ha valt annorlunda', 'Att man alltid gör samma sak', 'Att man styrs av vanor', 'Att man inte har några tankar'],
     'Att ha en fri vilja betyder att man själv väljer, och att man kunde ha valt annorlunda.', '{自分|じぶん}で{選|えら}び、{別|べつ}のものを{選|えら}ぶこともできた、ということです。', correct=1),
  tf('q2', 'detail', 'Enligt determinismen har allt som händer en orsak.', True,
     'Enligt den har allt som händer en orsak, och varje orsak har i sin tur en orsak.', '{決定論|けっていろん}では、すべての{出来事|できごと}に{原因|げんいん}があります。'),
  ch('q3', 'detail', 'Vad kan styra oss utan att vi märker det, enligt psykologin?', ['Vanor, känslor och vad andra gör', 'Bara våra gener', 'Bara lagar och domstolar', 'Bara romaner'],
     'Försök i psykologin visar att vi ofta styrs av saker som vi inte märker: vanor, känslor och sådant som andra gör omkring oss.', '{習慣|しゅうかん}や{感情|かんじょう}、まわりの{人|ひと}の{行動|こうどう}などに、{気|き}づかないうちに{左右|さゆう}されています。', correct=3),
  ch('q4', 'inference', 'Varför säger vissa forskare att den fria viljan är en illusion?', ['Hjärnan har redan bestämt sig innan vi tror att vi väljer', 'Ingen människa gör några val', 'Alla människor är identiska', 'Vi gör allt med flit'],
     'Vi tror att vi väljer, men hjärnan har redan bestämt sig.', '{自分|じぶん}で{選|えら}んでいるつもりでも、{脳|のう}がすでに{決|き}めているからです。', correct=0),
  tf('q5', 'inference', 'Frågan om fri vilja har ingen betydelse för lagar och domstolar.', False,
     'Lagar och domstolar bygger på tanken att människor kan välja, och därför kan ställas till svars för det de gör.', '{法律|ほうりつ}や{裁判所|さいばんしょ}は、{人|ひと}は{選|えら}ぶことができるという{考|かんが}えにもとづいています。'),
 ])
conv = ('Ni diskuterar om människan har en fri vilja eller om allt redan är bestämt.',
 ['Känns det som att du själv väljer det du gör? Ge ett exempel.', 'Vilka vanor tror du styr dina val varje dag?', 'Om den fria viljan är en illusion, kan man då straffa någon för ett brott?', 'Finns det tankar om ödet i ditt lands kultur eller religion?'])
fd(184, 'fri-vilja', 'Fri vilja', '{自由意志|じゆういし}',
   'Lär dig att diskutera om människan väljer fritt eller om allt redan är bestämt. Du kan förklara skillnaden mellan fri vilja och determinism och resonera om varför frågan spelar roll för ansvar och lag.',
   '{人間|にんげん}は{自由|じゆう}に{選|えら}んでいるのか、それともすべてはすでに{決|き}まっているのかについて{話|はな}し{合|あ}えるようになります。{自由意志|じゆういし}と{決定論|けっていろん}の{違|ちが}いを{説明|せつめい}し、この{問|と}いが{責任|せきにん}や{法律|ほうりつ}にとってなぜ{大切|たいせつ}なのかを{考|かんが}えられます。',
   'B2', reading, conv, tags=['filosofi', 'fri vilja', 'etik'])
