import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Maskiner som håller och flöden som går', [
 'En fabrik kan bara tillverka något när maskinerna går. Därför är underhåll en viktig del av arbetet. Det finns två sätt att tänka. Man kan vänta tills något går sönder och sedan laga det. Eller så kan man arbeta med förebyggande underhåll, alltså kontrollera och serva maskinerna regelbundet, innan något går sönder.',
 'Förebyggande underhåll görs ofta av en servicetekniker, som åker mellan olika kunder. Hon smörjer, kontrollerar och byter slitdelar, till exempel filter och kedjor, som blir slitna av att användas. Allt hon gör skriver hon upp i maskinens servicebok. Där kan nästa tekniker se vad som har gjorts och när det är dags igen. Det kostar lite hela tiden, men det blir billigare än en maskin som stannar mitt i en beställning.',
 'För att veta om fabriken fungerar bra följer ledningen några nyckeltal. Ett nyckeltal är en viktig siffra som man mäter varje vecka eller månad, till exempel hur många produkter som tillverkas i timmen eller hur ofta maskinerna står still.',
 'Ett annat viktigt nyckeltal är ledtiden, alltså tiden från att en kund beställer något tills varan har kommit fram till kunden. Ledtiden blir kort om flödet är jämnt, det vill säga om varorna rör sig från maskin till maskin utan att stå och vänta. Varje gång en vara står still i en hög är det slöseri med tid.',
 'Slöseri kan också handla om material. När man skär ut delar ur en stor plåt blir det alltid spill, bitar som inte kan användas. Med bättre planering kan man lägga delarna tätare och få mindre spill. Det som ändå blir över kan ofta återvinnas.'],
 [ch('q1', 'detail', 'Vad gör man vid förebyggande underhåll?', ['Servar maskinerna innan något går sönder', 'Väntar tills maskinen går sönder', 'Köper nya maskiner varje år', 'Stänger fabriken på natten'],
     'Eller så kan man arbeta med förebyggande underhåll, alltså kontrollera och serva maskinerna regelbundet, innan något går sönder.', '{予防保全|よぼうほぜん}とは、{壊|こわ}れる{前|まえ}に{定期的|ていきてき}に{機械|きかい}を{点検|てんけん}・{整備|せいび}することです。'),
  tf('q2', 'detail', 'Serviceteknikern skriver upp det hon gör i maskinens servicebok.', True,
     'Allt hon gör skriver hon upp i maskinens servicebok.', '{技術者|ぎじゅつしゃ}は、{行|おこな}った{作業|さぎょう}をすべて{整備記録簿|せいびきろくぼ}に{書|か}きます。'),
  ch('q3', 'usage', 'Vilket av följande är ett exempel på ett nyckeltal?', ['Antalet produkter som tillverkas i timmen', 'Namnet på fabriken', 'Färgen på maskinerna', 'Adressen till kunden'],
     'Ett nyckeltal är en viktig siffra som man mäter varje vecka eller månad, till exempel hur många produkter som tillverkas i timmen eller hur ofta maskinerna står still.', '{主要指標|しゅようしひょう}は{定期的|ていきてき}に{測|はか}る{大切|たいせつ}な{数字|すうじ}で、{一時間|いちじかん}に{作|つく}る{製品|せいひん}の{数|かず}などがその{例|れい}です。'),
  ch('q4', 'inference', 'Vad gör ledtiden längre?', ['Att varor står och väntar mellan maskinerna', 'Att flödet är jämnt', 'Att man återvinner spill', 'Att man följer nyckeltal'],
     'Ledtiden blir kort om flödet är jämnt, det vill säga om varorna rör sig från maskin till maskin utan att stå och vänta.', '{製品|せいひん}が{機械|きかい}の{間|あいだ}で{待|ま}たされると、リードタイムは{長|なが}くなります。'),
  tf('q5', 'inference', 'Med god planering kan man få helt bort spillet.', False,
     'När man skär ut delar ur en stor plåt blir det alltid spill, bitar som inte kan användas.', '{板|いた}から{部品|ぶひん}を{切|き}り{出|だ}すと、くずは{必|かなら}ず{出|で}ます。{計画|けいかく}で{減|へ}らすことはできますが、なくすことはできません。')])
conv = ('Ni pratar om att ta hand om saker så att de håller, och om slöseri.',
 ['Servar du din cykel eller bil själv, eller lämnar du in den?', 'Vilka saker hemma byter du ut regelbundet innan de går sönder?',
  'Var ser du mest slöseri i vardagen: med tid, pengar eller mat?', 'Vilket nyckeltal skulle du vilja följa i ditt eget liv?'])
fd(321, 'underhall-och-effektiv-produktion', 'Underhåll och effektiv produktion', '{保守|ほしゅ}と{効率|こうりつ}のよい{生産|せいさん}',
   'Lär dig förklara varför man servar maskiner i förväg och hur en fabrik mäter och minskar slöseri med tid och material.',
   'なぜ{前|まえ}もって{機械|きかい}を{整備|せいび}するのか、そして{工場|こうじょう}が{時間|じかん}や{材料|ざいりょう}の{無駄|むだ}をどう{測|はか}り、どう{減|へ}らすかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['industri', 'underhåll'])
