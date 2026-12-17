import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.inkorg.1', defSv='Den mapp i e-posten där de nya mejlen som man får hamnar.',
    defJa='メールで、{受|う}け{取|と}った{新|あたら}しいメールが{入|はい}るフォルダー。')
fix('s.mejla.1', usageNote={'sv': 'Språkrådet tycker att man ska skriva mejla med j.',
                            'ja': 'スウェーデン{語|ご}{評議会|ひょうぎかい}（Språkrådet）は、j を{使|つか}って「mejla」と{書|か}くようにすすめています。'})

reading = ('Ett nytt jobb och en ny inkorg', [
 'Lisa har just börjat jobba på ett kontor i Västerås. Nästan all information på jobbet kommer via e-post, så första dagen får hon en e-postadress. Den består av hennes namn, ett snabel-a och företagets namn.',
 'Redan efter en timme har hon tolv olästa mejl i inkorgen. Det mesta är information om möten och rutiner. Hon ser vem som är avsändare och läser ämnesraden först, så att hon vet vilka mejl som är viktigast.',
 'Chefen ber Lisa mejla ett schema till hela gruppen. Lisa skriver ett utkast, bifogar schemat som en bilaga och lägger till alla kollegor som mottagare. Sedan skickar hon mejlet.',
 'Snart kommer svaren. En kollega svarar alla och skriver bara ”Tack!”. Nu får tio personer ett mejl som de inte behöver. Lisa bestämmer sig för att bara svara den som skrev, när ett svar inte gäller alla. Sedan högerklickar hon på ett mejl om lunch och skickar det vidare till en ny kollega som inte fick det.',
 'På eftermiddagen saknar Lisa ett mejl från Försäkringskassan. Hon hittar det i skräpposten. Innan hon går hem gör hon en signatur med sitt namn och telefonnummer.',
 ], [
  ch('q1', 'detail', 'Vad består Lisas e-postadress av?', ['Hennes namn, ett snabel-a och företagets namn', 'Hennes telefonnummer och ett snabel-a', 'Chefens namn och företagets namn', 'Bara hennes förnamn'],
     'Den består av hennes namn, ett snabel-a och företagets namn.', 'アドレスは、{彼女|かのじょ}の{名前|なまえ}、アットマーク、{会社|かいしゃ}の{名前|なまえ}でできています。'),
  ch('q2', 'detail', 'Vad läser Lisa först i varje mejl?', ['Ämnesraden', 'Signaturen', 'Bilagan', 'Hela texten'],
     'Hon ser vem som är avsändare och läser ämnesraden först, så att hon vet vilka mejl som är viktigast.', 'どのメールが{大事|だいじ}かわかるように、まず{件名|けんめい}を{読|よ}みます。'),
  ch('q3', 'usage', 'Varför är det inte bra att kollegan svarar alla?', ['Tio personer får ett mejl som de inte behöver.', 'Chefen får inte svaret.', 'Mejlet hamnar i skräpposten.', 'Bilagan försvinner.'],
     'Nu får tio personer ett mejl som de inte behöver.', '{全員|ぜんいん}に{返信|へんしん}したので、{必要|ひつよう}のない10{人|にん}にもメールが{届|とど}いてしまいます。'),
  tf('q4', 'detail', 'Mejlet från Försäkringskassan låg i skräpposten.', True,
     'Hon hittar det i skräpposten.', 'リサはそのメールを{迷惑|めいわく}メールのフォルダーで{見|み}つけます。'),
  tf('q5', 'inference', 'Lisa vill att mottagarna ska kunna ringa henne.', True,
     'Innan hon går hem gör hon en signatur med sitt namn och telefonnummer.', 'リサは{署名|しょめい}に{電話番号|でんわばんごう}を{入|い}れたので、{受信者|じゅしんしゃ}が{電話|でんわ}をかけられます。'),
 ])
conv = ('Ni pratar om hur ni använder e-post på jobbet, i skolan och privat.',
 ['Hur många olästa mejl har du i inkorgen just nu?', 'Vad skriver du på ämnesraden när du mejlar en lärare eller en chef?',
  'Har du någon gång svarat alla av misstag? Vad hände?', 'Hur ofta tittar du i skräpposten?'])
v2(48, 'e-post-och-inkorg', 'E-post och inkorg', 'Eメールと{受信|じゅしん}トレイ',
   'Lär dig skicka, svara på och sortera mejl på jobbet och förstå vanliga ord i ett e-postprogram.',
   '{職場|しょくば}でメールを{送|おく}ったり、{返信|へんしん}したり、{整理|せいり}したりできるようになり、メールソフトのよく{使|つか}われる{言葉|ことば}がわかるようになります。',
   'B1', reading, conv, tags=['datorer', 'internet', 'e-post'],
   factSources=[('Språkrådet rekommenderar stavningen mejl och mejla.', 'Språkrådet, Språkrådets frågelåda (mejl)', 'aldrig')])
