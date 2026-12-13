import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.du-reformen.1',
    synonyms=[{'senseId': 's.tilltala.1', 'relation': 'related'}, {'senseId': 's.hierarki.1', 'relation': 'related'}],
    explanation={'sv': 'Du-reformen var ingen lag, utan en stor förändring i hur svenskar pratade med varandra. Förr använde man ofta titel och efternamn när man pratade med någon, till exempel ”Vill doktor Berg ha kaffe?”, och det tog tid och var svårt. I slutet av 1960-talet började nästan alla säga du i stället. Ett känt exempel är en hög chef i staten som 1967 sa att han skulle dua alla som arbetade hos honom. I dag är det ovanligt att nia någon.',
                 'ja': 'du-reformen（du {改革|かいかく}）は{法律|ほうりつ}ではなく、スウェーデン{人|じん}どうしの{話|はな}し{方|かた}の{大|おお}きな{変化|へんか}でした。{昔|むかし}は「ベリ{先生|せんせい}はコーヒーをお{飲|の}みになりますか」のように、{肩書|かたが}きと{名字|みょうじ}を{使|つか}って{人|ひと}に{話|はな}しかけることが{多|おお}く、{時間|じかん}がかかって{面倒|めんどう}でした。1960{年代|ねんだい}の{終|お}わりに、ほとんどの{人|ひと}が{代|か}わりに du を{使|つか}うようになりました。{有名|ゆうめい}な{例|れい}は、1967{年|ねん}に{部下|ぶか}{全員|ぜんいん}と du で{話|はな}すと{言|い}った{国|くに}の{役所|やくしょ}の{高|たか}い{地位|ちい}の{人|ひと}です。{今|いま}では ni で{話|はな}すのは{珍|めずら}しいことです。'},
    usageNote={'sv': 'Det gamla tilltalet visade tydligt vem som stod högre och vem som stod lägre. Efter du-reformen ville många att alla skulle vara jämlika, också i språket.',
               'ja': '{昔|むかし}の{呼|よ}び{方|かた}は、{誰|だれ}が{上|うえ}で{誰|だれ}が{下|した}かをはっきり{示|しめ}していました。du{改革|かいかく}のあと、{多|おお}くの{人|ひと}は{言葉|ことば}の{上|うえ}でもみんなが{平等|びょうどう}であることを{望|のぞ}みました。'})
reading = ('Naoko behöver hjälp', [
 'Naoko ska åka till Japan i två veckor. Hennes katt kan inte följa med, så hon behöver hjälp. Hon knackar på hos sin granne Olle, som är åttio år. – Förlåt att jag stör, säger hon. Har du en minut?',
 '– Jag undrar om du kan hjälpa mig med en sak, säger Naoko. Kan du tänka dig att ge min katt mat varje dag när jag är borta? – Självklart! svarar Olle. Jag tycker om katter.',
 'Först säger Naoko ni till Olle, för hon vill vara artig. Olle skrattar. – Säg du! Efter du-reformen säger nästan alla du i Sverige. När jag var ung var det annorlunda, men det är länge sedan.',
 'På jobbet frågar Naoko sin chef Simon: – Har du möjlighet att ta mina möten nästa vecka? – Visst, svarar Simon. Det vore snällt om du kunde skriva en lista över dem. – Skulle du kunna vänta till i morgon? frågar Naoko. Jag har inte tid i dag. – Det går bra.',
 'På kvällen ringer hon sin storebror i Osaka. – Kan du hämta mig på flygplatsen? frågar hon. Han svarar inte direkt. – Snälla! säger Naoko. – Okej, okej, säger han och skrattar. Men var snäll och ta med svensk choklad!'],
 [ch('q1', 'detail', 'Varför behöver Naoko hjälp av Olle?', ['Hennes katt kan inte följa med till Japan', 'Hon ska flytta', 'Hon är sjuk', 'Hon har inget kaffe'],
     'Hennes katt kan inte följa med, så hon behöver hjälp.', '{猫|ねこ}を{日本|にほん}に{連|つ}れて{行|い}けないので、{助|たす}けが{必要|ひつよう}です。'),
  ch('q2', 'usage', 'Hur visar Olle att han gärna hjälper Naoko?', ['Han säger självklart', 'Han säger snälla', 'Han säger förlåt att jag stör', 'Han säger det vore snällt'],
     '– Självklart! svarar Olle.', 'オッレは「もちろん！」と{答|こた}えて、{喜|よろこ}んで{手伝|てつだ}う{気持|きも}ちを{示|しめ}します。'),
  tf('q3', 'detail', 'Olle vill att Naoko ska säga ni till honom.', False,
     'Efter du-reformen säger nästan alla du i Sverige.', 'オッレは「duと{言|い}って！」と{言|い}います。du{改革|かいかく}のあと、スウェーデンではほとんどの{人|ひと}が du を{使|つか}います。'),
  ch('q4', 'usage', 'Varför frågar Naoko ”Kan du tänka dig …?” och inte ”Ge min katt mat”?', ['Hon ber om något stort och vet inte om Olle vill', 'Hon är arg på Olle', 'Hon vill ge en order', 'Hon förstår inte svenska'],
     'Kan du tänka dig att ge min katt mat varje dag när jag är borta?', '{毎日|まいにち}{猫|ねこ}にえさをやるのは{大|おお}きなお{願|ねが}いなので、{断|ことわ}ってもいいという{気持|きも}ちを{込|こ}めて{頼|たの}んでいます。'),
  tf('q5', 'inference', 'Naokos storebror vill ha något från Sverige.', True,
     'Men var snäll och ta med svensk choklad!', 'お{兄|にい}さんは「スウェーデンのチョコレートを{持|も}ってきてね」と{言|い}います。')])
conv = ('Du ska resa bort och behöver be en granne, en kollega eller en vän om hjälp.',
 ['Hur ber du om en stor tjänst på svenska?', 'När säger du snälla, och när säger du skulle du kunna?',
  'Vad tycker du om att alla säger du i Sverige?', 'Vad är lättare: att be om hjälp eller att säga nej när någon ber dig?'])
vd(97, 'be-nagon-om-hjalp', 'Be någon om hjälp', '{人|ひと}に{助|たす}けを{頼|たの}む',
   'Lär dig be om hjälp på olika artiga sätt, beroende på vem du pratar med och hur stor saken är.',
   '{相手|あいて}や{頼|たの}みごとの{大|おお}きさに{合|あ}わせて、いろいろな{丁寧|ていねい}な{言|い}い{方|かた}で{助|たす}けを{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['samtal', 'artighet'])
