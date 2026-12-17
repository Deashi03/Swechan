import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Propeller eller jetmotor?', [
 'Ett flygplan behöver en kraft som drar eller trycker det framåt. I de första flygplanen kom kraften från en propeller, alltså två eller flera blad som snurrar fort på en axel. Bladen fungerar ungefär som små vingar: de trycker luften bakåt, och då rör sig planet framåt. Ett propellerflygplan är därför ett plan som drivs av en eller flera propellrar.',
 'Små propellerflygplan har oftast en kolvmotor. Den fungerar ungefär som motorn i en bil: kolvar rör sig upp och ner i cylindrar, och kraften får propellern att snurra. Större propellerflygplan har i stället en turbopropmotor. Den liknar en jetmotor, men det mesta av kraften går till propellern och inte till strålen bakåt.',
 'Ett jetplan flyger fortare och högre än ett propellerflygplan. Vissa stridsflygplan kan till och med flyga i överljudsfart, alltså fortare än ljudet. På korta sträckor är propellerflygplan ändå ofta bättre, eftersom de drar mindre flygbränsle. Därför används de mycket på linjer mellan mindre städer.',
 'Många som vill lära sig att flyga börjar i en flygklubb. Medlemmarna delar på klubbens småflygplan, och erfarna piloter lär ut hur man gör. För att få flyga ett plan själv måste man ta flygcertifikat, på samma sätt som man tar körkort för att köra bil. Man läser teori och flyger med en lärare, och till slut gör man ett prov i luften.',
 'Ett småflygplan med en kolvmotor är bra att lära sig på. Det flyger långsamt och tål små fel. Den som har certifikat kan sedan flyga på fritiden, och den som vill göra det till sitt yrke kan läsa vidare.'],
 [ch('q1', 'detail', 'Vilken motor har små propellerflygplan oftast?', ['En kolvmotor', 'En turbopropmotor', 'En jetmotor', 'En elmotor'],
     'Små propellerflygplan har oftast en kolvmotor.', '{小|ちい}さなプロペラ{機|き}には、たいていピストンエンジンがついています。'),
  tf('q2', 'detail', 'I en turbopropmotor går det mesta av kraften till strålen bakåt.', False,
     'Den liknar en jetmotor, men det mesta av kraften går till propellern och inte till strålen bakåt.', 'ターボプロップエンジンでは、{力|ちから}のほとんどは{後|うし}ろへの{噴流|ふんりゅう}ではなく、プロペラに{使|つか}われます。'),
  ch('q3', 'inference', 'Varför flyger man ofta propellerflygplan mellan mindre städer?', ['De drar mindre bränsle på korta sträckor', 'De flyger i överljudsfart', 'De flyger högre än jetplan', 'De behöver ingen pilot'],
     'På korta sträckor är propellerflygplan ändå ofta bättre, eftersom de drar mindre flygbränsle.', '{短|みじか}い{距離|きょり}では、プロペラ{機|き}のほうが{航空燃料|こうくうねんりょう}が{少|すく}なくてすむからです。'),
  ch('q4', 'usage', 'Vilket uttryck är rätt?', ['Ta flygcertifikat', 'Göra flygcertifikat', 'Köra flygcertifikat', 'Läsa flygcertifikat'],
     'För att få flyga ett plan själv måste man ta flygcertifikat, på samma sätt som man tar körkort för att köra bil.', '「körkort（{運転免許|うんてんめんきょ}）」と{同|おな}じように、「ta flygcertifikat」と{言|い}います。'),
  tf('q5', 'inference', 'I en flygklubb har varje medlem ett eget plan.', False,
     'Medlemmarna delar på klubbens småflygplan, och erfarna piloter lär ut hur man gör.', 'メンバーはクラブの{小型機|こがたき}を{共同|きょうどう}で{使|つか}うので、{一人|ひとり}ひとりが{自分|じぶん}の{飛行機|ひこうき}を{持|も}っているわけではありません。')])
conv = ('Ni pratar om olika sorters flygplan och om att flyga som hobby.',
 ['Har du flugit med ett propellerflygplan? Hur kändes det jämfört med ett jetplan?', 'Skulle du vilja ta flygcertifikat? Varför eller varför inte?',
  'Varför tror du att det inte finns några passagerarplan som flyger i överljudsfart i dag?', 'Vilka hobbyer kräver ett certifikat eller ett prov i ditt land?'])
fd(309, 'propellerflygplan', 'Propellerflygplan', 'プロペラ{機|き}',
   'Lär dig förklara hur ett propellerflygplan drivs framåt, jämföra olika flygmotorer och berätta hur man lär sig att flyga i en klubb.',
   'プロペラ{機|き}がどのように{前|まえ}へ{進|すす}むかを{説明|せつめい}し、いろいろな{航空|こうくう}エンジンを{比|くら}べ、クラブで{操縦|そうじゅう}を{習|なら}う{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['flyg', 'teknik'])
