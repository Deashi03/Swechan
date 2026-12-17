import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En ny dator till Yuki', [
 'Yuki studerar i Uppsala. Hon har en gammal bärbar dator som har blivit mycket långsam, och hon vill köpa en ny. En lördag går hon till en elektronikbutik med sin vän Jonas, som kan mycket om datorer.',
 'Jonas förklarar att hårdvaran är det man kan ta på. Inne i datorn sitter ett moderkort, och på det sitter processorn och minnet. – Den här processorn har åtta kärnor, så datorn kan göra många saker samtidigt, säger han.',
 'Minnet är också viktigt. Med 16 GB minne kan Yuki ha många program öppna utan problem. Dessutom har datorn en SSD i stället för en vanlig hårddisk, så den startar på några sekunder.',
 'Yuki har många bilder, så hon frågar om lagringsutrymmet. – Det räcker gott, säger säljaren. Och dina gamla filer kan du flytta över med ett USB-minne. Den nya datorn kan inte spela cd-skivor, men det gör inget. Yuki lyssnar ändå bara på musik i mobilen.',
 'Till slut väljer Yuki en dator från en känd tillverkare. – Om några år kan du uppgradera minnet, säger Jonas. Då behöver du inte köpa en ny dator.',
 ], [
  ch('q1', 'detail', 'Varför vill Yuki köpa en ny dator?', ['Den gamla datorn har blivit långsam.', 'Den gamla datorn är stulen.', 'Hon har fått pengar av Jonas.', 'Hon ska börja ett nytt jobb.'],
     'Hon har en gammal bärbar dator som har blivit mycket långsam, och hon vill köpa en ny.', '{古|ふる}いノートパソコンがとても{遅|おそ}くなったので、{新|あたら}しいのを{買|か}いたいのです。'),
  ch('q2', 'detail', 'Vad sitter på moderkortet?', ['Processorn och minnet', 'Skärmen och tangentbordet', 'Ett USB-minne', 'En cd-skiva'],
     'Inne i datorn sitter ett moderkort, och på det sitter processorn och minnet.', 'マザーボードにはプロセッサーとメモリが{付|つ}いています。'),
  ch('q3', 'usage', 'Vad betyder det att processorn har åtta kärnor?', ['Den kan göra många saker samtidigt.', 'Den är mycket stor.', 'Den har åtta minnen.', 'Den kostar mycket.'],
     '– Den här processorn har åtta kärnor, så datorn kan göra många saker samtidigt, säger han.', 'コアが8つあるので、{同時|どうじ}にたくさんのことができます。'),
  tf('q4', 'inference', 'Det gör inget för Yuki att datorn inte kan spela cd-skivor.', True,
     'Yuki lyssnar ändå bara på musik i mobilen.', 'ユキは{音楽|おんがく}をスマホでしか{聞|き}かないので、CDが{使|つか}えなくても{困|こま}りません。'),
  tf('q5', 'detail', 'Yuki måste köpa en ny dator om några år när minnet inte räcker.', False,
     '– Om några år kan du uppgradera minnet, säger Jonas.', '{数年後|すうねんご}には、メモリをアップグレードできるとヨナスは{言|い}っています。'),
 ])
conv = ('Ni pratar om datorer och om hur ni sparar era filer.',
 ['Vad är viktigast för dig när du köper en dator eller en mobil?', 'Hur mycket lagringsutrymme behöver du? Varför?',
  'Har du kvar några cd-skivor eller USB-minnen hemma?', 'Har du någon gång uppgraderat en dator i stället för att köpa en ny?'])
v2(245, 'datorns-delar-och-lagring', 'Datorns delar och lagring', 'パソコンの{部品|ぶひん}と{保存|ほぞん}',
   'Lär dig fråga och berätta om en dators delar och lagring när du köper en dator och förstå vad säljaren förklarar.',
   'パソコンを{買|か}うときに、{部品|ぶひん}や{保存容量|ほぞんようりょう}について{質問|しつもん}したり{話|はな}したりでき、{店員|てんいん}の{説明|せつめい}がわかるようになります。',
   'B1', reading, conv, tags=['datorer', 'teknik', 'hårdvara'],
   factSources=[('Processorn räknar och styr datorn, och en processor kan ha flera kärnor som arbetar samtidigt.', 'Nationalencyklopedin, uppslagen ”dator” och ”processor”', 'aldrig')])
