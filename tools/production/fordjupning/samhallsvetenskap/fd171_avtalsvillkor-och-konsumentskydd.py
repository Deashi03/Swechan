import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Den svagare parten', [
 'Den som köper ett mobilabonnemang, tecknar en försäkring eller tar ett lån får nästan alltid ett standardavtal. Företaget har skrivit avtalet i förväg, och alla kunder får samma avtalsvillkor. Kunden kan inte ändra villkoren, utan bara säga ja eller nej. Därför är det viktigt att läsa dem innan man skriver under.',
 'Om en part inte gör det som står i avtalet, till exempel inte betalar eller inte levererar i tid, är det ett avtalsbrott. Trots namnet är det inget som polisen arbetar med. Den andra parten kan i stället kräva ersättning eller avsluta avtalet.',
 'Avtalslagen är en gammal svensk lag från 1915 som fortfarande gäller. Den beskriver hur avtal blir till och när ett avtal är ogiltigt, till exempel om någon har skrivit under på grund av en lögn. En viktig regel gäller villkor som är oskäliga, alltså så orättvisa mot den ena parten att de inte är rimliga. Då kan en domstol jämka villkoret, till exempel sänka en avgift, eller bestämma att det inte ska gälla alls.',
 'En konsument som köper av en näringsidkare, alltså ett företag eller en person som säljer som sitt arbete, har dessutom ett särskilt starkt skydd. Tanken med konsumentskyddet är att konsumenten ofta vet mindre än företaget. Ett företag får därför inte ge konsumenten sämre villkor än lagen säger.',
 'Konsumentköplagen säger vad som gäller när en vara är trasig eller kommer för sent. Om en ny diskmaskin går sönder kan köparen kräva att affären lagar den eller ger henne en ny. Men lagen gäller bara när man köper av en näringsidkare. Den som köper en begagnad cykel av en privatperson har ett mycket svagare skydd.'],
 [ch('q1', 'detail', 'När kom avtalslagen?', ['1915', '1975', '1815', '2015'],
     'Avtalslagen är en gammal svensk lag från 1915 som fortfarande gäller.', '{契約法|けいやくほう}は1915{年|ねん}の{古|ふる}い{法律|ほうりつ}で、{今|いま}も{有効|ゆうこう}です。'),
  tf('q2', 'detail', 'Polisen utreder avtalsbrott.', False,
     'Trots namnet är det inget som polisen arbetar med.', '{名前|なまえ}に「brott（{犯罪|はんざい}）」とありますが、{警察|けいさつ}が{扱|あつか}うものではありません。'),
  ch('q3', 'usage', 'En domstol sänker en orimligt hög avgift i ett avtal. Vad gör domstolen med villkoret?', ['Jämkar det', 'Levererar det', 'Bryter det', 'Skriver under det'],
     'Då kan en domstol jämka villkoret, till exempel sänka en avgift, eller bestämma att det inte ska gälla alls.', '{裁判所|さいばんしょ}が{条件|じょうけん}を{妥当|だとう}なものに{変|か}えることを「jämka」と{言|い}います。'),
  tf('q4', 'inference', 'Den som köper en cykel av sin granne har samma skydd som den som köper i en butik.', False,
     'Den som köper en begagnad cykel av en privatperson har ett mycket svagare skydd.', '{個人|こじん}から{中古|ちゅうこ}の{自転車|じてんしゃ}を{買|か}った{人|ひと}は、ずっと{弱|よわ}い{保護|ほご}しか{受|う}けられません。'),
  ch('q5', 'inference', 'Varför är det viktigt att läsa ett standardavtal innan man skriver under?', ['Man kan inte ändra villkoren', 'Det är alltid ogiltigt', 'Det gäller bara näringsidkare', 'Polisen kontrollerar det'],
     'Kunden kan inte ändra villkoren, utan bara säga ja eller nej.', '{客|きゃく}は{条件|じょうけん}を{変|か}えられず、{受|う}け{入|い}れるか{断|ことわ}るかしかできません。')])
conv = ('Ni pratar om avtal och om att handla som konsument.',
 ['Brukar du läsa avtalsvillkoren innan du säger ja? Varför eller varför inte?', 'Har du köpt något som gick sönder? Vad gjorde du då?',
  'Är det rätt att konsumenter har ett starkare skydd än företag?', 'Hur skyddas konsumenter i Japan, tror du?'])
fd(171, 'avtalsvillkor-och-konsumentskydd', 'Avtalsvillkor och konsumentskydd', '{契約条件|けいやくじょうけん}と{消費者保護|しょうひしゃほご}',
   'Lär dig förstå vad som gäller när ett avtal inte följs eller är orättvist, och vilket skydd du har när du köper något av ett företag.',
   '{契約|けいやく}が{守|まも}られないときや{不公平|ふこうへい}なときにどうなるか、そして{会社|かいしゃ}から{物|もの}を{買|か}うときにどんな{保護|ほご}があるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
