import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Karin flyger till London', [
 'Karin ska hälsa på sin syster i London. Hennes flyg går från Arlanda klockan tio på förmiddagen. Hon har köpt biljetten av ett flygbolag som flyger dit flera gånger om dagen.',
 'På morgonen åker hon till Stockholms central och tar flygtåget. Det går snabbt, och efter ungefär tjugo minuter är hon på flygplatsen. Flygbussen är billigare, men den tar längre tid.',
 'Utrikesflygen går från terminal 5. I avgångshallen lämnar Karin sin stora väska. Sedan går hon igenom säkerhetskontrollen och tittar på skärmen. Hennes flyg går från gate 14.',
 'Vid gaten sitter många människor och väntar. Genom det stora fönstret ser Karin flygplanet. Efter en halvtimme får alla gå ombord.',
 'En vecka senare kommer hon tillbaka. När hon kommer ut i ankomsthallen står hennes sambo Johan och väntar med en blomma. – Välkommen hem! säger han.',
 'De åker hem med flygbussen. Det tar lite längre tid, men de har inte bråttom nu. Karin berättar om resan hela vägen.',
 ], [
  ch('q1', 'detail', 'Hur tar sig Karin till flygplatsen?', ['Med flygtåget', 'Med flygbussen', 'Med bil', 'Med taxi'],
     'På morgonen åker hon till Stockholms central och tar flygtåget.', '{朝|あさ}、カリンはストックホルム{中央駅|ちゅうおうえき}に{行|い}って、{空港|くうこう}{連絡|れんらく}{列車|れっしゃ}に{乗|の}ります。'),
  tf('q2', 'usage', 'Flygbussen är snabbare än flygtåget.', False,
     'Flygbussen är billigare, men den tar längre tid.', '{空港|くうこう}バスは{安|やす}いですが、{時間|じかん}がもっとかかります。'),
  ch('q3', 'detail', 'Var lämnar Karin sin stora väska?', ['I avgångshallen', 'Vid gaten', 'På flygtåget', 'I ankomsthallen'],
     'I avgångshallen lämnar Karin sin stora väska.', 'カリンは{出発|しゅっぱつ}ロビーで{大|おお}きなかばんを{預|あず}けます。'),
  ch('q4', 'detail', 'Vem väntar på Karin när hon kommer hem?', ['Hennes sambo Johan', 'Hennes syster', 'Hennes mamma', 'Ingen'],
     'När hon kommer ut i ankomsthallen står hennes sambo Johan och väntar med en blomma.', '{到着|とうちゃく}ロビーで、パートナーのヨハンが{花|はな}を{持|も}って{待|ま}っています。'),
  tf('q5', 'inference', 'Karin och Johan har bråttom hem.', False,
     'Det tar lite längre tid, men de har inte bråttom nu.', '{二人|ふたり}は{急|いそ}いでいないので、{時間|じかん}がかかる{空港|くうこう}バスで{帰|かえ}ります。'),
 ])
conv = ('Du ska flyga och måste ta dig till flygplatsen.',
 ['Hur brukar du ta dig till flygplatsen?', 'Vad gör du medan du väntar vid gaten?', 'Har någon mött dig i ankomsthallen?', 'Hur kommer man till flygplatsen från staden där du bor i Japan?'])
v2(210, 'till-och-fran-flygplatsen', 'Till och från flygplatsen', '{空港|くうこう}への{行|い}き{帰|かえ}り',
   'Lär dig ta dig till flygplatsen, hitta rätt i terminalen och möta någon när planet har landat.',
   '{空港|くうこう}まで{行|い}き、ターミナルで{迷|まよ}わずに{進|すす}み、{飛行機|ひこうき}が{着|つ}いたら{誰|だれ}かを{迎|むか}えられるようになります。',
   'A2', reading, conv, tags=['resor', 'flyg', 'kollektivtrafik'])
