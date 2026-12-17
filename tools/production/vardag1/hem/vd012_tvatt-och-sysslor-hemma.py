import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.torkskåp.1', defSv='Ett varmt skåp där man hänger kläder så att de blir torra.',
    defJa='{服|ふく}をかけて{乾|かわ}かす、{暖|あたた}かい{戸棚|とだな}。',
    examples=[{'sv': 'Jag hänger jackorna i torkskåpet.', 'ja': 'ジャケットを{乾燥|かんそう}キャビネットにかけます。'}])
fix('s.torkställ.1', defSv='Ett ställ där man hänger blöta kläder så att de torkar i luften.',
    defJa='{濡|ぬ}れた{服|ふく}をかけて、{自然|しぜん}に{乾|かわ}かす{台|だい}。')
reading = ('Vem gör vad hemma?', [
 'Hemma hos Aiko och Erik finns det en lista på kylskåpet. Där står vem som gör vad i veckan. Alla i familjen hjälper till, även Mia och Leo.',
 'På måndag är det Eriks tur att tvätta. Familjen har ingen tvättmaskin i lägenheten, så han tar med sig tvätten ner till tvättstugan i huset. Där finns två stora tvättmaskiner och ett torkskåp.',
 'Jackor och handdukar hänger han i torkskåpet. Tröjor och fina kläder vill han inte ha där, för det är för varmt. Dem tar han med upp och hänger på torkstället på balkongen.',
 'Aiko stryker Eriks byxor på tisdag, och hon dammsuger hela lägenheten på torsdag. Mia diskar efter middagen varje kväll. Det tycker hon är tråkigt, men hon får lyssna på musik samtidigt.',
 'Leo är bara sju år, så han har en lätt uppgift. Han ska plocka undan sina leksaker varje kväll innan han går och lägger sig. – Det är det svåraste jobbet av alla, säger han.'],
 [ch('q1', 'detail', 'Var tvättar Erik?', ['I tvättstugan i huset', 'I badrummet', 'I köket', 'På balkongen'],
     'Familjen har ingen tvättmaskin i lägenheten, så han tar med sig tvätten ner till tvättstugan i huset.', '{家|いえ}には{洗濯機|せんたくき}がないので、{建物|たてもの}の{共同|きょうどう}ランドリーまで{洗濯物|せんたくもの}を{持|も}っていきます。'),
  tf('q2', 'inference', 'Erik torkar alla kläder i torkskåpet.', False,
     'Tröjor och fina kläder vill han inte ha där, för det är för varmt.', 'セーターやよい{服|ふく}は、{暑|あつ}すぎるので{乾燥|かんそう}キャビネットに{入|い}れません。ベランダの{物干|ものほ}し{台|だい}に{干|ほ}します。'),
  ch('q3', 'detail', 'Vad gör Aiko på torsdag?', ['Hon dammsuger lägenheten.', 'Hon stryker byxor.', 'Hon diskar.', 'Hon tvättar.'],
     'Aiko stryker Eriks byxor på tisdag, och hon dammsuger hela lägenheten på torsdag.', 'アイコは{木曜日|もくようび}にアパート{全体|ぜんたい}に{掃除機|そうじき}をかけます。'),
  ch('q4', 'usage', 'Mia diskar efter middagen. Vad gör hon?', ['Hon tvättar tallrikar och glas.', 'Hon tvättar kläder.', 'Hon gör golvet rent.', 'Hon lägger leksaker på sin plats.'],
     'Mia diskar efter middagen varje kväll.', '「diska」はお{皿|さら}やコップを{洗|あら}うことです。ミアは{毎晩|まいばん}{夕食|ゆうしょく}のあとにお{皿|さら}を{洗|あら}います。'),
  tf('q5', 'inference', 'Leo tycker att hans uppgift är lätt.', False,
     '– Det är det svåraste jobbet av alla, säger han.', 'レオは「{全部|ぜんぶ}の{中|なか}でいちばん{大変|たいへん}な{仕事|しごと}だ」と{言|い}っています。')])
conv = ('Ni pratar om sysslor hemma och om att tvätta i Sverige och i Japan.',
 ['Vem gör vad hemma hos dig?', 'Vilken syssla tycker du är tråkigast? Vilken är okej?',
  'Har du tvättat i en tvättstuga? Hur fungerade det?', 'Hänger du tvätten ute, inne eller i ett torkskåp?'])
vd(12, 'tvatt-och-sysslor-hemma', 'Tvätt och sysslor hemma', '{洗濯|せんたく}と{家|いえ}の{仕事|しごと}',
   'Lär dig berätta vem som gör vad hemma och hur man tvättar, torkar och stryker kläder.',
   '{家|いえ}で{誰|だれ}が{何|なに}をするか、{服|ふく}をどうやって{洗|あら}い、{乾|かわ}かし、アイロンをかけるかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['hemmet', 'städning', 'tvätt'])
