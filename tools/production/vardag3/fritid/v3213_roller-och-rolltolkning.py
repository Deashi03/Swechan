import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.regissör.1', examples=[{'sv': 'Regissören vill att alla på scenen talar långsammare.', 'ja': '{演出家|えんしゅつか}は、{舞台|ぶたい}の{全員|ぜんいん}にもっとゆっくり{話|はな}してほしいと{思|おも}っています。'}])
fix('s.huvudroll.1', examples=[
    {'sv': 'Vem spelar huvudrollen i pjäsen?', 'ja': 'その{劇|げき}では{誰|だれ}が{主役|しゅやく}を{演|えん}じていますか。'},
    {'sv': 'I huvudrollen ser vi en ung kvinna från Malmö.', 'ja': '{主役|しゅやく}を{演|えん}じるのは、マルメ{出身|しゅっしん}の{若|わか}い{女性|じょせい}です。'}])
fix('s.biroll.1', explanation={
    'sv': 'En biroll har färre repliker och mindre tid på scenen än huvudrollen, men den kan ändå vara viktig för berättelsen. Många som spelar teater börjar med biroller. Bildligt betyder spela en biroll att ha liten betydelse: Pengarna spelade bara en biroll.',
    'ja': 'biroll（{脇役|わきやく}）は{主役|しゅやく}より{台詞|せりふ}が{少|すく}なく、{舞台|ぶたい}に{出|で}ている{時間|じかん}も{短|みじか}いですが、{物語|ものがたり}にとって{大切|たいせつ}なこともあります。{演劇|えんげき}をする{人|ひと}の{多|おお}くは{脇役|わきやく}から{始|はじ}めます。たとえとして「spela en biroll」は「あまり{重要|じゅうよう}でない」という{意味|いみ}にもなります：「Pengarna spelade bara en biroll（お{金|かね}は{脇役|わきやく}にすぎなかった）」。'})
fix('s.rollbesättning.1', defSv='Vem som ska spela vilken roll i en föreställning eller film.',
    defJa='ある{公演|こうえん}や{映画|えいが}で、{誰|だれ}がどの{役|やく}を{演|えん}じるかということ。',
    explanation={
    'sv': 'Rollbesättningen bestäms av regissören, ofta efter att flera personer har provspelat. Ordet kan betyda både själva beslutet och listan över vem som spelar vad. I ett programblad står rollbesättningen ofta under rubriken I rollerna.',
    'ja': 'rollbesättning は、たいてい{何人|なんにん}かがオーディションを{受|う}けた{後|あと}、{演出家|えんしゅつか}が{決|き}めます。{配役|はいやく}を{決|き}めることそのものも、{誰|だれ}が{何|なに}の{役|やく}をするかの{一覧|いちらん}も{指|さ}します。パンフレットでは「I rollerna（{出演|しゅつえん}）」という{見出|みだ}しの{下|した}に{書|か}かれていることが{多|おお}いです。'})
fix('s.leva-sig-in-i.1', explanation={
    'sv': 'Den som lever sig in i en roll tänker på personens historia, känslor och mål tills det känns äkta. Uttrycket används också utanför teatern, när man försöker förstå hur någon annan har det: Försök leva dig in i hur hon kände sig.',
    'ja': '{役|やく}に{入|はい}り{込|こ}む{人|ひと}は、その{人物|じんぶつ}の{過去|かこ}や{気持|きも}ち、{目的|もくてき}を{考|かんが}え、{本物|ほんもの}のように{感|かん}じられるまでになります。{劇場|げきじょう}の{外|そと}でも、{他|ほか}の{人|ひと}の{状況|じょうきょう}を{理解|りかい}しようとするときに{使|つか}います：「Försök leva dig in i hur hon kände sig（{彼女|かのじょ}がどう{感|かん}じたか{想像|そうぞう}してみて）」。'})
reading = ('Inhopparen', [
 'Sara spelar teater och har länge velat spela på stadsteatern. I våras provspelade hon för en ny uppsättning av en svensk klassiker. Några veckor senare var rollbesättningen klar, och Sara fick en biroll: hon spelar systern till skurken.',
 'Huvudrollen spelas av en känd kvinna i teaterns ensemble. Sara är också inhoppare för henne. Det betyder att hon måste kunna hela huvudrollen, om något skulle hända.',
 'Under repetitionerna lär sig Sara mycket. Regissören säger att hon ska leva sig in i rollen. – Tänk på vad din person vill, säger han. Han vill också att hon ska använda mer mimik och mindre armar. – Du överspelar. Publiken måste tro på dig, annars blir det inte trovärdigt.',
 'En kväll i februari blir kvinnan i huvudrollen sjuk, och Sara får hoppa in med bara två timmars varsel. Hon är nervös, men hon har en egen rolltolkning klar. Hon gestaltar kvinnan som stark men ensam.',
 'Efter föreställningen kommer Yuki, som satt i publiken, fram till henne. – Du spelade så bra! Jag glömde att det var teater. Sara skrattar. – Det är det finaste man kan säga till någon som står på en scen.'],
 [ch('q1', 'detail', 'Vilken roll fick Sara först?', ['En biroll som skurkens syster', 'Huvudrollen', 'Regissörens roll', 'En roll i en dockteater'],
     'Några veckor senare var rollbesättningen klar, och Sara fick en biroll: hon spelar systern till skurken.', 'サラは{悪役|あくやく}の{妹|いもうと}という{脇役|わきやく}をもらいました。'),
  ch('q2', 'usage', 'Vad betyder det att Sara är inhoppare?', ['Hon måste kunna spela huvudrollen om något händer', 'Hon säljer biljetter', 'Hon syr kostymerna', 'Hon har skrivit pjäsen'],
     'Det betyder att hon måste kunna hela huvudrollen, om något skulle hända.', '{何|なに}かあったときのために、{主役|しゅやく}を{全部|ぜんぶ}{演|えん}じられなければなりません。'),
  ch('q3', 'detail', 'Vad tycker regissören att Sara gör fel?', ['Hon överspelar', 'Hon pratar för tyst', 'Hon glömmer replikerna', 'Hon kommer för sent'],
     '– Du överspelar.', '{演出家|えんしゅつか}は「{大|おお}げさに{演|えん}じすぎだ」と{言|い}っています。'),
  tf('q4', 'detail', 'Sara fick veta två veckor i förväg att hon skulle spela huvudrollen.', False,
     'En kväll i februari blir kvinnan i huvudrollen sjuk, och Sara får hoppa in med bara två timmars varsel.', 'たった2{時間前|じかんまえ}に{知|し}らされました。'),
  tf('q5', 'inference', 'Yuki tyckte att Saras spel var trovärdigt.', True,
     'Jag glömde att det var teater.', 'ユキは{芝居|しばい}だということを{忘|わす}れるほどでした。')])
conv = ('Ni pratar om teater och film och om hur man spelar en roll.',
 ['Vem tycker du mest om att se på film eller teater? Varför?', 'Skulle du hellre spela huvudrollen eller en liten biroll?',
  'Hur lever man sig in i en roll som är helt olik en själv?', 'Har du sett någon som överspelade? Hur kändes det?'])
v3(213, 'roller-och-rolltolkning', 'Roller och rolltolkning', '{役|やく}と{役|やく}の{解釈|かいしゃく}',
   'Lär dig prata om roller på teater och film: hur rollerna fördelas, skillnaden mellan stora och små roller, vad en inhoppare gör och hur man beskriver ett sätt att spela.',
   '{演劇|えんげき}や{映画|えいが}の{役|やく}について、{役|やく}の{決|き}め{方|かた}、{大|おお}きな{役|やく}と{小|ちい}さな{役|やく}の{違|ちが}い、{代役|だいやく}の{仕事|しごと}、{演技|えんぎ}のしかたの{表|あらわ}し{方|かた}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['teater', 'kultur', 'fritid'])
