import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *

# moved senses: rewritten so that they pass the vocabulary check of this module
set_sense('s.kladdkaka.1', defSv='En svensk kaka av choklad som är mjuk och lite blöt inuti.', defJa='{中|なか}がしっとりやわらかい、スウェーデンのチョコレートケーキ。',
  examples=[{'sv': 'Kladdkaka är gott med glass.', 'ja': 'クラッドカーカはアイスクリームといっしょだとおいしいです。'}])
set_sense('s.semla.1', defSv='En bulle med kardemumma, fylld med mandel och en mjuk, vit fyllning av mjölk. Man äter den i februari och mars.',
  defJa='カルダモン{風味|ふうみ}のパンに、アーモンドと{牛乳|ぎゅうにゅう}から{作|つく}るやわらかい{白|しろ}いクリームをつめたもの。2{月|がつ}と3{月|がつ}に{食|た}べる。')
set_sense('s.lussekatt.1', defSv='En gul bulle med saffran som man äter i december.', defJa='12{月|がつ}に{食|た}べる、サフラン{入|い}りの{黄色|きいろ}いパン。')
set_sense('s.prinsesstårta.1', defSv='En svensk tårta som är grön ovanpå och mjuk och söt inuti.', defJa='{上|うえ}が{緑色|みどりいろ}で、{中|なか}がやわらかくて{甘|あま}い、スウェーデンのケーキ。')

E = [
n('fikabröd', 'ett fikabrödet - -', 'A2',
  s('フィーカのお{菓子|かし}・パン', 'Bullar, kakor och annat sött som man äter till kaffe eller te.',
    'コーヒーや{紅茶|こうちゃ}と{一緒|いっしょ}に{食|た}べるパンやクッキーなど{甘|あま}いもの。',
    'Vem tar med fikabröd till mötet i morgon?', '{明日|あした}の{会議|かいぎ}に、{誰|だれ}がお{菓子|かし}を{持|も}ってくる？',
    tags=['mat', 'vardag'],
    expl=('Fikabröd är ett ord för allt sött som man äter till fikat, inte bara bröd. Det används inte i plural: man säger mycket fikabröd, inte många fikabröd.',
          '「fikabröd」はフィーカのときに{食|た}べる{甘|あま}いもの{全部|ぜんぶ}を{指|さ}し、パンだけではありません。{複数形|ふくすうけい}にはせず、「mycket fikabröd（たくさんのお{菓子|かし}）」と{言|い}います。')),
  inv='SO'),
n('havremjölk', 'en havremjölken - -', 'A2',
  s('オーツミルク', 'En dryck av havre och vatten som många har i kaffet i stället för mjölk.',
    'オーツ{麦|むぎ}と{水|みず}から{作|つく}る{飲|の}み{物|もの}。{牛乳|ぎゅうにゅう}の{代|か}わりにコーヒーに{入|い}れる{人|ひと}が{多|おお}い。',
    'Har ni havremjölk till kaffet?', 'コーヒー{用|よう}のオーツミルクはありますか。',
    tags=['mat'],
    expl=('Havremjölk är mycket vanlig i Sverige, både hemma och på kaféer. Den kommer inte från djur, så den passar den som inte dricker vanlig mjölk.',
          'オーツミルクはスウェーデンではとても{一般的|いっぱんてき}で、{家|いえ}でもカフェでも{飲|の}まれています。{動物|どうぶつ}から{作|つく}られていないので、{普通|ふつう}の{牛乳|ぎゅうにゅう}を{飲|の}まない{人|ひと}に{向|む}いています。')),
  inv='SO'),
n('chokladboll', 'en chokladbollen chokladbollar chokladbollarna', 'A2',
  s('チョコボール（{菓子|かし}）', 'En liten rund kaka av havre, smör, socker och choklad.',
    'オーツ{麦|むぎ}、バター、{砂糖|さとう}、チョコレートで{作|つく}る{小|ちい}さな{丸|まる}いお{菓子|かし}。',
    'Barnen rullade chokladbollar i köket.', '{子|こ}どもたちは{台所|だいどころ}でチョコボールを{丸|まる}めました。',
    tags=['mat'],
    expl=('Chokladbollar bakar man inte i ugnen: man blandar allt och rullar små bollar med händerna. Därför är det ofta det första som svenska barn lär sig göra i köket.',
          'チョコボールはオーブンで{焼|や}きません。{材料|ざいりょう}を{全部|ぜんぶ}{混|ま}ぜて、{手|て}で{小|ちい}さく{丸|まる}めます。そのため、スウェーデンの{子|こ}どもが{台所|だいどころ}で{最初|さいしょ}に{覚|おぼ}えるお{菓子|かし}であることがよくあります。')),
  inv='SO'),
n('mazarin', 'en mazarinen mazariner mazarinerna', 'B1',
  s('マザリン（アーモンド{菓子|がし}）', 'En liten kaka med en fyllning av mandel och ett lager vitt socker ovanpå.',
    'アーモンドのフィリングが{入|はい}り、{上|うえ}に{白|しろ}い{砂糖|さとう}がかかった{小|ちい}さなお{菓子|かし}。',
    'Hon köpte två mazariner till kaffet.', '{彼女|かのじょ}はコーヒーと{一緒|いっしょ}に{食|た}べるマザリンを2つ{買|か}いました。',
    tags=['mat'],
    expl=('En mazarin ser ut som en liten tårta, men den är fast och söt, med smak av mandel. Man hittar den i nästan alla svenska kaféer och affärer.',
          'マザリンは{小|ちい}さなタルトのように{見|み}えますが、しっかりしていて{甘|あま}く、アーモンドの{味|あじ}がします。スウェーデンのほとんどのカフェや{店|みせ}で{売|う}られています。')),
  inv='SO'),
]

words = ['s.fikabröd.1', 's.sju-sorters-kakor.1', 's.kaffebryggare.1', 's.havremjölk.1', 's.kladdkaka.1', 's.semla.1', 's.chokladboll.1', 's.lussekatt.1', 's.prinsesstårta.1', 's.mazarin.1']
reading = ('Fika i korridoren', [
  'Det är Saras födelsedag, och alla i korridoren har fika i det gemensamma köket. Johan sätter på kaffebryggaren, och Ali ställer fram havremjölk, eftersom han inte dricker vanlig mjölk.',
  'Alla har tagit med fikabröd. Elin har gjort chokladbollar, som man inte ens behöver baka i ugnen. Kenji har köpt mazariner och en stor prinsesstårta i affären. – En grön tårta? frågar han. Är det normalt?',
  '– Min mormor bakade alltid sju sorters kakor när hon fick gäster, säger Sara. Men jag har bara gjort en kladdkaka.',
  'Kenji vill veta vilket fikabröd som är svenskast. – Det beror på när på året det är, säger Johan. I februari äter alla semlor, och i december lussekatter. Men kanelbullar kan man äta när som helst.'],
  [ch('q1', 'detail', 'Varför ställer Ali fram havremjölk?', ['Han dricker inte vanlig mjölk', 'Sara tycker mest om den', 'Det finns ingen kaffe', 'Han har bakat med den'],
      'Johan sätter på kaffebryggaren, och Ali ställer fram havremjölk, eftersom han inte dricker vanlig mjölk.', 'アリは{普通|ふつう}の{牛乳|ぎゅうにゅう}を{飲|の}まないからです。'),
   ch('q2', 'usage', 'Vad är speciellt med chokladbollar, enligt texten?', ['Man behöver inte baka dem i ugnen', 'De är gröna', 'Man äter dem bara i december', 'De är mycket svåra att göra'],
      'Elin har gjort chokladbollar, som man inte ens behöver baka i ugnen.', 'チョコボールはオーブンで{焼|や}く{必要|ひつよう}がありません。'),
   ch('q3', 'detail', 'Vad har Sara bakat?', ['En kladdkaka', 'Sju sorters kakor', 'Lussekatter', 'En prinsesstårta'],
      'Men jag har bara gjort en kladdkaka.', 'サラはクラッドカーカを{作|つく}りました。'),
   tf('q4', 'inference', 'Kenji har sett en prinsesstårta många gånger förut.', False,
      'En grön tårta? frågar han. Är det normalt?', 'ケンジは{緑|みどり}のケーキに{驚|おどろ}いています。'),
   ch('q5', 'usage', 'När äter man lussekatter, enligt Johan?', ['I december', 'I februari', 'När som helst', 'På födelsedagar'],
      'I februari äter alla semlor, och i december lussekatter.', 'ルッセカットは12{月|がつ}に{食|た}べます。')])
conv = ('Ni pratar om fika och söta saker i Sverige och i Japan.',
  ['Vilket svenskt fikabröd tycker du bäst om?', 'Har du bakat något svenskt? Hur gick det?', 'Vilka japanska sötsaker äter man bara vid en viss tid på året?', 'Dricker du kaffe med mjölk, havremjölk eller utan något?'])
kmod('fikabrod-och-kakor', 'フィーカのお{菓子|かし}',
  'Hur man pratar om fikabordet: vad man bjuder på och dricker, vilka bullar och kakor som hör till vilken tid på året, och vad man tar med när kompisar fikar tillsammans.',
  'フィーカのテーブルについて{話|はな}せるようになります。{何|なに}を{出|だ}して{何|なに}を{飲|の}むか、どのパンやお{菓子|かし}が{一年|いちねん}のどの{時期|じき}のものか、{友|とも}だちとフィーカをするときに{何|なに}を{持|も}っていくかです。',
  'A2', words, reading, conv, E)
