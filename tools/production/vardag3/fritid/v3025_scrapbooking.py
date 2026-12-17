import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.stämpel.1', usageNote={'sv': 'Den japanska stämpeln med ens namn, som man använder i stället för att skriva sitt namn, kan man kalla namnstämpel.',
    'ja': '{名前|なまえ}を{書|か}く{代|か}わりに{使|つか}う{日本|にほん}の{印鑑|いんかん}は、「namnstämpel（{名前|なまえ}のスタンプ）」と{言|い}えます。'})

reading = ('Ett album om Japan', [
 'Sara och hennes sambo var i Japan i tre veckor i våras. Hon vill inte bara ha fotona i mobilen. Därför har hon börjat med scrapbooking: hon gör ett eget fotoalbum om resan.',
 'På köksbordet ligger sax, lim, kartong i olika färger och en hög med foton. Sara klipper ut de bästa bilderna. Hon har också sparat urklipp ur en japansk tidning, några tågbiljetter och en karta över Kyoto.',
 'Varje uppslag i albumet handlar om en dag. Sara klistrar in fotona med ett limstift, eftersom vanligt lim gör papperet blött. Under varje foto skriver hon en kort bildtext för hand.',
 'Sedan dekorerar hon sidorna. Hon sätter washitejp längs kanten och klistermärken med små blommor i hörnen. I Tokyo köpte hon en stämpel med en katt. Den stämplar hon på första sidan. Runt albumet knyter hon ett rött band.',
 '– Du är som ett barn i skolan, säger hennes sambo och skrattar. Men när albumet är klart sitter de länge i soffan och tittar i det tillsammans. Nästa album ska handla om sommaren i stugan.',
 ], [
  ch('q1', 'inference', 'Varför gör Sara ett album?', ['Hon vill inte bara ha fotona i mobilen', 'Hon ska sälja det', 'Hennes sambo har bett om det', 'Hon har tappat sin mobil'],
     'Hon vill inte bara ha fotona i mobilen.', '{写真|しゃしん}を{携帯|けいたい}の{中|なか}だけに{置|お}いておきたくないからです。'),
  ch('q2', 'detail', 'Vad använder Sara när hon klistrar in fotona?', ['Ett limstift', 'Vanligt lim', 'Washitejp', 'Ett rött band'],
     'Sara klistrar in fotona med ett limstift, eftersom vanligt lim gör papperet blött.', '{普通|ふつう}ののりは{紙|かみ}がぬれるので、スティックのりを{使|つか}います。'),
  ch('q3', 'detail', 'Var köpte Sara stämpeln med katten?', ['I Tokyo', 'I Kyoto', 'I en svensk hobbybutik', 'På flygplatsen'],
     'I Tokyo köpte hon en stämpel med en katt.', '{猫|ねこ}のスタンプは{東京|とうきょう}で{買|か}いました。'),
  tf('q4', 'detail', 'Sara skriver bildtexterna på datorn.', False,
     'Under varje foto skriver hon en kort bildtext för hand.', 'キャプションは{手|て}で{書|か}いています。'),
  tf('q5', 'inference', 'Saras sambo tycker om det färdiga albumet.', True,
     'Men när albumet är klart sitter de länge i soffan och tittar i det tillsammans.', 'できあがったアルバムを、{二人|ふたり}でソファに{座|すわ}って{長|なが}い{間|あいだ}{見|み}ています。'),
 ])
conv = ('Ni pratar om foton, minnen och pyssel.',
 ['Vad gör du med dina foton efter en resa?', 'Sparar du biljetter och andra små minnen? Var?', 'Tyckte du om att klippa och klistra när du var barn?', 'Vilken resa eller händelse skulle du vilja göra ett album om?'])
v3(25, 'scrapbooking', 'Scrapbooking', 'スクラップブッキング',
   'Lär dig berätta hur man gör ett eget album med foton och minnen: vad man klipper, klistrar och dekorerar med, och hur man beskriver en sida i albumet.',
   '{写真|しゃしん}や{思|おも}い{出|で}の{品|しな}で{自分|じぶん}だけのアルバムを{作|つく}る{方法|ほうほう}を{話|はな}せるようになります。{切|き}る・{貼|は}る・{飾|かざ}るための{道具|どうぐ}と{材料|ざいりょう}、アルバムのページの{説明|せつめい}のしかたを{学|まな}びます。',
   'B1', reading, conv, tags=['hobby', 'hantverk', 'papper'])
