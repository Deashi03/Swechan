import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ordningsbot.1', explanation={'sv': 'En ordningsbot är ett bestämt belopp som man måste betala för ett mindre brott, till exempel om man kör lite för fort. Om man godkänner ordningsboten behöver saken inte gå till domstol. Om man inte betalar kan staten ta in pengarna. Den som har parkerat fel får däremot ingen ordningsbot, utan en avgift.',
    'ja': '「ordningsbot（{反則金|はんそくきん}）」は、{少|すこ}しスピードを{出|だ}しすぎたときなど、{軽|かる}い{犯罪|はんざい}に{対|たい}して{払|はら}う{決|き}まった{金額|きんがく}です。{反則金|はんそくきん}を{受|う}け{入|い}れれば、{裁判所|さいばんしょ}に{行|い}く{必要|ひつよう}はありません。{払|はら}わないと、{国|くに}がお{金|かね}を{取|と}り{立|た}てることがあります。なお、{駐車違反|ちゅうしゃいはん}をした{場合|ばあい}は{反則金|はんそくきん}ではなく、{料金|りょうきん}を{払|はら}います。'})
reading = ('Från böter till fängelse', [
 'När en domstol har kommit fram till att någon har begått ett brott ska den bestämma hur den ska straffa personen. De två vanligaste straffen i Sverige är böter och fängelse. Böter är det mildaste straffet, och det är också det vanligaste.',
 'För mindre brott i trafiken kan polisen ge en ordningsbot direkt på plats. Det är ett bestämt belopp. Om man godkänner ordningsboten behöver saken inte gå till domstol.',
 'För andra brott dömer domstolen ofta till dagsböter. Domstolen bestämmer först antalet dagsböter, mellan 30 och 150. Sedan räknas varje dagsbot ut efter personens lön. Om domstolen bötfäller två personer för samma brott kan de alltså få betala olika mycket. Tanken är att straffet ska kännas lika hårt för alla.',
 'För allvarligare brott kan domstolen döma till fängelse. Den som sitter i fängelse avtjänar sitt straff på en anstalt. Fångarna arbetar eller studerar ofta under dagen. De flesta får komma ut när två tredjedelar av tiden har gått, men de måste då följa vissa regler under en tid.',
 'Det hårdaste straffet i Sverige är livstids fängelse. Det döms bara ut för mycket allvarliga brott. Efter minst tio år kan den dömde be att straffet får ett bestämt slut. Sverige har inte haft dödsstraff på länge.'],
 [ch('q1', 'detail', 'Vilket straff är vanligast i Sverige?', ['Böter', 'Fängelse', 'Livstids fängelse', 'Ordningsbot i domstol'],
     'Böter är det mildaste straffet, och det är också det vanligaste.', '{罰金|ばっきん}はもっとも{軽|かる}い{刑罰|けいばつ}で、もっとも{多|おお}い{刑罰|けいばつ}でもあります。'),
  tf('q2', 'inference', 'En person med hög lön betalar mer i dagsböter än en person med låg lön för samma brott.', True,
     'Sedan räknas varje dagsbot ut efter personens lön.', '{一日分|いちにちぶん}の{金額|きんがく}は{収入|しゅうにゅう}によって{決|き}まるので、{給料|きゅうりょう}が{高|たか}い{人|ひと}は{多|おお}く{払|はら}います。'),
  ch('q3', 'usage', 'Vilket ord betyder att man tar emot ett straff under den tid som domstolen har bestämt?', ['Avtjäna', 'Bötfälla', 'Godkänna', 'Straffa'],
     'Den som sitter i fängelse avtjänar sitt straff på en anstalt.', '「avtjäna ett straff」は、{決|き}められた{期間|きかん}、{刑|けい}に{服|ふく}することです。'),
  tf('q4', 'detail', 'En ordningsbot måste alltid gå till domstol.', False,
     'Om man godkänner ordningsboten behöver saken inte gå till domstol.', '{反則金|はんそくきん}を{受|う}け{入|い}れれば、{裁判所|さいばんしょ}に{行|い}く{必要|ひつよう}はありません。'),
  ch('q5', 'inference', 'Vad kan en person med livstids fängelse göra efter minst tio år?', ['Be att straffet får ett bestämt slut', 'Gå ut utan regler', 'Byta straffet mot böter', 'Få en ordningsbot i stället'],
     'Efter minst tio år kan den dömde be att straffet får ett bestämt slut.', '{少|すく}なくとも10{年|ねん}たつと、{刑期|けいき}を{決|き}めてもらうよう{求|もと}めることができます。')])
conv = ('Ni jämför hur brott straffas i Sverige och i Japan.',
 ['Är det rättvist att böter räknas ut efter lönen? Varför?', 'Vad tycker du att fångar ska göra under dagen i fängelset?',
  'Ska man kunna komma ut innan hela straffet är avtjänat?', 'Vilka straff finns i ditt land som inte finns i Sverige?'])
fo(125, 'fran-boter-till-fangelse', 'Från böter till fängelse', '{罰金|ばっきん}から{拘禁刑|こうきんけい}まで',
   'Lär dig beskriva de vanligaste straffen i Sverige och förklara hur böter räknas ut.',
   'スウェーデンの{主|おも}な{刑罰|けいばつ}を{説明|せつめい}し、{罰金|ばっきん}がどう{計算|けいさん}されるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'brott'])
