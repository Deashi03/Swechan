import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Takeshi ändrar sina kostvanor', [
 'Takeshi har varit trött i flera veckor och har ont i halsen. Han går till vårdcentralen. Läkaren tittar i halsen med en spatel och säger att det bara är en vanlig förkylning. Men hon frågar också vad han äter.',
 '– Jag hoppar ofta över frukost, säger Takeshi. Sedan småäter jag hela dagen, mest kakor och chips. På kvällen äter jag skräpmat framför datorn.',
 '– Då har du nog inte en bra måltidsordning, säger läkaren. Försök att äta regelbundet: frukost, lunch och middag, och kanske ett mellanmål. Då får du jämnare energi.',
 'Hon ger honom fler råd. – Välj fullkornsprodukter, till exempel fullkornsbröd och havregryn. Fiberrik mat gör att man känner sig mätt länge. Var försiktig med sockerrika drycker, som läsk. Och tänk på portionsstorleken på kvällen.',
 'Nu har det gått en månad. Takeshi har nya kostvanor. Han äter frukost varje morgon och lagar middag själv. – Jag är mycket piggare, säger han. Men på fredagar äter jag fortfarande pizza!',
 ], [
  ch('q1', 'detail', 'Vad använder läkaren för att titta i halsen?', ['En spatel', 'En sked', 'En kamera', 'En lampa'],
     'Läkaren tittar i halsen med en spatel och säger att det bara är en vanlig förkylning.', '{舌圧子|ぜつあつし}を{使|つか}って{喉|のど}を{見|み}ます。'),
  tf('q2', 'detail', 'Takeshi äter alltid frukost.', False,
     '– Jag hoppar ofta över frukost, säger Takeshi.', 'タケシはよく{朝|あさ}ごはんを{抜|ぬ}きます。'),
  ch('q3', 'usage', 'Vad betyder det att Takeshi småäter?', ['Han äter lite då och då hela dagen.', 'Han äter mycket lite.', 'Han äter bara frukt.', 'Han äter tre stora måltider.'],
     'Sedan småäter jag hela dagen, mest kakor och chips.', '「småäta」は、ちゃんとした{食事|しょくじ}の{代|か}わりに、1{日中|にちじゅう}ちょこちょこ{食|た}べることです。'),
  ch('q4', 'detail', 'Varför är fiberrik mat bra enligt läkaren?', ['Man känner sig mätt länge.', 'Den är billig.', 'Den smakar sött.', 'Den är lätt att laga.'],
     'Fiberrik mat gör att man känner sig mätt länge.', '{食物繊維|しょくもつせんい}の{多|おお}い{食|た}べ{物|もの}は、{長|なが}い{間|あいだ}お{腹|なか}がいっぱいに{感|かん}じられるからです。'),
  tf('q5', 'inference', 'De nya kostvanorna har gett Takeshi mer energi.', True,
     '– Jag är mycket piggare, säger han.', '{食習慣|しょくしゅうかん}を{変|か}えて、ずっと{元気|げんき}になりました。'),
 ])
conv = ('Ni pratar om mat och kostvanor.',
 ['Äter du regelbundet, eller småäter du ofta?', 'Vilken skräpmat är svårast att låta bli?', 'Vad äter du till frukost?', 'Vad är skillnaden mellan svenska och japanska måltider?'])
v3(208, 'naring-och-kostvanor', 'Näring och kostvanor', '{栄養|えいよう}と{食習慣|しょくしゅうかん}',
   'Lär dig beskriva hur och när du äter, förstå råd om nyttig mat och prata om hur man kan ändra sina kostvanor.',
   'いつどのように{食|た}べているかを{説明|せつめい}し、{体|からだ}によい{食|た}べ{物|もの}についての{助言|じょげん}を{理解|りかい}し、{食習慣|しょくしゅうかん}をどう{変|か}えられるかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'mat', 'vanor'])
