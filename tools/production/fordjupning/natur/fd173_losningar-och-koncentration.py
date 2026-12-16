import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur stark är en lösning?', [
 'När ett ämne har löst sig i en vätska har man fått en lösning. Saltvatten är ett bra exempel: saltet syns inte längre, men det finns kvar i vattnet. För att beskriva en lösning behöver man veta hur mycket av ämnet som finns i den. Det kallas koncentration.',
 'Koncentrationen kan anges på flera sätt. I vardagen använder man ofta procent, alltså hundradelar. För mindre mängder används promille, som betyder tusendelar. Havsvatten har ungefär 35 promille salt, och polisen mäter hur många promille alkohol en bilförare har i blodet. I kemi anger man oftast koncentrationen i mol per liter. En mol är ett bestämt antal partiklar, ungefär 6 · 10²³.',
 'En koncentrerad lösning innehåller mycket av ämnet och lite vatten. Koncentrerad saft och koncentrerat tvättmedel är starka, så man behöver bara lite. Om man häller i vatten blir lösningen utspädd. Mängden ämne är densamma, men den fördelar sig i mer vätska, och koncentrationen blir lägre.',
 'Därför står det ofta ett blandningsförhållande på flaskan, till exempel 1:4. Det betyder en del saft och fyra delar vatten. På ett tvättmedel står i stället en dosering, alltså hur mycket man ska ta till en tvätt. Tar man för mycket blir det inte renare, men det blir sämre för miljön.',
 'Vissa lösningar har en särskild uppgift. En buffertlösning håller pH-värdet stabilt, även om man tillsätter lite syra eller bas. Blodet är en sådan lösning. Hos en frisk människa ligger pH-värdet nästan alltid mellan 7,35 och 7,45, och det är viktigt för att kroppen ska fungera.'],
 [ch('q1', 'detail', 'Vad betyder promille?', ['Tusendelar', 'Hundradelar', 'Gram per liter', 'Mol per liter'],
     'För mindre mängder används promille, som betyder tusendelar.', 'パーミルは1000{分|ぶん}の1を{表|あらわ}します。'),
  tf('q2', 'detail', 'När man späder ut en lösning blir det mindre av ämnet i den.', False,
     'Mängden ämne är densamma, men den fördelar sig i mer vätska, och koncentrationen blir lägre.', '{薄|うす}めても{物質|ぶっしつ}の{量|りょう}は{同|おな}じです。{液体|えきたい}が{増|ふ}えるので{濃度|のうど}が{下|さ}がります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Läs … på förpackningen innan du tvättar.”', ['doseringen', 'promillen', 'buffertlösningen', 'molen'],
     'På ett tvättmedel står i stället en dosering, alltså hur mycket man ska ta till en tvätt.', '{洗剤|せんざい}の{包装|ほうそう}には{使用量|しようりょう}が{書|か}いてあります。'),
  ch('q4', 'inference', 'Du har saft med blandningsförhållandet 1:4 och tar 1 dl saft. Hur mycket vatten behöver du?', ['4 dl', '1 dl', '5 dl', '2 dl'],
     'Det betyder en del saft och fyra delar vatten.', '1:4は、シロップ1に{対|たい}して{水|みず}4という{意味|いみ}です。'),
  tf('q5', 'inference', 'Blodets pH-värde ändras mycket när vi äter sur mat.', False,
     'Hos en frisk människa ligger pH-värdet nästan alltid mellan 7,35 och 7,45, och det är viktigt för att kroppen ska fungera.', '{血液|けつえき}は{緩衝液|かんしょうえき}なので、pH{値|ち}はほとんど{変|か}わりません。')])
conv = ('Ni pratar om lösningar och koncentration i vardagen.',
 ['Hur starkt blandar du saft eller kaffe?', 'Läser du doseringen på tvättmedel och rengöringsmedel? Varför?',
  'Vilka regler om alkohol och bilkörning finns i Japan?', 'Var i vardagen möter du procent och promille?'])
fd(173, 'losningar-och-koncentration', 'Lösningar och koncentration', '{溶液|ようえき}と{濃度|のうど}',
   'Lär dig beskriva hur stark en lösning är, förstå procent, promille och mol, och följa ett blandningsförhållande eller en dosering.',
   '{溶液|ようえき}の{濃|こ}さを{説明|せつめい}し、パーセント、パーミル、モルを{理解|りかい}し、{混合比|こんごうひ}や{使用量|しようりょう}に{従|したが}えるようになります。',
   'B2', reading, conv, tags=['kemi', 'lösningar'])
