import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.cyberattack.1', explanation={
 'sv': 'En cyberattack är ett angrepp som sker genom datorer och internet i stället för med vapen. Den som står bakom angreppet försöker komma in i andras datorer för att stjäla information, förstöra den eller få system att sluta fungera. En cyberattack kan drabba ett företag, ett sjukhus eller ett helt land.',
 'ja': 'サイバー{攻撃|こうげき}は、{武器|ぶき}ではなくコンピューターやインターネットを{通|つう}じて{行|おこな}われる{攻撃|こうげき}です。{攻撃|こうげき}をしかける{人|ひと}は、{他人|たにん}のコンピューターに{入|はい}りこんで{情報|じょうほう}を{盗|ぬす}んだり、{壊|こわ}したり、システムを{止|と}めたりしようとします。{会社|かいしゃ}や{病院|びょういん}、{国|くに}{全体|ぜんたい}が{被害|ひがい}を{受|う}けることもあります。'})
fix('s.angripare.1', defSv='En person eller en armé som angriper.',
 explanation={'sv': 'Angripare är de som angriper, alltså den sida som börjar striden och försöker ta något. Motsatsen är den sida som försvarar sig. I dag används ordet också om personer som tar sig in i datorer utan lov.',
  'ja': '「angripare」は{攻|せ}める{側|がわ}、つまり{戦|たたか}いを{始|はじ}めて{何|なに}かを{奪|うば}おうとする{側|がわ}のことです。{反対|はんたい}は{自分|じぶん}たちを{守|まも}る{側|がわ}です。{今|いま}では、{許可|きょか}なくコンピューターに{入|はい}りこむ{人|ひと}についても{使|つか}います。'})
fix('s.mobilitetstjänst.1', explanation={
 'sv': 'Mobilitetstjänst är ett samlingsord för tjänster som bilar som många delar på, hyrcyklar och elsparkcyklar. Det är vanligt hos kommuner och i nyheter. Tanken är att man ska kunna resa enkelt utan att äga en bil. I vardagen säger man oftare vad det är: en hyrcykel eller en elsparkcykel.',
 'ja': '「mobilitetstjänst」は、カーシェアリング、レンタサイクル、{電動|でんどう}キックボードなどのサービスをまとめた{言葉|ことば}です。{市|し}の{文書|ぶんしょ}やニュースでよく{使|つか}われます。{自分|じぶん}の{車|くるま}を{持|も}たなくても{簡単|かんたん}に{移動|いどう}できるようにするという{考|かんが}え{方|かた}です。{日常|にちじょう}では、「hyrcykel（レンタサイクル）」や「elsparkcykel（{電動|でんどう}キックボード）」のように、{具体的|ぐたいてき}な{名前|なまえ}で{言|い}うことが{多|おお}いです。'})
reading = ('Nya tjänster och deras risker', [
 'Allt fler tjänster i vardagen använder man genom en app. Med en mobilitetstjänst kan man hyra en cykel eller en bil och köpa en biljett till bussen i samma app. I vissa städer prövar man också drönarleverans: en drönare flyger ut ett paket och landar på en landningsplats nära den som ska ha det. Tjänsterna gör livet enklare, men de samlar också in mycket information om oss.',
 'Information om var vi är, vad vi köper och hur vi reser är värdefull. Därför kan den locka en angripare, alltså någon som försöker ta sig in i ett system utan lov. En cyberattack är ett angrepp genom datorer och nätverk. Den kan stoppa en tjänst eller göra att uppgifter om tusentals människor hamnar hos fel person.',
 'De flesta angrepp börjar med en sårbarhet, alltså ett fel eller ett svagt ställe i ett program. När företaget som har gjort programmet hittar felet skickar det ut en säkerhetsuppdatering. Uppdateringen täpper till hålet, så att ingen kan använda det. Därför är det viktigt att uppdatera sina appar och sin mobil så snart det går.',
 'En säkerhetsrisk behöver inte vara ett fel i programmet. Det kan också vara ett enkelt lösenord, en gammal mobil som inte längre får uppdateringar eller en lapp med lösenordet på skärmen. Ofta är människan den svagaste delen i systemet.',
 'Den som vill veta vilka uppgifter ett företag har sparat om en kan begära ett registerutdrag. Enligt EU:s regler om dataskydd har alla rätt att få en sådan lista, och svaret ska som huvudregel komma inom en månad. Då kan man se vad företaget vet och be det ta bort uppgifter som det inte behöver.'],
 [ch('q1', 'detail', 'Vad gör en säkerhetsuppdatering?', ['Den täpper till ett hål i programmet', 'Den gör appen snabbare', 'Den skickar ett registerutdrag', 'Den tar bort alla lösenord'],
     'Uppdateringen täpper till hålet, så att ingen kan använda det.', 'セキュリティ{更新|こうしん}は、{誰|だれ}にも{使|つか}われないようにプログラムの{穴|あな}をふさぎます。'),
  tf('q2', 'detail', 'Svaret på en begäran om registerutdrag ska som huvudregel komma inom en månad.', True,
     'Enligt EU:s regler om dataskydd har alla rätt att få en sådan lista, och svaret ska som huvudregel komma inom en månad.', 'EUのデータ{保護|ほご}の{規則|きそく}では、{原則|げんそく}として1か{月|げつ}{以内|いない}に{回答|かいとう}しなければなりません。'),
  ch('q3', 'usage', 'Vilket ord passar? En … är ett fel eller ett svagt ställe i ett program.', ['sårbarhet', 'landningsplats', 'mobilitetstjänst', 'drönarleverans'],
     'De flesta angrepp börjar med en sårbarhet, alltså ett fel eller ett svagt ställe i ett program.', '「sårbarhet（{脆弱性|ぜいじゃくせい}）」は、プログラムの{欠陥|けっかん}や{弱|よわ}い{部分|ぶぶん}のことです。'),
  tf('q4', 'inference', 'Om programmet inte har några fel är man helt skyddad.', False,
     'Ofta är människan den svagaste delen i systemet.', '{簡単|かんたん}なパスワードや{画面|がめん}に{貼|は}ったメモなど、{人間|にんげん}の{行動|こうどう}もリスクになるので、プログラムに{欠陥|けっかん}がなくても{安全|あんぜん}とは{限|かぎ}りません。'),
  ch('q5', 'inference', 'Varför kan nya tjänster i appar locka angripare?', ['De samlar in mycket information om människor', 'De är gratis', 'De har få användare', 'De fungerar utan internet'],
     'Tjänsterna gör livet enklare, men de samlar också in mycket information om oss.', 'これらのサービスは{私|わたし}たちについての{情報|じょうほう}をたくさん{集|あつ}めるので、その{情報|じょうほう}を{狙|ねら}う{人|ひと}がいます。')])
conv = ('Ni pratar om appar, nya tjänster och hur man skyddar sina uppgifter.',
 ['Vilka appar använder du för att resa eller handla?', 'Uppdaterar du din mobil så snart det kommer en uppdatering? Varför?',
  'Skulle du vilja få paket med drönare? Varför eller varför inte?', 'Vilka uppgifter om dig tror du att företag har sparat?'])
fd(54, 'nya-tjanster-och-digital-sakerhet', 'Nya tjänster och digital säkerhet', '{新|あたら}しいサービスとデジタルセキュリティ',
   'Lär dig förklara hur nya digitala tjänster samlar information, hur angrepp mot datorer går till och vad man kan göra för att skydda sig och sina uppgifter.',
   '{新|あたら}しいデジタルサービスがどのように{情報|じょうほう}を{集|あつ}めるか、コンピューターへの{攻撃|こうげき}がどのように{行|おこな}われるか、そして{自分|じぶん}と{自分|じぶん}の{情報|じょうほう}を{守|まも}るために{何|なに}ができるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['it-säkerhet', 'digitala tjänster'])
