import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.nässelutslag.1', explanation={'sv': 'Nässelutslag är röda eller vita fläckar som sticker upp lite från huden och kliar mycket. De ser ut som efter en brännässla, och därför heter de så. Man kan få dem av viss mat, av vissa mediciner, av kyla eller utan att man vet varför. Oftast går de över på några timmar eller dagar.',
    'ja': '「nässelutslag」は、{肌|はだ}から{少|すこ}し{盛|も}り{上|あ}がった{赤|あか}や{白|しろ}のしみで、とてもかゆいです。イラクサ（brännässla）に{触|さわ}ったあとのように{見|み}えるので、この{名前|なまえ}がついています。ある{種|しゅ}の{食|た}べ{物|もの}・{薬|くすり}・{寒|さむ}さが{原因|げんいん}のこともあれば、{原因|げんいん}がわからないこともあります。たいてい{数時間|すうじかん}から{数日|すうじつ}で{治|おさ}まります。'})
fix('s.torr-hud.1', defSv='Hud som har för lite vatten och inte känns mjuk.', defJa='{水分|すいぶん}が{足|た}りず、やわらかくない{肌|はだ}。')

reading = ('En vecka på landet', [
 'I juli bor Daniel och hans dotter Elsa en vecka i en röd stuga vid en sjö. Det är varmt och fint, men det finns många myggor.',
 'Redan första kvällen har Elsa tio myggbett på benen. Hon river sig hela tiden. – Försök att låta bli, säger Daniel. Då blir klådan bara värre.',
 'På onsdagen ramlar Elsa ner bland brännässlor bakom stugan. Hon får röda, kliande prickar på armarna och känner en stark sveda. Daniel tvättar armarna med kallt vatten, och efter en timme är det bättre.',
 'Daniel går mycket i nya skor och får en blåsa på hälen. Och efter middagen på torsdagen får han nässelutslag på halsen. – Det var nog räkorna, säger han. Han tar en medicin, och utslagen går över på några timmar.',
 'När de kommer hem är Elsas hud brun men också lite torr efter all sol och allt bad. – Vi har haft torr hud, utslag och myggbett, skrattar Daniel. Men det var den bästa veckan på hela året.',
 ], [
  ch('q1', 'detail', 'Var har Elsa sina myggbett?', ['På benen', 'I ansiktet', 'På magen', 'På händerna'],
     'Redan första kvällen har Elsa tio myggbett på benen.', '{最初|さいしょ}の{夜|よる}から、エルサは{脚|あし}を10か{所|しょ}{蚊|か}に{刺|さ}されています。'),
  ch('q2', 'usage', 'Varför ska Elsa inte riva sig?', ['Klådan blir värre då.', 'Det gör ont i naglarna.', 'Myggorna kommer tillbaka.', 'Pappa vill sova.'],
     'Då blir klådan bara värre.', 'かくと、かゆみがもっとひどくなるからです。'),
  tf('q3', 'detail', 'Daniel tvättar Elsas armar med varmt vatten.', False,
     'Daniel tvättar armarna med kallt vatten, och efter en timme är det bättre.', 'ダニエルは{冷|つめ}たい{水|みず}で{腕|うで}を{洗|あら}います。'),
  ch('q4', 'inference', 'Vad tror Daniel att nässelutslagen kommer av?', ['Räkorna han åt', 'De nya skorna', 'Brännässlorna', 'Solen'],
     '– Det var nog räkorna, säger han.', 'ダニエルは、じんましんの{原因|げんいん}はエビだったと{思|おも}っています。'),
  tf('q5', 'inference', 'Trots allt tycker Daniel att veckan var mycket bra.', True,
     'Men det var den bästa veckan på hela året.', 'ダニエルは「{今年|ことし}いちばんの{一週間|いっしゅうかん}だった」と{言|い}っています。'),
 ])
conv = ('Ni pratar om problem med huden på sommaren och på vintern.',
 ['Vad gör du när du har fått ett myggbett?', 'Finns det brännässlor där du bor? Har du rört vid en?', 'Hur tar du hand om huden när det är kallt och torrt?', 'Har du fått nässelutslag någon gång? Vet du varför?'])
v2(53, 'myggbett-utslag-och-klada', 'Myggbett, utslag och klåda', '{虫刺|むしさ}され、{発疹|ほっしん}、かゆみ',
   'Lär dig beskriva vanliga problem med huden, som myggbett och utslag, och säga hur det känns.',
   '{蚊|か}に{刺|さ}された{跡|あと}や{発疹|ほっしん}など、よくある{肌|はだ}のトラブルを{説明|せつめい}し、どんな{感|かん}じがするかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'sommar'])
