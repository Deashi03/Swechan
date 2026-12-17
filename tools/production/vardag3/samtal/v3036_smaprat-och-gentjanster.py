import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Fika, tystnad och en flytt', [
 'Yuki har bott i Sverige i ett år. I början tyckte hon att svenskarna var tysta. På fikat på jobbet var det ofta en pinsam tystnad, tyckte hon. Men hennes kollega Anna sa: – Det är en kulturskillnad. Här är det helt okej att vara tyst en stund.',
 'Nu vet Yuki vad man pratar om på fikat: vädret, helgen och semestern. Det blir ett ganska ytligt samtal, men det är trevligt. Lön är däremot ett känsligt ämne. Och skvaller om kollegor tycker Anna inte om.',
 'En kollega, Per, kan prata på i en halvtimme om sin båt. Yuki lyssnar och nickar. Hon har lärt sig att man inte måste säga så mycket själv.',
 'En dag behövde Yuki hjälp. Hon skulle flytta och hade ingen bil. Hon frågade Anna: – Kan du hjälpa mig att flytta på lördag, om det inte är för mycket begärt? – Med nöje! svarade Anna. Anna blev glad att Yuki frågade.',
 'Efter flytten ville Yuki återgälda hjälpen. Hon bjöd Anna på japansk middag i sin nya lägenhet. – Det här är en gentjänst, sa Yuki. Anna skrattade: – Då hjälper jag dig gärna fler gånger!'],
 [ch('q1', 'detail', 'Vad tyckte Yuki om fikat på jobbet i början?', ['Det var ofta en pinsam tystnad.', 'Alla pratade om lön.', 'Det var för mycket skvaller.', 'Ingen drack kaffe.'],
     'På fikat på jobbet var det ofta en pinsam tystnad, tyckte hon.', '{最初|さいしょ}は、{職場|しょくば}のお{茶|ちゃ}の{時間|じかん}によく{気|き}まずい{沈黙|ちんもく}があると{感|かん}じていました。'),
  ch('q2', 'usage', 'Varför säger Yuki ”om det inte är för mycket begärt” till Anna?', ['Hon ber om en stor tjänst och vill vara artig.', 'Hon vill inte ha hjälp.', 'Hon är arg på Anna.', 'Hon vill betala Anna.'],
     'Hon skulle flytta och hade ingen bil.', '{引|ひ}っ{越|こ}しの{手伝|てつだ}いは{大|おお}きな{頼|たの}みごとなので、ていねいに「もしご{迷惑|めいわく}でなければ」と{言|い}っています。'),
  tf('q3', 'detail', 'Anna tycker om skvaller om kollegor.', False,
     'Och skvaller om kollegor tycker Anna inte om.', 'アンナは{同僚|どうりょう}についてのうわさ{話|ばなし}が{好|す}きではありません。'),
  tf('q4', 'inference', 'Anna ville gärna hjälpa Yuki.', True,
     'Anna blev glad att Yuki frågade.', 'アンナは「{喜|よろこ}んで」と{答|こた}え、ユキに{頼|たの}まれてうれしく{思|おも}いました。'),
  ch('q5', 'inference', 'Varför bjöd Yuki Anna på middag?', ['Hon ville göra något tillbaka för hjälpen.', 'Det var Annas födelsedag.', 'Anna var hungrig.', 'Yuki skulle flytta igen.'],
     'Efter flytten ville Yuki återgälda hjälpen.', '{引|ひ}っ{越|こ}しを{手伝|てつだ}ってもらったお{返|かえ}しをしたかったからです。')])
conv = ('Ni pratar om småprat med kollegor och om att be om och ge tillbaka tjänster.',
 ['Vad pratar man om på en fikapaus i ditt land?', 'Vilka ämnen är känsliga att prata om med en kollega?',
  'Hur ber du en vän om en stor tjänst?', 'Hur brukar du göra en gentjänst när någon har hjälpt dig?'])
v3(36, 'smaprat-och-gentjanster', 'Småprat och gentjänster', '{雑談|ざつだん}とお{返|かえ}し',
   'Lär dig småprata med kollegor, undvika känsliga ämnen och be artigt om en tjänst och tacka genom att ge något tillbaka.',
   '{同僚|どうりょう}と{雑談|ざつだん}をし、デリケートな{話題|わだい}を{避|さ}け、ていねいに{頼|たの}みごとをして、お{返|かえ}しで{感謝|かんしゃ}を{示|しめ}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'samtal', 'artighet'])
