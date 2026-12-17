import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Den första lönen', [
 'När Elin sökte jobbet skrev hon ett löneanspråk på 38 000 kronor i månaden. Efter intervjun kom hon och företaget överens om en ingångslön på 37 000 kronor. Det är hennes månadslön, alltså samma lön varje månad. Hennes kollega Johan, som jobbar extra i butiken på helgerna, har i stället timlön.',
 'Företaget ska betala ut Elins första lön den 25 maj. Den dagen tittar hon på sin lönespecifikation. Där står hur hög lönen är före skatt, hur mycket skatt som har dragits och hur mycket som kommer in på kontot. Det som kommer in på kontot är mycket mindre än hon trodde.',
 'I maj arbetade Elin övertid två kvällar, så hon får också övertidsersättning. Johan, som jobbar på söndagar, får OB-tillägg. Säljarna på företaget har en lägre fast lön, men får provision på det de säljer.',
 'Företaget betalar också en del av de anställdas träning, och Elin tänker börja simma. Arbetsgivaren betalar dessutom in pengar till hennes pension varje månad.',
 'En gång om året har alla ett lönesamtal med sin chef. Där pratar man om vad man har gjort under året och om vilken lön man ska ha. Elin hoppas att hon ska få en löneförhöjning efter det första året.'],
 [ch('q1', 'detail', 'Vilken ingångslön fick Elin?', ['37 000 kronor', '38 000 kronor', '32 000 kronor', '25 000 kronor'],
     'Efter intervjun kom hon och företaget överens om en ingångslön på 37 000 kronor.', 'エリンの{初任給|しょにんきゅう}は37,000クローナです。'),
  ch('q2', 'usage', 'Vad kan man se på en lönespecifikation?', ['Hur mycket skatt som har dragits', 'Vilka som jobbar på företaget', 'När semestern börjar', 'Hur stort kontoret är'],
     'Där står hur hög lönen är före skatt, hur mycket skatt som har dragits och hur mycket som kommer in på kontot.', '{給与明細|きゅうよめいさい}には、{稼|かせ}いだ{金額|きんがく}、{引|ひ}かれた{税金|ぜいきん}、{口座|こうざ}に{入|はい}る{金額|きんがく}が{書|か}いてあります。'),
  tf('q3', 'detail', 'Johan får OB-tillägg för att han jobbar på söndagar.', True,
     'Johan, som jobbar på söndagar, får OB-tillägg.', 'ヨハンは{日曜日|にちようび}に{働|はたら}くので、{休日|きゅうじつ}{勤務|きんむ}{手当|てあて}をもらいます。'),
  tf('q4', 'inference', 'Elin trodde att hon skulle få mer pengar på kontot.', True,
     'Det som kommer in på kontot är mycket mindre än hon trodde.', '{口座|こうざ}に{入|はい}る{金額|きんがく}は、エリンが{思|おも}っていたよりずっと{少|すく}なかったです。'),
  ch('q5', 'inference', 'Varför har säljarna en lägre fast lön?', ['De får också provision på det de säljer.', 'De jobbar bara på helgerna.', 'De är nya på företaget.', 'De får övertidsersättning.'],
     'Säljarna på företaget har en lägre fast lön, men får provision på det de säljer.', '{営業担当者|えいぎょうたんとうしゃ}は、{売|う}ったものに{応|おう}じて{歩合|ぶあい}をもらうからです。')])
conv = ('Ni pratar om lön och förmåner på jobbet.',
 ['Vilket är viktigast för dig: hög lön eller bra förmåner?', 'Hur förbereder man sig inför ett lönesamtal?',
  'Är det vanligt att prata om sin lön i ditt land?', 'Skulle du vilja ha provision i stället för fast lön? Varför, eller varför inte?'])
v3(46, 'fran-loneansprak-till-loneforhojning', 'Från löneanspråk till löneförhöjning', '{希望給与|きぼうきゅうよ}から{昇給|しょうきゅう}まで',
   'Lär dig prata om lönen på ett svenskt jobb: vad du begär när du söker, vad som står på lönespecifikationen och hur du får högre lön.',
   'スウェーデンの{職場|しょくば}の{給料|きゅうりょう}について{話|はな}せるようになります。{応募|おうぼ}するときに{何|なに}を{希望|きぼう}するか、{給与明細|きゅうよめいさい}に{何|なに}が{書|か}いてあるか、どうすれば{給料|きゅうりょう}が{上|あ}がるかを{学|まな}びます。',
   'B1', reading, conv, tags=['vardag', 'arbete', 'lön'])
