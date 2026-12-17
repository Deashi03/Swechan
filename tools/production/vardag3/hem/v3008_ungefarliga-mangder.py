import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Farmors recept', [
 'Farmor skriver aldrig exakta mått i sina recept. – En nypa salt, en skvätt mjölk och en klick smör, säger hon när Aiko frågar hur hon lagar sin potatissoppa.',
 '– Men hur mycket potatis ska jag ha? frågar Aiko. – En hel del, svarar farmor. Det beror på hur många som ska äta. Du får känna efter själv.',
 'Aiko lagar soppan, och den blir en aning för salt. Farmor smakar och skrattar. – Den är god ändå. Lägg i en gnutta peppar till, så blir den perfekt.',
 'På lördagen har familjen fika för grannarna. Erik köper bullar i affären. De kostar tolv kronor styck, och han köper trettio. Ett par grannar har redan sagt att de kommer.',
 'Medan Erik dukar tar Leo en handfull kakor från tallriken innan någon ser det.',
 'Till slut kommer bara ett fåtal grannar, och de äter inte ens hälften av bullarna. – Nu har vi bullar i en vecka, skrattar Aiko.'],
 [ch('q1', 'detail', 'Hur skriver farmor sina recept?', ['Utan exakta mått', 'Med gram och deciliter', 'På engelska', 'Hon skriver inga recept'],
     'Farmor skriver aldrig exakta mått i sina recept.', 'おばあさんはレシピに{正確|せいかく}な{分量|ぶんりょう}を{書|か}きません。'),
  ch('q2', 'usage', 'Vad lägger man oftast i ”en klick” av?', ['Något mjukt, som smör', 'Något flytande, som mjölk', 'Salt', 'Bullar'],
     '– En nypa salt, en skvätt mjölk och en klick smör, säger hon när Aiko frågar hur hon lagar sin potatissoppa.', '「en klick」はバターのような{柔|やわ}らかいもの、「en skvätt」は{牛乳|ぎゅうにゅう}のような{液体|えきたい}、「en nypa」は{塩|しお}に{使|つか}います。'),
  tf('q3', 'detail', 'Soppan blir alldeles för söt.', False,
     'Aiko lagar soppan, och den blir en aning för salt.', 'スープは{甘|あま}すぎるのではなく、ちょっと{塩辛|しおから}すぎます。'),
  ch('q4', 'detail', 'Vad gör Leo när Erik dukar?', ['Tar en handfull kakor', 'Bakar bullar', 'Lagar soppa', 'Köper bullar'],
     'Medan Erik dukar tar Leo en handfull kakor från tallriken innan någon ser det.', 'レオは、{誰|だれ}にも{見|み}られないうちにクッキーをひとつかみ{取|と}ります。'),
  tf('q5', 'inference', 'Erik köpte för många bullar.', True,
     'Till slut kommer bara ett fåtal grannar, och de äter inte ens hälften av bullarna.', '{来|き}た{近所|きんじょ}の{人|ひと}はわずかで、パンを{半分|はんぶん}も{食|た}べなかったので、{買|か}いすぎでした。')])
conv = ('Ni pratar om ungefärliga mängder: i recept, när man handlar och när man gissar hur mycket något är.',
 ['Följer du recept exakt eller tar du ungefär?', 'Hur säger man ”en nypa salt” på japanska?',
  'Tar du en skvätt mjölk i kaffet?', 'Har du köpt för mycket mat någon gång?'])
v3(8, 'ungefarliga-mangder', 'Ungefärliga mängder', 'おおよその{量|りょう}',
   'Lär dig säga ungefär hur mycket eller hur många det är, både i recept och när du räknar och uppskattar.',
   'レシピの{中|なか}や、{数|かず}を{数|かぞ}えたり{見積|みつ}もったりするときに、だいたいどのくらいの{量|りょう}や{数|かず}かを{言|い}えるようになります。',
   'B1', reading, conv, tags=['mått'])
