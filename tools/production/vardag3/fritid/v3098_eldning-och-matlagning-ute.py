import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.näver.1', explanation={'sv': 'Näver brinner lätt, så många använder en bit näver när de gör upp eld. Man får inte ta näver från ett träd som lever, bara från träd som ligger döda på marken. Näver säger man bara om björk, inte om andra träd.',
 'ja': 'シラカバの{樹皮|じゅひ}はよく{燃|も}えるので、{多|おお}くの{人|ひと}が{火|ひ}をおこすときに{使|つか}います。{生|い}きている{木|き}から{取|と}ってはいけません。{地面|じめん}に{倒|たお}れている{枯|か}れた{木|き}からだけ{取|と}れます。「näver」はシラカバだけに{使|つか}い、ほかの{木|き}には{使|つか}いません。'})
fix('s.göra-upp-eld.1', defSv='Få en eld att börja brinna, till exempel med torra pinnar och tändstickor.',
    defJa='{乾|かわ}いた{小枝|こえだ}やマッチなどを{使|つか}って、{火|ひ}を{燃|も}え{始|はじ}めさせる。',
    examples=[{'sv': 'Det är lättare att göra upp eld med torrt trä.', 'ja': '{乾|かわ}いた{木|き}を{使|つか}うと、{火|ひ}をおこすのが{簡単|かんたん}です。'}])
fix('s.friluftsliv.1', explanation={'sv': 'Friluftsliv är ett brett ord för allt man gör ute i naturen på fritiden. Det handlar inte om att vinna eller vara snabbast, utan om att må bra och uppleva naturen.',
 'ja': '「friluftsliv」は、{自由時間|じゆうじかん}に{自然|しぜん}の{中|なか}でするすべての{活動|かつどう}を{表|あらわ}す{広|ひろ}い{言葉|ことば}です。{勝|か}つことや{速|はや}さではなく、{気持|きも}ちよく{過|す}ごし、{自然|しぜん}を{体験|たいけん}することが{目的|もくてき}です。'})
reading = ('Mat vid elden', [
 'Kenji och Karin har varit ute hela dagen. Karin älskar friluftsliv, och i dag har hon lärt Kenji att fiska. Innan de började köpte de fiskekort i mobilen. På kvällen är de hungriga. Vid sjön finns en grillplats med stenar runt elden.',
 'Först kontrollerar Karin i en app om det är förbjudet att elda. Det är det inte. Sedan visar hon hur man gör upp eld. Hon lägger lite näver och små pinnar längst ner och tänder med en tändsticka. Sedan lägger hon på större bitar trä. Snart brinner elden bra.',
 'De grillar korv och gör pinnbröd. Kenji har aldrig ätit pinnbröd förut. Karin har också med sig ett stormkök. På det kokar hon vatten till två påsar frystorkad mat och till kaffet.',
 '– Varför har du med dig ett stormkök när vi har en eld? frågar Kenji. – När det är torrt kan kommunen förbjuda all eld i naturen, svarar Karin. Då får man oftast inte heller använda en engångsgrill, men ett stormkök går ofta bra.',
 'Innan de går och lägger sig släcker de elden ordentligt med vatten. Karin rör i elden med en pinne. – Det får inte finnas något varmt kvar, säger hon.',
 ], [
 ch('q1', 'detail', 'Vad kontrollerar Karin innan hon gör upp eld?', ['Om det är förbjudet att elda', 'Om det ska regna', 'Hur mycket trä det finns', 'Om grillplatsen är ledig'],
    'Först kontrollerar Karin i en app om det är förbjudet att elda.', 'たき{火|び}が{禁止|きんし}されていないかどうかを{確|たし}かめます。'),
 ch('q2', 'detail', 'Vad lägger Karin längst ner när hon gör upp eld?', ['Näver och små pinnar', 'Stora bitar trä', 'Papper och plast', 'En engångsgrill'],
    'Hon lägger lite näver och små pinnar längst ner och tänder med en tändsticka.', 'シラカバの{樹皮|じゅひ}と{小|ちい}さな{枝|えだ}をいちばん{下|した}に{置|お}きます。'),
 ch('q3', 'usage', 'Vad behövde Kenji och Karin för att få fiska i sjön?', ['Fiskekort', 'En engångsgrill', 'Ett stormkök', 'Tändstickor'],
    'Innan de började köpte de fiskekort i mobilen.', '{湖|みずうみ}で{釣|つ}りをするには、{釣|つ}りの{許可証|きょかしょう}が{必要|ひつよう}です。ふたりは{携帯電話|けいたいでんわ}で{買|か}いました。'),
 tf('q4', 'detail', 'Kenji har ätit pinnbröd många gånger.', False,
    'Kenji har aldrig ätit pinnbröd förut.', 'ケンジは{棒|ぼう}パンを{食|た}べたことがありません。'),
 tf('q5', 'inference', 'Karin är noga med att elden är helt släckt.', True,
    '– Det får inte finnas något varmt kvar, säger hon.', 'カーリンは、{熱|あつ}いものが{何|なに}も{残|のこ}っていないか、きちんと{確|たし}かめています。'),
 ])
conv = ('Ni pratar om att elda och laga mat ute.',
 ['Har du gjort upp eld ute någon gång? Hur gick det?', 'Vad är det godaste att äta vid en eld?', 'Varför tror du att det ibland är förbjudet att elda?', 'Lagar du hellre mat på en eld eller på ett stormkök?'])
v3(98, 'eldning-och-matlagning-ute', 'Eldning och matlagning ute', 'たき{火|び}と{野外料理|やがいりょうり}',
   'Lär dig berätta hur man gör upp eld och lagar mat ute på ett säkert sätt, vad man behöver för en dag vid sjön och vad man gör när det är förbjudet att elda.',
   '{外|そと}で{安全|あんぜん}に{火|ひ}をおこして{料理|りょうり}をする{方法|ほうほう}、{湖|みずうみ}で{一日|いちにち}{過|す}ごすのに{何|なに}が{必要|ひつよう}か、たき{火|び}が{禁止|きんし}されているときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['friluftsliv', 'natur', 'mat'])
