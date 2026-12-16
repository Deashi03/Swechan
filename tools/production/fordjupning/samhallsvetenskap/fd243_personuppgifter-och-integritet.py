import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vem vet vad om dig?', [
 'Gymmet, banken, skolan och vården har alla uppgifter om dig. Den som bestämmer varför och hur uppgifterna ska användas är personuppgiftsansvarig. Det är oftast ett företag, en förening eller en myndighet. Det är dit du ska vända dig om du vill veta vilka uppgifter som finns om dig.',
 'Enligt dataskyddsförordningen, som gäller i hela EU, har du flera rättigheter. En av dem kallas ofta rätten att bli bortglömd. Den betyder att du kan kräva att ett företag tar bort dina uppgifter, till exempel när du har slutat vara kund. Men rätten gäller inte uppgifter som företaget måste spara enligt lag. Vissa uppgifter har ett särskilt starkt skydd. Det gäller känsliga personuppgifter, till exempel om hälsa, religion och politiska åsikter.',
 'Det kan vara integritetskränkande att samla in mycket mer uppgifter än man behöver, att läsa någons mejl eller att filma en granne. Kamerabevakning i en butik eller på en station är tillåten om den behövs, men det måste finnas en skylt om den. Den som tycker att uppgifter behandlas fel kan klaga hos Integritetsskyddsmyndigheten, som kan ge företag mycket höga böter.',
 'Hos myndigheterna gäller också sekretess för många uppgifter. Men ibland finns det en sekretessbrytande regel, som gör att en hemlig uppgift ändå får lämnas ut, till exempel till polisen vid vissa allvarliga brott. Den som arbetar i skolan, vården eller socialtjänsten har dessutom anmälningsplikt. Om man tror att ett barn far illa måste man kontakta socialtjänsten, även om man annars har tystnadsplikt.',
 'Vissa personer behöver extra skydd, till exempel den som har flytt från en partner som har slagit henne. De kan få skyddad identitet. Det vanligaste sättet är en sekretessmarkering hos Skatteverket. Då kontrolleras alla som vill ha uppgifter om personen, till exempel adressen, och personen kan få sin post via Skatteverket.'],
 [ch('q1', 'detail', 'Vart kan man vända sig om ett företag behandlar ens uppgifter fel?', ['Till Integritetsskyddsmyndigheten', 'Till socialtjänsten', 'Till Skatteverket', 'Till gymmet'],
     'Den som tycker att uppgifter behandlas fel kan klaga hos Integritetsskyddsmyndigheten, som kan ge företag mycket höga böter.', '{個人情報|こじんじょうほう}の{扱|あつか}いがおかしいと{思|おも}ったら、プライバシー{保護庁|ほごちょう}に{苦情|くじょう}を{申|もう}し{立|た}てられます。'),
  tf('q2', 'detail', 'Rätten att bli bortglömd gäller alla uppgifter, även sådana som måste sparas enligt lag.', False,
     'Men rätten gäller inte uppgifter som företaget måste spara enligt lag.', '{法律|ほうりつ}で{保存|ほぞん}しなければならない{情報|じょうほう}には、この{権利|けんり}は{適用|てきよう}されません。'),
  ch('q3', 'usage', 'Vilket exempel är känsliga personuppgifter?', ['Uppgifter om en persons hälsa', 'En persons skostorlek', 'Ett gyms öppettider', 'Priset på ett medlemskap'],
     'Det gäller känsliga personuppgifter, till exempel om hälsa, religion och politiska åsikter.', '{健康|けんこう}、{宗教|しゅうきょう}、{政治的|せいじてき}な{意見|いけん}などは{要配慮個人情報|ようはいりょこじんじょうほう}です。'),
  tf('q4', 'inference', 'En lärare som tror att ett barn far illa måste berätta det för socialtjänsten.', True,
     'Om man tror att ett barn far illa måste man kontakta socialtjänsten, även om man annars har tystnadsplikt.', '{子|こ}どもがつらい{目|め}にあっていると{思|おも}ったら、{守秘義務|しゅひぎむ}があっても{社会福祉|しゃかいふくし}サービスに{知|し}らせなければなりません。'),
  ch('q5', 'inference', 'Varför kan en person med sekretessmarkering få sin post via Skatteverket?', ['Så att ingen ska få veta var hon bor', 'Så att posten kommer snabbare', 'För att hon har anmälningsplikt', 'För att hon är personuppgiftsansvarig'],
     'Då kontrolleras alla som vill ha uppgifter om personen, till exempel adressen, och personen kan få sin post via Skatteverket.', '{住所|じゅうしょ}などを{知|し}ろうとする{人|ひと}はすべて{確認|かくにん}され、{郵便|ゆうびん}も{税務署|ぜいむしょ}を{通|とお}して{届|とど}きます。')])
conv = ('Ni pratar om personuppgifter och privatliv.',
 ['Vilka företag tror du har mest uppgifter om dig?', 'Är kamerabevakning på stationer bra eller integritetskränkande? Varför?',
  'Har du någon gång bett ett företag att ta bort dina uppgifter?', 'Hur skyddas personuppgifter i Japan, jämfört med i EU?'])
fd(243, 'personuppgifter-och-integritet', 'Personuppgifter och integritet', '{個人情報|こじんじょうほう}とプライバシー',
   'Lär dig förstå vilka rättigheter du har när andra behandlar dina uppgifter, och när hemliga uppgifter ändå får eller måste lämnas ut.',
   '{他人|たにん}があなたの{情報|じょうほう}を{扱|あつか}うときにどんな{権利|けんり}があるか、そして{秘密|ひみつ}の{情報|じょうほう}でもいつ{渡|わた}してよいか、{渡|わた}さなければならないかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
