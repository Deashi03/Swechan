import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.linsskydd.1', defSv='Ett lock som man sätter på kamerans objektiv för att skydda glaset.')

reading = ('Kenjis nya kamera', [
 'Kenji bor i Stockholm. Han har länge fotograferat med mobilen, och mobilkameran är bra. Men nu vill han lära sig mer, och i våras köpte han en begagnad systemkamera. – Det fina med en systemkamera är att man kan byta objektiv, sa säljaren.',
 'Kenji tittar i sökaren. Där ser han precis vad som kommer med på bilden. När han trycker på avtryckaren hörs ett kort ljud: det är slutaren som öppnas och stängs. Bilden sparas på minneskortet.',
 'På lördag tar han tunnelbanan in till stan för att fota. Det finns konstverk på de flesta stationer i Stockholms tunnelbana, och många säger att den är världens längsta utställning. Kenji tycker om att offentlig konst finns där alla kan se den.',
 'Sedan går han till ett museum. Där finns en installation med ljus och ljud som fyller ett helt rum. Kenji lyfter kameran, men ingenting händer. Han har glömt att ta av linsskyddet!',
 'På kvällen tittar han på bilderna hemma. Några är suddiga, men många är fina. – Nästa gång ska jag fota fåglar, tänker han.',
 ], [
  ch('q1', 'detail', 'Vad är det fina med en systemkamera enligt säljaren?', ['Att man kan byta objektiv', 'Att den är mycket liten', 'Att den inte behöver batteri', 'Att den är billig'],
     '– Det fina med en systemkamera är att man kan byta objektiv, sa säljaren.', 'レンズを{交換|こうかん}できることです。'),
  ch('q2', 'usage', 'Vad gör man med sökaren?', ['Man tittar i den för att se vad som kommer med på bilden.', 'Man sparar bilderna i den.', 'Man laddar kameran med den.', 'Man skyddar glaset med den.'],
     'Där ser han precis vad som kommer med på bilden.', 'ファインダーをのぞくと、{写真|しゃしん}に{何|なに}が{写|うつ}るかがわかります。'),
  tf('q3', 'detail', 'Bilden sparas på minneskortet.', True,
     'Bilden sparas på minneskortet.', '{写真|しゃしん}はメモリーカードに{保存|ほぞん}されます。'),
  ch('q4', 'detail', 'Var finns det konstverk i Stockholm, enligt texten?', ['På de flesta stationer i tunnelbanan', 'Bara på museer', 'I Kenjis lägenhet', 'På alla bussar'],
     'Det finns konstverk på de flesta stationer i Stockholms tunnelbana, och många säger att den är världens längsta utställning.', 'ストックホルムの{地下鉄|ちかてつ}のほとんどの{駅|えき}に{芸術作品|げいじゅつさくひん}があります。'),
  tf('q5', 'inference', 'Kenji kan ta en bild direkt i museet.', False,
     'Han har glömt att ta av linsskyddet!', 'レンズキャップをつけたままなので、{写真|しゃしん}が{撮|と}れません。'),
 ])
conv = ('Ni pratar om kameror och om hur ni brukar ta bilder.',
 ['Fotograferar du mest med mobilkameran eller med en riktig kamera?', 'Vilka delar av en kamera kan du nu säga på svenska?', 'Har du någon gång glömt att ta av linsskyddet eller haft slut på batteri?', 'Vilken offentlig konst finns där du bor?'])
v2(235, 'kamerans-delar-och-konst', 'Kamerans delar och konst i stan', 'カメラの{各部|かくぶ}と{街|まち}の{芸術|げいじゅつ}',
   'Lär dig vad delarna på en kamera heter och gör, och berätta om när du fotograferar konst i stan.',
   'カメラの{部品|ぶひん}の{名前|なまえ}とはたらきを{知|し}り、{街|まち}で{芸術作品|げいじゅつさくひん}を{撮|と}ったときのことを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'fotografi', 'konst'],
   factSources=[('Konst finns på de flesta av Stockholms tunnelbanestationer, och tunnelbanan kallas ofta världens längsta konstutställning.', 'Storstockholms Lokaltrafik (SL), ”Konsten i tunnelbanan”', 'årligen')])
