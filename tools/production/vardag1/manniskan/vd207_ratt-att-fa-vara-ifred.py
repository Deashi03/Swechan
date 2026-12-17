import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kränka.1', explanation={
    'sv': 'Att kränka någon betyder att man behandlar en människa så att hen känner sig mindre värd, till exempel genom att skratta åt hen eller läsa hens privata saker. Man säger ofta att man känner sig kränkt. I svenska skolor får ingen kränka barnen, och skolan måste göra något om det händer.',
    'ja': '「kränka」は、からかったり、プライベートなものを{読|よ}んだりして、{相手|あいて}に{自分|じぶん}の{価値|かち}が{低|ひく}く{扱|あつか}われたと{感|かん}じさせることです。「känna sig kränkt（{尊厳|そんげん}を{傷|きず}つけられたと{感|かん}じる）」という{言|い}い{方|かた}をよくします。スウェーデンの{学校|がっこう}では、{誰|だれ}も{子|こ}どもの{尊厳|そんげん}を{傷|きず}つけてはならず、そういうことが{起|お}きたら{学校|がっこう}は{対応|たいおう}しなければなりません。'})
fix('s.hemlighålla.1', examples=[
    {'sv': 'De hemlighöll att de var förlovade i ett halvår.', 'ja': '{二人|ふたり}は{半年間|はんとしかん}、{婚約|こんやく}していることを{秘密|ひみつ}にしていました。'},
    {'sv': 'Varför har du hemlighållit det här för mig?', 'ja': 'どうしてこのことを{私|わたし}に{隠|かく}していたの？'}],
    usageNote={
    'sv': 'En hemlighet är det man inte berättar. Den som inte berättar andras hemligheter är en person man kan lita på.',
    'ja': '「hemlighet」は{人|ひと}に{話|はな}さないこと（{秘密|ひみつ}）です。ほかの{人|ひと}の{秘密|ひみつ}を{話|はな}さない{人|ひと}は、{信頼|しんらい}できる{人|ひと}です。'},
    synonyms=[{'senseId': 's.diskret.2', 'relation': 'related'}, {'senseId': 's.sekretess.1', 'relation': 'related'}])
reading = ('Dagboken', [
 'Emma bor med sin mamma och sin lillebror Oskar. När dörren till hennes rum är stängd vill hon vara ifred. Hon vill att alla ska knacka på innan de går in.',
 'En dag kom Emma hem och såg Oskar på hennes säng med hennes dagbok. Han hade snokat i hennes lådor och tjuvläst flera sidor. Emma blev väldigt arg. – Det där är mitt privatliv! ropade hon.',
 'Mamma pratade med Oskar. – Du har kränkt din syster, sa hon. Alla har rätt till sin integritet, även i en familj. Oskar skämdes och sa förlåt.',
 'Men Emma var också irriterad på mamma. Hon tycker att mamma lägger sig i när hon har en ny vän och vill veta allt. – Vem jag är kär i är min privatsak, sa Emma.',
 'Mamma tänkte efter. – Okej. Du får hemlighålla vissa saker. Men om något är farligt vill jag att du berättar det. Emma tyckte att det lät bra. Nu har hon ett lås på dagboken.'],
 [ch('q1', 'detail', 'Vad vill Emma att familjen ska göra innan de går in i hennes rum?', ['Knacka på', 'Ringa henne', 'Skicka ett sms', 'Ropa hennes namn'],
     'Hon vill att alla ska knacka på innan de går in.', 'エマは、{部屋|へや}に{入|はい}る{前|まえ}にみんなにノックしてほしいと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad gjorde Oskar med dagboken?', ['Han läste den utan lov', 'Han gav den till mamma', 'Han skrev i den', 'Han tog den till skolan'],
     'Han hade snokat i hennes lådor och tjuvläst flera sidor.', 'オスカルはエマの{引|ひ}き{出|だ}しをあさって、{日記|にっき}を{何|なん}ページも{盗|ぬす}み{読|よ}みしました。'),
  tf('q3', 'inference', 'Mamma tycker att Oskar gjorde fel.', True,
     '– Du har kränkt din syster, sa hon.', 'お{母|かあ}さんは、オスカルが{姉|あね}の{尊厳|そんげん}を{傷|きず}つけたと{言|い}いました。'),
  tf('q4', 'detail', 'Emma vill berätta allt om sin nya vän för mamma.', False,
     '– Vem jag är kär i är min privatsak, sa Emma.', 'エマは、{誰|だれ}を{好|す}きかは{自分|じぶん}の{個人的|こじんてき}なことだと{言|い}いました。'),
  ch('q5', 'inference', 'Vad vill mamma att Emma ska berätta?', ['Om något är farligt', 'Allt om sina vänner', 'Vad hon skriver i dagboken', 'Vad hon gör i skolan'],
     'Men om något är farligt vill jag att du berättar det.', 'お{母|かあ}さんは、{危|あぶ}ないことがあれば{話|はな}してほしいと{思|おも}っています。')])
conv = ('Ni pratar om privatliv och integritet.',
 ['Knackar man på innan man går in i någons rum i din familj?', 'Vad är en privatsak för dig?',
  'Har någon tjuvläst något du har skrivit? Hur kändes det?', 'Hur mycket ska föräldrar få veta om sina barns liv, tycker du?'])
vd(207, 'ratt-att-fa-vara-ifred', 'Rätten att få vara ifred', 'そっとしておいてもらう{権利|けんり}',
   'Lär dig prata om privatliv och om gränser mellan människor, och säga ifrån när någon går för långt.',
   'プライバシーや{人|ひと}との{境界線|きょうかいせん}について{話|はな}し、{相手|あいて}が{踏|ふ}み{込|こ}みすぎたときにはっきり{言|い}えるようになります。',
   'B2', reading, conv, tags=['familj', 'privatliv', 'relationer'])
