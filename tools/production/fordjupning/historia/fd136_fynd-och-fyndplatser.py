import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Skatten på åkern', [
 'En vårdag gick bonden Per över sin åker. Av en slump såg han något som lyste i jorden. Det var ett gammalt mynt av silver.',
 'Per visste att han inte bara kunde ta hem myntet. Enligt kulturmiljölagen ska man anmäla ett fornfynd av silver. Han skrev upp exakt var han hade hittat myntet och lämnade in det till länsstyrelsen samma dag.',
 'Snart kom arkeologer till fyndplatsen. De använde en metalldetektor och påträffade fler mynt, ett smycke och några fragment av en kruka. Det var ett skattfynd: någon hade grävt ner sina pengar för över tusen år sedan.',
 'Mynten var väl bevarade, men av krukan fanns bara fragment kvar, ungefär en tredjedel. Runt krukan syntes en nedgrävning, en mörk fläck i jorden där någon en gång hade grävt ett hål. – Det spelar ingen roll att krukan är trasig, sa Karin. Det viktiga är att vi vet hur allt låg.',
 'Hon förklarade att ett lösfynd, alltså ett föremål som ingen vet var det kommer ifrån, säger mycket mindre. – En artefakt utan sin plats är som ett ord utan mening. I närheten hittade de också en avfallsgrop med ben av grisar och får. Den visade vad människorna på gården hade ätit. Senare bestämde staten att lösa in fyndet, och Per fick pengar som tack.',
 ], [
  ch('q1', 'detail', 'Hur hittade Per det första myntet?', ['Av en slump när han gick över åkern', 'Med en metalldetektor', 'När han grävde ett schakt', 'I en avfallsgrop'],
     'Av en slump såg han något som lyste i jorden.', '{畑|はたけ}を{歩|ある}いていて、{偶然|ぐうぜん}{見|み}つけました。', correct=1),
  ch('q2', 'detail', 'Vad påträffade arkeologerna?', ['Fler mynt, ett smycke och bitar av en kruka', 'Ett skelett och ett svärd', 'Ett helt långhus', 'Ingenting mer'],
     'De använde en metalldetektor och påträffade fler mynt, ett smycke och några fragment av en kruka.', '{硬貨|こうか}、{装身具|そうしんぐ}、つぼのかけらが{見|み}つかりました。', correct=2),
  ch('q3', 'usage', 'Vad betyder det att det bara fanns fragment kvar av krukan?', ['Bara delar av den fanns kvar', 'Den var hel och fin', 'Den var gjord av silver', 'Den var ganska ny'],
     'Mynten var väl bevarade, men av krukan fanns bara fragment kvar, ungefär en tredjedel.', '{一部分|いちぶぶん}しか{残|のこ}っていなかった、という{意味|いみ}です。', correct=2),
  tf('q4', 'detail', 'Per fick behålla mynten.', False,
     'Senare bestämde staten att lösa in fyndet, och Per fick pengar som tack.', '{国|くに}が{買|か}い{取|と}り、ペールはお{礼|れい}のお{金|かね}をもらいました。'),
  tf('q5', 'inference', 'Karin tycker att fyndplatsen är viktig för att förstå fyndet.', True,
     'Det viktiga är att vi vet hur allt låg.', 'どのように{置|お}かれていたかがわかることが{大切|たいせつ}だと{言|い}っています。'),
 ])
conv = ('Ni pratar om fynd, fyndplatser och vem som äger det man hittar i marken.',
 ['Har du någon gång hittat något gammalt eller värdefullt?', 'Tycker du att den som hittar en skatt borde få behålla den?', 'Varför är fyndplatsen så viktig för arkeologer?', 'Hur är lagen om fornfynd i ditt land?'])
fd(136, 'fynd-och-fyndplatser', 'Fynd och fyndplatser', '{遺物|いぶつ}と{出土地|しゅつどち}',
   'Lär dig vad du ska göra om du hittar något gammalt: vad ett fornfynd är, varför fyndplatsen är så viktig, vad kulturmiljölagen säger och när staten löser in ett fynd och betalar hittelön.',
   '{古|ふる}い{物|もの}を{見|み}つけたらどうすればよいかを{学|まな}びます。{埋蔵|まいぞう}{文化財|ぶんかざい}とは{何|なに}か、なぜ{出土地|しゅつどち}がそれほど{大切|たいせつ}なのか、{文化環境法|ぶんかかんきょうほう}に{何|なに}が{書|か}かれているか、そして{国|くに}がいつ{発見|はっけん}{物|ぶつ}を{買|か}い{取|と}り、{報労金|ほうろうきん}を{払|はら}うのかを{学|まな}びます。',
   'B2', reading, conv, tags=['arkeologi', 'kulturarv', 'fynd'])
