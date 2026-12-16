import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.choklad.1', examples=[{'sv': 'Mörk choklad är inte så söt.', 'ja': 'ダークチョコレートはあまり{甘|あま}くありません。'}])

reading = ('Lördag hos familjen', [
 'Det är lördag, och Mia och Leo väntar hela dagen på sitt lördagsgodis. I många svenska familjer får barnen godis bara på lördagar.',
 'I affären väljer Mia choklad och några karameller. Leo tar lakrits, och han vill också ha salmiak. – Det är för salt, säger Aiko, som inte tycker om smaken. Men Leo älskar den.',
 'Erik köper en stor läsk till sig själv, men efter ett glas ställer han in den i kylen. – Den är alldeles för sockrig, säger han.',
 'Hemma bakar Aiko en paj med rabarber från trädgården. Hon knådar smör, mjöl och lite socker till en deg och lägger rabarbern ovanpå. Pajen blir syrlig, och de äter den med vaniljsås.',
 'Till middag lagar Erik kyckling i sötsur sås. Mia tycker att den är god, men Leo är redan mätt på godis.',
 '– Nästa lördag äter vi lördagsgodis efter middagen, säger Aiko.',
 ], [
  ch('q1', 'detail', 'Vad väljer Leo i affären?', ['Lakrits och salmiak', 'Choklad och karameller', 'En stor läsk', 'Rabarber'],
     'Leo tar lakrits, och han vill också ha salmiak.', 'レオはリコリスとサルミアッキを{選|えら}びます。'),
  tf('q2', 'detail', 'Erik dricker upp hela läsken.', False,
     'Erik köper en stor läsk till sig själv, men efter ett glas ställer han in den i kylen.', 'エリックは1{杯|ぱい}{飲|の}んだあと、{甘|あま}すぎるので{冷蔵庫|れいぞうこ}に{入|い}れます。'),
  ch('q3', 'usage', 'Hur smakar en syrlig paj?', ['Lite sur på ett gott sätt', 'Mycket salt', 'Bara söt', 'Bränd'],
     'Pajen blir syrlig, och de äter den med vaniljsås.', '「syrlig」は、おいしく{感|かん}じる{程度|ていど}に{少|すこ}し{酸|す}っぱいという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad gör Aiko med smöret, mjölet och sockret?', ['Hon knådar det till en deg.', 'Hon gör en sås av det.', 'Hon lägger det på rabarbern.', 'Hon ställer det i kylen.'],
     'Hon knådar smör, mjöl och lite socker till en deg och lägger rabarbern ovanpå.', 'アイコはバターと{小麦粉|こむぎこ}と{少|すこ}しの{砂糖|さとう}をこねて{生地|きじ}にします。'),
  tf('q5', 'inference', 'Leo äter inte så mycket till middag.', True,
     'Mia tycker att den är god, men Leo är redan mätt på godis.', 'レオはお{菓子|かし}でもうおなかがいっぱいなので、{夕食|ゆうしょく}をあまり{食|た}べません。'),
 ])
conv = ('Ni pratar om godis, söta saker och smaker som man tycker om eller inte.',
 ['Har du smakat salmiak eller lakrits? Vad tyckte du?', 'Finns det något som liknar lördagsgodis i Japan?', 'Tycker du mer om söta eller syrliga smaker?', 'Vilken svensk kaka eller paj tycker du bäst om?'])
v2(47, 'sota-och-syrliga-smaker', 'Söta och syrliga smaker', '{甘|あま}い{味|あじ}と{甘酸|あまず}っぱい{味|あじ}',
   'Lär dig beskriva hur något smakar, från sött och syrligt till salt, och prata om godis och bakning i en svensk familj.',
   '{甘|あま}い{味|あじ}や{甘酸|あまず}っぱい{味|あじ}、しょっぱい{味|あじ}など、{味|あじ}を{説明|せつめい}し、スウェーデンの{家庭|かてい}のお{菓子|かし}やお{菓子|かし}{作|づく}りについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'smaker', 'godis'])
