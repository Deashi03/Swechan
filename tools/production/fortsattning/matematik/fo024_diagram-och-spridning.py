import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Rätt diagram för rätt data', [
 'Siffror i en tabell kan vara svåra att läsa. Ett diagram visar samma data så att man förstår den snabbare. Men vilket diagram ska man välja? Det beror på vad man vill visa.',
 'Ett stapeldiagram passar bra när man vill jämföra grupper, till exempel hur många som åker buss, cyklar eller går. Varje stapel visar en grupp. Ju högre stapel, desto fler personer. Ett cirkeldiagram visar i stället hur stor andel varje grupp är av helheten. Ett linjediagram lämpar sig för att visa förändringar över tid, till exempel temperaturen varje månad under ett år.',
 'Ett stolpdiagram ser ut som ett stapeldiagram, men stolparna är smala linjer. Det används ofta för tal som man räknar, till exempel antal syskon. Ett histogram har breda staplar utan mellanrum. Varje stapel visar ett intervall, till exempel längder mellan 150 och 160 centimeter.',
 'Ett diagram visar också spridning, alltså hur mycket värdena skiljer sig åt. Tänk på två klasser som har samma medelvärde på ett prov. I den ena klassen har nästan alla fått mellan 20 och 25 poäng. I den andra är resultaten utspridda från 4 till 38 poäng. I ett histogram syns skillnaden direkt: staplarna står tätt i mitten för den första klassen men är låga och breda för den andra.',
 'För att beskriva spridningen med ett tal använder man ett spridningsmått. Ett vanligt och lätt spridningsmått är variationsbredden, skillnaden mellan det största och det minsta värdet. För den andra klassen är den 38 − 4 = 34 poäng.'],
 [ch('q1', 'usage', 'Vilket diagram passar bäst för att visa förändringar över tid?', ['Ett linjediagram', 'Ett cirkeldiagram', 'Ett stolpdiagram', 'Ett histogram'],
     'Ett linjediagram lämpar sig för att visa förändringar över tid, till exempel temperaturen varje månad under ett år.', '{時間|じかん}による{変化|へんか}には{折|お}れ{線|せん}グラフが{向|む}いています。'),
  ch('q2', 'detail', 'Vad visar ett cirkeldiagram?', ['Hur stor andel varje grupp är av helheten', 'Hur temperaturen ändras under ett år', 'Hur många syskon varje person har', 'Längder i olika intervall'],
     'Ett cirkeldiagram visar i stället hur stor andel varje grupp är av helheten.', '{円|えん}グラフは、それぞれのグループが{全体|ぜんたい}に{占|し}める{割合|わりあい}を{示|しめ}します。'),
  tf('q3', 'detail', 'I ett histogram står staplarna utan mellanrum.', True,
     'Ett histogram har breda staplar utan mellanrum.', 'ヒストグラムの{棒|ぼう}にはすき{間|ま}がありません。'),
  tf('q4', 'inference', 'Två klasser med samma medelvärde har alltid samma spridning.', False,
     'I den andra är resultaten utspridda från 4 till 38 poäng.', '{平均値|へいきんち}が{同|おな}じでも、{一|ひと}つのクラスは{結果|けっか}がまとまり、もう{一|ひと}つは{散|ち}らばっています。'),
  ch('q5', 'detail', 'Hur stor är variationsbredden för den andra klassen?', ['34 poäng', '38 poäng', '25 poäng', '5 poäng'],
     'För den andra klassen är den 38 − 4 = 34 poäng.', '38 − 4 ＝ 34 {点|てん}です。')])
conv = ('Ni pratar om diagram som ni har sett i nyheter, på jobbet eller i skolan.',
 ['Vilken sorts diagram ser du oftast i nyheterna?', 'Vilket diagram skulle du välja för att visa hur du använder din tid under en dag?',
  'Har du sett ett diagram som var svårt att förstå? Varför?', 'Hur skulle resultaten i din klass eller grupp skilja sig åt på ett svårt prov?'])
fo(24, 'diagram-och-spridning', 'Diagram och spridning', 'グラフとばらつき',
   'Lär dig välja ett diagram som passar det du vill visa och beskriva hur mycket resultat i en datamängd skiljer sig från varandra.',
   '{示|しめ}したい{内容|ないよう}に{合|あ}ったグラフを{選|えら}び、データの{結果|けっか}がどのくらいばらついているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'statistik'])
