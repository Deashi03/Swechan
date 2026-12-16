import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.blåljus.1', defSv='De blå lamporna som blinkar på ambulanser, brandbilar och polisbilar.', defJa='{救急車|きゅうきゅうしゃ}・{消防車|しょうぼうしゃ}・パトカーの、{点滅|てんめつ}する{青|あお}いライト。')
fix('s.larmoperatör.1', explanation={'sv': 'En larmoperatör är den person som svarar i telefonen när man ringer 112. Hon eller han ställer frågor om vad som har hänt, var det har hänt och hur många som är skadade. Sedan skickar larmoperatören ambulans, brandkår eller polis. Larmoperatören kan också berätta hur man ska hjälpa den som är skadad medan man väntar.',
 'ja': '「larmoperatör」は、112に{電話|でんわ}したときに{応答|おうとう}する{人|ひと}です。{何|なに}が{起|お}きたか、どこで{起|お}きたか、{何人|なんにん}けがをしているかを{質問|しつもん}し、そのあと{救急車|きゅうきゅうしゃ}・{消防|しょうぼう}・{警察|けいさつ}を{送|おく}ります。{待|ま}っている{間|あいだ}に、けがをした{人|ひと}をどう{助|たす}ければいいか{教|おし}えてくれることもあります。'})

reading = ('Ett nödsamtal', [
 'På vägen hem ser Elin att en bil har kört av vägen. En man sitter kvar i bilen och blöder. Elin ringer 112. Det är hennes första nödsamtal.',
 '– SOS Alarm, vad har hänt? säger en larmoperatör. Elin berättar och svarar på frågorna. – Du ska inte lägga på, säger larmoperatören. Håll linjen, hjälpen är på väg.',
 'Larmoperatören skickar en ambulans och räddningstjänsten. Mannen sitter fast, så brandkåren behöver hjälpa honom ut ur bilen.',
 'Efter några minuter hör Elin en siren och ser blåljus. Det är en utryckning med tre bilar. Ambulanspersonalen tar hand om mannen. Han är svårt skadad, så en ambulanshelikopter kommer också.',
 'Polisen ställer frågor till Elin på olycksplatsen. – Bra att du ringde direkt, säger polisen.',
 'Hemma berättar Elin om det för sin sambo. Han påminner om att man bara ska ringa 112 i ett nödläge. Om det inte är bråttom kan man ringa 1177 för råd om vård.'],
 [ch('q1', 'detail', 'Vad ser Elin på vägen hem?', ['En bil som har kört av vägen', 'En brand', 'Någon som har ramlat', 'En hund som är skadad'],
     'På vägen hem ser Elin att en bil har kört av vägen.', '{帰|かえ}り{道|みち}で、{道路|どうろ}から{外|はず}れた{車|くるま}を{見|み}ます。'),
  ch('q2', 'usage', 'Vad betyder det när larmoperatören säger ”Håll linjen”?', ['Att Elin inte ska lägga på', 'Att Elin ska ringa igen senare', 'Att Elin ska åka hem', 'Att Elin ska ta en bild'],
     '– Du ska inte lägga på, säger larmoperatören.', '「hålla linjen」は、{電話|でんわ}を{切|き}らずに{待|ま}つという{意味|いみ}です。'),
  tf('q3', 'detail', 'Bara en ambulans kommer.', False,
     'Det är en utryckning med tre bilar.', '3{台|だい}の{車|くるま}が{出動|しゅつどう}し、ヘリコプターも{来|き}ます。'),
  ch('q4', 'detail', 'Varför behövs brandkåren?', ['Mannen sitter fast i bilen', 'Bilen brinner', 'Det regnar', 'Polisen bad om det'],
     'Mannen sitter fast, så brandkåren behöver hjälpa honom ut ur bilen.', '{男性|だんせい}が{車|くるま}から{出|で}られないので、{消防隊|しょうぼうたい}が{助|たす}け{出|だ}します。'),
  tf('q5', 'inference', 'Elin gjorde rätt.', True,
     '– Bra att du ringde direkt, säger polisen.', '{警察|けいさつ}は、すぐに{電話|でんわ}してよかったと{言|い}っています。'),
 ])
conv = ('Ni pratar om vad man gör när man ser en olycka.',
 ['Har du någon gång ringt ett nödsamtal?', 'Vilket nummer ringer man i Japan vid en olycka eller brand?',
  'Vad ska man berätta för larmoperatören?', 'När ska man ringa 1177 i stället för 112?'])
v2(248, 'ringa-112-vid-en-olycka', 'Ringa 112 vid en olycka', '{事故|じこ}のときに112に{電話|でんわ}する',
   'Lär dig vad som händer när man ringer 112 och vad man ska säga till larmoperatören vid en olycka.',
   '112に{電話|でんわ}すると{何|なに}が{起|お}こるか、{事故|じこ}のときに{通信指令員|つうしんしれいいん}に{何|なに}を{伝|つた}えればいいかがわかるようになります。',
   'B1', reading, conv, tags=['samhälle', 'säkerhet', 'vård'])
