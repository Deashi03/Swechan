import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('När ljuset byter riktning', [
 'Ljus går rakt fram genom luften. Om det träffar ett ogenomskinligt ämne, som trä, kommer det inte igenom alls. Men när ljuset går in i ett genomskinligt ämne, som vatten eller glas, kan det byta riktning vid gränsytan. Det kallas brytning.',
 'Brytningen beror på att ljushastigheten är olika i olika ämnen. I vatten och glas går ljuset långsammare än i luft. Man mäter infallsvinkeln och brytningsvinkeln mot en linje som står vinkelrätt mot ytan. När ljuset går från luft till vatten blir brytningsvinkeln mindre än infallsvinkeln.',
 'Brytning ser man ofta i vardagen. Ett sugrör i ett glas vatten ser ut att vara knäckt precis vid ytan. Fiskarna i ett akvarium ser ut att vara på ett annat ställe än där de faktiskt är.',
 'Brytningen gör också att vatten ser grundare ut än det är. En sjö som ser grund ut kan alltså vara ganska djup. Därför ska man vara försiktig innan man hoppar i.',
 'Även luften bryter ljuset lite. Vid solnedgången kan vi därför se solen en kort stund efter att den egentligen redan har gått ner.'],
 [ch('q1', 'usage', 'Vad kallas det när ljuset byter riktning vid gränsytan mellan två ämnen?', ['Brytning', 'Reflektion', 'Ljushastighet', 'Solnedgång'],
     'Men när ljuset går in i ett genomskinligt ämne, som vatten eller glas, kan det byta riktning vid gränsytan. Det kallas brytning.', '{境界面|きょうかいめん}で{光|ひかり}の{方向|ほうこう}が{変|か}わることを「brytning（{屈折|くっせつ}）」と{言|い}います。'),
  tf('q2', 'detail', 'Ljuset går snabbare i vatten än i luft.', False,
     'I vatten och glas går ljuset långsammare än i luft.', '{水|みず}やガラスの{中|なか}では、{光|ひかり}は{空気中|くうきちゅう}より{遅|おそ}くなります。'),
  ch('q3', 'detail', 'Hur ser ett sugrör i ett glas vatten ut?', ['Knäckt vid ytan', 'Längre än vanligt', 'Mycket kortare', 'Ogenomskinligt'],
     'Ett sugrör i ett glas vatten ser ut att vara knäckt precis vid ytan.', '{水|みず}の{入|はい}ったコップの{中|なか}のストローは、{水面|すいめん}のところで{折|お}れて{見|み}えます。'),
  ch('q4', 'inference', 'Varför ska man vara försiktig innan man hoppar i en sjö?', ['Den kan vara djupare än den ser ut', 'Ljuset kan blända', 'Vattnet är ogenomskinligt', 'Fiskarna syns inte'],
     'En sjö som ser grund ut kan alltså vara ganska djup.', '{屈折|くっせつ}のせいで{水|みず}は{実際|じっさい}より{浅|あさ}く{見|み}えるので、{思|おも}ったより{深|ふか}いことがあるからです。'),
  tf('q5', 'inference', 'Vid solnedgången kan vi se solen fast den redan har gått ner.', True,
     'Vid solnedgången kan vi därför se solen en kort stund efter att den egentligen redan har gått ner.', '{空気|くうき}が{光|ひかり}を{少|すこ}し{屈折|くっせつ}させるので、{沈|しず}んだあともしばらく{太陽|たいよう}が{見|み}えます。')])
conv = ('Ni pratar om ljus och vatten i vardagen.',
 ['Har du sett att något i vatten ser ut att vara på fel ställe? När?', 'Har du ett akvarium, eller har du haft det?',
  'Var har du sett den vackraste solnedgången?', 'Hur vet man om en sjö är djup eller grund innan man badar?'])
fo(116, 'ljus-som-bryts', 'Ljus som bryts', '{屈折|くっせつ}する{光|ひかり}',
   'Lär dig förklara varför ljuset byter riktning när det går från luft till vatten och hur det påverkar det vi ser i vardagen.',
   '{光|ひかり}が{空気|くうき}から{水|みず}に{入|はい}るとなぜ{方向|ほうこう}を{変|か}えるのか、そしてそれがふだん{見|み}えるものにどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'fysik', 'ljus'])
