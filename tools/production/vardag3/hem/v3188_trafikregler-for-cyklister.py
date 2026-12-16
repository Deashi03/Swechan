import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Yuki lär sig cykla i stan', [
 'Yuki har köpt en cykel och ska cykla till jobbet i Göteborg. Hennes vän Jonas följer med första dagen och förklarar trafikreglerna.',
 '– Det viktigaste först: i Sverige ska man hålla till höger, inte till vänster som i Japan. Och innan du svänger ska du ge tecken.',
 '– Hur då? frågar Yuki. – Inför en högersväng ska du sträcka ut armen åt höger. Inför en vänstersväng gör du samma sak åt vänster, säger Jonas.',
 'Vid en stor korsning visar Jonas hur man gör en indirekt vänstersväng. De cyklar först rakt över korsningen, stannar på andra sidan och väntar på grönt. Vid nästa trafikljus ställer de sig i cykelboxen framför bilarna.',
 'Sedan kommer de till en gågata med mycket folk. – Här ska du gå av cykeln och leda cykeln, säger Jonas. – Det var många regler, suckar Yuki. – Ja, men efter en vecka tänker du inte på dem längre.',
 ], [
  ch('q1', 'detail', 'På vilken sida av vägen ska man cykla i Sverige?', ['Höger', 'Vänster', 'I mitten', 'Det spelar ingen roll'],
     'Det viktigaste först: i Sverige ska man hålla till höger, inte till vänster som i Japan.', 'スウェーデンでは{日本|にほん}と{違|ちが}って{右側|みぎがわ}を{通行|つうこう}します。'),
  ch('q2', 'usage', 'Hur ger man tecken inför en högersväng?', ['Man sträcker ut armen åt höger.', 'Man ringer på klockan.', 'Man går av cykeln.', 'Man stannar i cykelboxen.'],
     'Inför en högersväng ska du sträcka ut armen åt höger.', '{右折|うせつ}の{前|まえ}には{右|みぎ}に{腕|うで}を{伸|の}ばして{合図|あいず}します。'),
  tf('q3', 'detail', 'Vid en indirekt vänstersväng cyklar man först rakt över korsningen.', True,
     'De cyklar först rakt över korsningen, stannar på andra sidan och väntar på grönt.', '{二段階|にだんかい}{左折|させつ}では、まず{交差点|こうさてん}をまっすぐ{渡|わた}り、{向|む}こう{側|がわ}で{青|あお}を{待|ま}ちます。'),
  ch('q4', 'detail', 'Var står de vid nästa trafikljus?', ['I cykelboxen framför bilarna', 'Bakom bilarna', 'På trottoaren', 'Mitt i korsningen'],
     'Vid nästa trafikljus ställer de sig i cykelboxen framför bilarna.', '{次|つぎ}の{信号|しんごう}では{車|くるま}の{前|まえ}の{自転車|じてんしゃ}{待機|たいき}{枠|わく}に{止|と}まります。'),
  tf('q5', 'inference', 'Jonas tror att reglerna snart blir lätta för Yuki.', True,
     '– Ja, men efter en vecka tänker du inte på dem längre.', 'ヨナスは、1{週間|しゅうかん}もすればルールを{意識|いしき}しなくなると{言|い}っています。'),
 ])
conv = ('Ni pratar om att cykla i Sverige och i Japan.',
 ['Cyklar du ofta? Vart cyklar du?', 'Vilka trafikregler för cyklister är olika i Japan och i Sverige?', 'Tycker du att det är svårt att svänga vänster på cykel i en stor korsning?', 'När är det bäst att gå av cykeln och leda den?'])
v3(188, 'trafikregler-for-cyklister', 'Trafikregler för cyklister', '{自転車|じてんしゃ}の{交通|こうつう}ルール',
   'Lär dig förstå och förklara de viktigaste reglerna när du cyklar i en svensk stad: var du cyklar, hur du svänger och när du går av cykeln.',
   'スウェーデンの{街|まち}で{自転車|じてんしゃ}に{乗|の}るときの{大切|たいせつ}なルール（どこを{走|はし}るか、どう{曲|ま}がるか、いつ{降|お}りるか）を{理解|りかい}し、{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'trafik', 'cykel'],
   factSources=[('Man cyklar på höger sida och ger tecken innan man svänger.', 'Transportstyrelsen: Trafikregler för dig som cyklar (transportstyrelsen.se/cykla)', 'årligen')])
