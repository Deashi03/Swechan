import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Insyn i myndigheternas arbete', [
 'Offentlighetsprincipen betyder att alla har rätt att se hur staten och kommunerna arbetar. Sverige fick regler om det redan 1766, och de är en del av grundlagen. Principen gör att människor och journalister kan granska makten.',
 'En handling som inkommer till en myndighet, till exempel ett brev eller ett mejl, blir som huvudregel en allmän handling. Detsamma gäller en handling som myndigheten själv har upprättat, till exempel ett beslut eller ett protokoll, när den är klar. Myndigheten ska också arkivera handlingarna, så att man kan läsa dem även långt senare.',
 'På många myndigheter finns en registrator som tar emot post och mejl och skriver upp handlingarna i diariet. Den som vill läsa en handling kan ofta vända sig till registratorn. Man behöver inte säga vem man är eller varför man vill ha handlingen.',
 'Men allt är inte offentligt. Uppgifter om till exempel sjukdomar eller om barn kan vara sekretessbelagda. Därför måste myndigheten göra en sekretessprövning innan den lämnar ut en handling. Ofta är bara en del hemlig. Då maskar myndigheten de hemliga uppgifterna, så att de inte går att läsa, och lämnar ut resten. Den som röjer en hemlig uppgift kan dömas för brott.',
 'Offentlighetsprincipen skyddar också den som vill berätta. Den som arbetar på en myndighet och lämnar uppgifter till en journalist har ett meddelarskydd. Hen har rätt att vara anonym, och journalisten får inte avslöja vem det är. Dessutom finns ett efterforskningsförbud: en chef får inte försöka ta reda på vem som har ringt tidningen. Det finns dock vissa undantag, till exempel för de allra mest hemliga uppgifterna.'],
 [ch('q1', 'detail', 'När fick Sverige de första reglerna om offentlighet?', ['1766', '1809', '1974', '2018'],
     'Sverige fick regler om det redan 1766, och de är en del av grundlagen.', 'スウェーデンでは1766{年|ねん}にすでにその{規則|きそく}ができ、{今|いま}は{憲法|けんぽう}の{一部|いちぶ}です。'),
  tf('q2', 'detail', 'Man måste säga varför man vill läsa en allmän handling.', False,
     'Man behöver inte säga vem man är eller varför man vill ha handlingen.', '{名前|なまえ}や{理由|りゆう}を{言|い}う{必要|ひつよう}はありません。'),
  ch('q3', 'usage', 'Myndigheten gör några namn i en rapport svarta innan den lämnar ut den. Vad gör myndigheten?', ['Maskar uppgifterna', 'Arkiverar uppgifterna', 'Upprättar uppgifterna', 'Röjer uppgifterna'],
     'Då maskar myndigheten de hemliga uppgifterna, så att de inte går att läsa, och lämnar ut resten.', '{秘密|ひみつ}の{部分|ぶぶん}を{読|よ}めないように{覆|おお}うことを「maska」と{言|い}います。'),
  tf('q4', 'inference', 'En chef som frågar runt för att hitta den som har ringt tidningen bryter mot reglerna.', True,
     'Dessutom finns ett efterforskningsförbud: en chef får inte försöka ta reda på vem som har ringt tidningen.', '{上司|じょうし}は、{誰|だれ}が{新聞社|しんぶんしゃ}に{電話|でんわ}したかを{探|さぐ}ってはいけません。'),
  ch('q5', 'inference', 'Varför är offentlighetsprincipen viktig för demokratin, enligt texten?', ['Den gör att människor kan granska makten', 'Den gör alla uppgifter hemliga', 'Den gör att myndigheter slipper arkivera', 'Den ger journalister lön'],
     'Principen gör att människor och journalister kan granska makten.', 'この{原則|げんそく}によって、{人々|ひとびと}や{記者|きしゃ}は{権力|けんりょく}を{監視|かんし}できます。')])
conv = ('Ni pratar om insyn och hemligheter i samhället.',
 ['Vilken handling hos en myndighet skulle du vilja läsa? Varför?', 'Är det bra att alla får läsa myndigheternas mejl? Finns det risker?',
  'Hur fungerar insynen i myndigheter i Japan?', 'Skulle du våga berätta för en journalist om något fel på din arbetsplats?'])
fd(239, 'offentlighetsprincipen', 'Offentlighetsprincipen', '{情報公開|じょうほうこうかい}の{原則|げんそく}',
   'Lär dig förstå hur offentlighetsprincipen fungerar, hur man tar del av allmänna handlingar och vad som skyddar hemliga uppgifter och den som berättar.',
   '{情報公開|じょうほうこうかい}の{原則|げんそく}がどう{働|はたら}くか、{公文書|こうぶんしょ}をどう{見|み}られるか、そして{秘密|ひみつ}の{情報|じょうほう}と{情報提供者|じょうほうていきょうしゃ}がどう{守|まも}られるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'demokrati'])
