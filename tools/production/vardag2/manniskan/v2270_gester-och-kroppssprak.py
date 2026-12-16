import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Kroppsspråk i olika länder', [
 'I Yukis svenskklass pratar man om kroppsspråk. Läraren Lars säger att samma gest kan betyda olika saker i olika länder.',
 'Yuki berättar att man ofta bugar i Japan när man träffar någon. I Sverige brukar man skaka hand i stället, och många tycker att ett fast handslag är viktigt. Man ska också ha ögonkontakt när man pratar, säger Lars.',
 'Oskar visar hur man skakar på huvudet när man menar nej. Sedan visar han hur man rycker på axlarna. – Det betyder att jag inte vet, säger han.',
 'När man säger hej då på långt avstånd kan man vinka. Om man vill att någon ska se en i en folkmassa, kan man vifta med armarna. Lars gestikulerar mycket när han förklarar, och alla skrattar när han nästan slår ner en kopp från bordet.',
 'Till sist frågar Lars vad det betyder om någon står och korsar armarna. – Att personen inte vill lyssna, säger Yuki. – Kanske, svarar Lars, men det kan också betyda att den bara fryser.'],
 [ch('q1', 'detail', 'Vad gör man ofta i Japan när man träffar någon?', ['Bugar', 'Skakar hand', 'Vinkar', 'Korsar armarna'],
     'Yuki berättar att man ofta bugar i Japan när man träffar någon.', '{日本|にほん}では{人|ひと}に{会|あ}うとき、よくお{辞儀|じぎ}をします。'),
  ch('q2', 'usage', 'Vad vill Oskar visa när han rycker på axlarna?', ['Att han inte vet', 'Att han säger nej', 'Att han fryser', 'Att han är glad'],
     '– Det betyder att jag inte vet, säger han.', '{肩|かた}をすくめるのは「わからない」という{意味|いみ}です。'),
  ch('q3', 'usage', 'Vad kan man göra om man vill att någon ska se en i en folkmassa?', ['Vifta med armarna', 'Skaka på huvudet', 'Korsa armarna', 'Rycka på axlarna'],
     'Om man vill att någon ska se en i en folkmassa, kan man vifta med armarna.', '{人混|ひとご}みで{気|き}づいてもらいたいときは、{腕|うで}を{振|ふ}ります。'),
  tf('q4', 'detail', 'Lars använder nästan inte händerna när han pratar.', False,
     'Lars gestikulerar mycket när han förklarar, och alla skrattar när han nästan slår ner en kopp från bordet.', 'ラーシュは{説明|せつめい}するとき、{身振|みぶ}り{手振|てぶ}りが{大|おお}きいです。'),
  tf('q5', 'inference', 'Enligt Lars kan korsade armar betyda olika saker.', True,
     '– Kanske, svarar Lars, men det kan också betyda att den bara fryser.', '{腕|うで}を{組|く}むのは、{聞|き}きたくないという{意味|いみ}のこともあれば、ただ{寒|さむ}いだけのこともあります。'),
 ])
conv = ('Ni pratar om kroppsspråk och gester i olika länder.',
 ['Hur hälsar man på någon i ditt land?', 'Gestikulerar du mycket när du pratar?',
  'Vilka gester betyder olika saker i Sverige och i ditt land?', 'Är det svårt för dig att ha ögonkontakt med någon du inte känner?'])
v2(270, 'gester-och-kroppssprak', 'Gester och kroppsspråk', 'ジェスチャーとボディーランゲージ',
   'Lär dig prata om hur man visar saker med kroppen och om gester som kan betyda olika saker i olika länder.',
   '{体|からだ}で{気持|きも}ちを{表|あらわ}す{方法|ほうほう}や、{国|くに}によって{意味|いみ}が{違|ちが}うジェスチャーについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kommunikation', 'kultur', 'kropp'])
