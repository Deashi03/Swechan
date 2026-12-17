import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En natt på hotell i Göteborg', [
 'Per och Lisa ska på en konsert i Göteborg med sin dotter Elsa, som är sju år. De har inte bokat något hotell, så de går in på ett hotell nära stationen.',
 '– Hej! Har ni några lediga rum i natt? frågar Per i receptionen. Receptionisten tittar i datorn. – Vi har ett enkelrum och ett tvåbäddsrum kvar, säger hon. Alla dubbelrum är tyvärr bokade. Sedan har vi förstås sviten, men den är ganska dyr.',
 'Per och Lisa skrattar. – Nej, sviten behöver vi inte, säger Lisa. Vi tar tvåbäddsrummet. Kan vi få en extrasäng till vår dotter? – Självklart, säger receptionisten. Jag ber någon ställa in den i rummet.',
 'Hon ger dem två nyckelkort. Hotellrummet ligger på femte våningen. När Elsa försöker öppna dörren händer ingenting. Nyckelkortet fungerar inte.',
 'Per går ner till receptionen igen. – Förlåt, säger receptionisten och gör i ordning ett nytt kort. Nu går dörren upp. Elsa springer in och hoppar på extrasängen. – Det här är bästa rummet i hela världen! säger hon.'],
 [ch('q1', 'detail', 'Vilka rum har hotellet kvar?', ['Ett enkelrum, ett tvåbäddsrum och sviten', 'Bara dubbelrum', 'Bara sviten', 'Inga rum alls'],
     '– Vi har ett enkelrum och ett tvåbäddsrum kvar, säger hon.', 'ホテルにはシングルルームとツインルーム、それにスイートルームが{残|のこ}っています。'),
  ch('q2', 'inference', 'Varför tar Per och Lisa inte sviten?', ['Den är för dyr och de behöver den inte.', 'Den är redan bokad.', 'Den har ingen säng för Elsa.', 'Den ligger för högt upp.'],
     'Sedan har vi förstås sviten, men den är ganska dyr.', 'スイートルームは{高|たか}く、{家族|かぞく}には{必要|ひつよう}ないからです。'),
  ch('q3', 'usage', 'Varför ber Lisa om en extrasäng?', ['Elsa behöver en egen säng.', 'Sängarna är för små.', 'Per vill sova ensam.', 'Rummet har inga sängar.'],
     'Kan vi få en extrasäng till vår dotter?', '{娘|むすめ}のエルサのベッドが{必要|ひつよう}なので、エキストラベッドを{頼|たの}みます。'),
  tf('q4', 'detail', 'Dörren går upp med det första nyckelkortet.', False,
     'Nyckelkortet fungerar inte.', '{最初|さいしょ}のカードキーは{使|つか}えませんでした。'),
  tf('q5', 'inference', 'Elsa är mycket nöjd med rummet.', True,
     '– Det här är bästa rummet i hela världen! säger hon.', 'エルサは「{世界|せかい}でいちばんの{部屋|へや}」と{言|い}っているので、とても{満足|まんぞく}しています。')])
conv = ('Ni pratar om att bo på hotell.',
 ['Vilket slags hotellrum brukar du boka?', 'Har du bott i en svit någon gång? Hur var det?', 'Vad gör du om något inte fungerar i hotellrummet?', 'Vad är skillnaden mellan hotell i Japan och i Sverige?'])
v3(158, 'hotellrum-och-reception', 'Hotellrum och reception', 'ホテルの{部屋|へや}とフロント',
   'Lär dig fråga efter ett ledigt rum, välja rätt slags hotellrum och be receptionen om hjälp när något inte fungerar.',
   '{空室|くうしつ}を{尋|たず}ね、{合|あ}う{種類|しゅるい}のホテルの{部屋|へや}を{選|えら}んで、{何|なに}かがうまくいかないときにフロントに{助|たす}けを{頼|たの}めるようになります。',
   'A2', reading, conv, tags=['vardag', 'resor', 'hotell'])
