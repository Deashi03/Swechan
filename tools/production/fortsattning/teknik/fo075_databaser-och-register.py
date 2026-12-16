import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.gallra.1',
    examples=[{'sv': 'Museet gallrar bland de föremål som det har flera av.', 'ja': '{博物館|はくぶつかん}は、{同|おな}じものがいくつもある{品|しな}を{整理|せいり}して{減|へ}らしています。'},
              {'sv': 'Myndigheten gallrade sina papper, och bara de viktigaste sparades.', 'ja': 'その{役所|やくしょ}は{書類|しょるい}を{整理|せいり}し、{大切|たいせつ}なものだけが{残|のこ}されました。'}],
    explanation={'sv': 'Att gallra betyder att man tar bort en del av något, så att det som blir kvar blir bättre eller lättare att ta hand om. Ett museum kan gallra i samlingen om det har tio likadana föremål eller om något är helt förstört. Man gallrar också gamla papper och små plantor i en trädgård, så att de andra får mer plats.',
                 'ja': '「gallra」は、{一部|いちぶ}を{取|と}り{除|のぞ}いて、{残|のこ}ったものをよりよく、{管理|かんり}しやすくすることです。{博物館|はくぶつかん}では、{同|おな}じ{品|しな}が10{点|てん}もあるときや、すっかり{壊|こわ}れてしまったときに、コレクションを{整理|せいり}することがあります。{古|ふる}い{書類|しょるい}の{整理|せいり}や、{畑|はたけ}で{苗|なえ}を{間引|まび}くときにも{使|つか}います。'})
fix('s.dataläcka.1', explanation={
    'sv': 'En dataläcka kan bero på ett dataintrång, men också på ett misstag, till exempel att någon skickar en fil till fel person. Företag och myndigheter i Sverige måste anmäla allvarliga dataläckor till en särskild myndighet. Ett dataintrång betyder att någon har tagit sig in utan lov. En dataläcka betyder att uppgifterna har kommit ut.',
    'ja': 'データ{漏洩|ろうえい}は{不正|ふせい}アクセスで{起|お}こることもあれば、ファイルを{間違|まちが}った{人|ひと}に{送|おく}るなどのミスで{起|お}こることもあります。スウェーデンの{企業|きぎょう}や{役所|やくしょ}は、{重大|じゅうだい}なデータ{漏洩|ろうえい}を{専門|せんもん}の{役所|やくしょ}に{届|とど}け{出|で}なければなりません。「dataintrång」は{許可|きょか}なく{入|はい}りこむこと、「dataläcka」は{情報|じょうほう}が{外|そと}に{出|で}てしまうことです。'})

reading = ('Hur en databas är byggd', [
 'Ett register är en samling uppgifter som är ordnade så att man lätt kan hitta dem, till exempel en lista över alla medlemmar i en förening. I dag ligger nästan alla register i en databas i en dator. Det vanligaste är en relationsdatabas, där uppgifterna ligger i flera tabeller som hänger ihop.',
 'En tabell liknar ett papper med rutor. Varje rad handlar om en sak, till exempel en medlem, och varje kolumn visar en sorts uppgift, som namn eller adress. För att datorn ska kunna skilja raderna åt har varje rad en primärnyckel, till exempel ett medlemsnummer. Namn fungerar dåligt, eftersom två personer kan heta samma sak.',
 'Tabellerna kopplas ihop med hjälp av primärnycklarna. I en tabell över betalningar står bara medlemsnumret, inte hela namnet och adressen. Då behöver man bara skriva varje adress en gång. När man vill veta vem som har betalat skriver man en databasfråga, och databasen letar i båda tabellerna och visar svaret.',
 'Den som har ansvar för en databas måste ta hand om den. Ibland kommer samma person in två gånger, och då måste man ta bort dubbletten. Uppgifter som inte längre behövs ska man gallra, särskilt om det är personuppgifter. Lagringen av personuppgifter får inte pågå längre än det behövs.',
 'Varje dag bör man också göra en säkerhetskopia av databasen, så att man kan hämta tillbaka allt om något går sönder. Det allvarligaste som kan hända är ändå en dataläcka, när hemliga uppgifter kommer ut så att obehöriga kan se dem. Därför måste databasen skyddas med lösenord och regler för vem som får läsa vad.'],
 [ch('q1', 'detail', 'Vad visar varje rad i en tabell?', ['En sak, till exempel en medlem', 'En sorts uppgift, som namn', 'Alla betalningar', 'En databasfråga'],
     'Varje rad handlar om en sak, till exempel en medlem, och varje kolumn visar en sorts uppgift, som namn eller adress.', '{表|ひょう}の{一行|いちぎょう}は、たとえば{会員|かいいん}{一人|ひとり}のように、{一|ひと}つのものについての{情報|じょうほう}です。'),
  tf('q2', 'detail', 'Namn är en bra primärnyckel.', False,
     'Namn fungerar dåligt, eftersom två personer kan heta samma sak.', '{同|おな}じ{名前|なまえ}の{人|ひと}がいるので、{名前|なまえ}は{主|しゅ}キーに{向|む}きません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Samma kund finns med två gånger. Vi måste ta bort ___.”', ['dubbletten', 'säkerhetskopian', 'dataläckan', 'lagringen'],
     'Ibland kommer samma person in två gånger, och då måste man ta bort dubbletten.', '{同|おな}じものが{二|ふた}つあるときの{余分|よぶん}なほうを「dubblett」と{言|い}います。'),
  tf('q4', 'inference', 'I en relationsdatabas behöver man inte skriva samma adress i flera tabeller.', True,
     'Då behöver man bara skriva varje adress en gång.', '{表|ひょう}どうしが{番号|ばんごう}でつながっているので、{住所|じゅうしょ}は{一度|いちど}{書|か}くだけで{済|す}みます。'),
  ch('q5', 'detail', 'Varför gör man en säkerhetskopia?', ['För att kunna hämta tillbaka allt om något går sönder', 'För att hitta dubbletter', 'För att gallra gamla uppgifter', 'För att skriva databasfrågor'],
     'Varje dag bör man också göra en säkerhetskopia av databasen, så att man kan hämta tillbaka allt om något går sönder.', '{何|なに}かが{壊|こわ}れてもすべてを{取|と}り{戻|もど}せるように、バックアップを{取|と}ります。')])
conv = ('Ni pratar om register och om uppgifter som sparas om er.',
 ['I vilka register tror du att ditt namn finns?', 'Gör du säkerhetskopior av dina bilder och dokument? Hur?',
  'Har du fått veta att dina uppgifter har kommit ut i en dataläcka? Vad gjorde du?', 'Hur länge tycker du att ett företag får spara uppgifter om dig?'])
fo(75, 'databaser-och-register', 'Databaser och register', 'データベースと{登録簿|とうろくぼ}',
   'Lär dig förklara hur en databas med tabeller är byggd, hur man hittar uppgifter i den och hur man tar hand om och skyddar uppgifterna.',
   '{表|ひょう}でできたデータベースの{仕組|しく}み、そこから{情報|じょうほう}を{探|さが}す{方法|ほうほう}、{情報|じょうほう}を{管理|かんり}して{守|まも}る{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'data', 'databaser'])
