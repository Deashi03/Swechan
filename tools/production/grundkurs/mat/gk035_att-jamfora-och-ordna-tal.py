import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.storleksordning.2', examples=[{'sv': 'Priset är i storleksordningen tusen kronor.', 'ja': '{値段|ねだん}は{千|せん}クローナぐらいです。'}])
# s.betydligt.1 (från m.jamfora-storlekar): bruksanteckningen utan enorm
fix('s.betydligt.1', usageNote={
    'sv': 'Betydligt står före ett adjektiv som jämför: betydligt dyrare. Ordet mycket kan stå på samma plats: mycket dyrare. Jämförelse och i jämförelse med säger vad man jämför med, men inte hur stor skillnaden är.',
    'ja': 'betydligt は{比較級|ひかくきゅう}の{形容詞|けいようし}の{前|まえ}に{置|お}きます：「ずっと{高|たか}い」。mycket も{同|おな}じ{位置|いち}に{置|お}けます：mycket dyrare。jämförelse や i jämförelse med は{何|なに}と{比|くら}べるかを{表|あらわ}しますが、{違|ちが}いの{大|おお}きさは{表|あらわ}しません。'})
# s.i-tabellform.1 (från m.datamangder): utan uppställt och kolumner
fix('s.i-tabellform.1', defSv='Skrivet som en tabell, med värdena i rader och under varandra.',
    defJa='{値|あたい}を{行|ぎょう}に{並|なら}べ、{上下|じょうげ}にもそろえた{表|ひょう}の{形|かたち}で。',
    explanation={'sv': 'I tabellform betyder att något är skrivet som en tabell, med värdena i rader och under varandra. Man kan skriva samma resultat som en lång text eller i tabellform. I en tabell är det lätt att hitta ett visst värde.',
                 'ja': '「i tabellform」は、{値|あたい}を{行|ぎょう}に{並|なら}べ、{上下|じょうげ}にもそろえた{表|ひょう}の{形|かたち}で{書|か}いてあるという{意味|いみ}です。{同|おな}じ{結果|けっか}を{長|なが}い{文章|ぶんしょう}で{書|か}くことも、{表|ひょう}の{形|かたち}で{示|しめ}すこともできます。{表|ひょう}にすると、ほしい{値|あたい}がすぐに{見|み}つかります。'})
reading = ('Att jämföra och ordna tal', [
 'När man jämför två tal, kan man använda tre tecken. Tecknet > betyder större än, som i 8 > 5. Tecknet < betyder mindre än, som i 3 < 9. Tecknet = betyder lika med, som i 2 + 3 = 5. Om två tal är lika stora, skriver man alltså = mellan dem.',
 'Ibland ska man skriva flera tal i storleksordning. Då kan man göra det i stigande ordning, från det minsta till det största: 2, 5, 9, 14. Eller så gör man det i fallande ordning, från det största till det minsta: 14, 9, 5, 2.',
 'När talen står i ordning, är det lätt att hitta det största och det minsta talet. I listan 14, 9, 5, 2 är 14 störst och 9 näst störst. Det minsta talet är 2.',
 'Ett tal kan också ligga mittemellan två andra tal. Talet 5 ligger mittemellan 2 och 8. Skillnaden mellan 2 och 5 är lika stor som skillnaden mellan 5 och 8. Man hittar det genom att lägga ihop talen och dela med två: 2 + 8 = 10, och 10 delat med 2 är 5.',
 'Om man har många tal, kan man skriva dem i tabellform. Kenji har skrivit upp temperaturen i tre städer en dag i januari. I Kiruna var det −12 grader, i Stockholm −2 och i Malmö 3 grader. I tabellen ser man snabbt att det var betydligt kallare i Kiruna än i Malmö. I fallande ordning blir det Malmö, Stockholm, Kiruna.'],
 [ch('q1', 'detail', 'Vilket tecken betyder mindre än?', ['<', '>', '=', '+'],
     'Tecknet < betyder mindre än, som i 3 < 9.', '「<」は「mindre än（〜より{小|ちい}さい）」という{意味|いみ}です。'),
  ch('q2', 'usage', 'Vilket uttryck passar? ”Talen 2, 5, 9, 14 står …”', ['i stigande ordning', 'i fallande ordning', 'i tabellform', 'mittemellan'],
     'Då kan man göra det i stigande ordning, från det minsta till det största: 2, 5, 9, 14.', '{小|ちい}さい{数|かず}から{大|おお}きい{数|かず}へ{並|なら}んでいるので、「i stigande ordning（{小|ちい}さい{順|じゅん}に）」です。'),
  ch('q3', 'inference', 'Vilket tal ligger mittemellan 4 och 10?', ['7', '6', '5', '14'],
     'Man hittar det genom att lägga ihop talen och dela med två: 2 + 8 = 10, och 10 delat med 2 är 5.', '4＋10＝14で、14を2で{割|わ}ると7になります。'),
  tf('q4', 'detail', 'I listan 14, 9, 5, 2 är 9 näst störst.', True,
     'I listan 14, 9, 5, 2 är 14 störst och 9 näst störst.', 'いちばん{大|おお}きいのは14で、2{番目|ばんめ}に{大|おお}きいのは9です。'),
  tf('q5', 'inference', 'Det var varmare i Stockholm än i Kiruna.', True,
     'I Kiruna var det −12 grader, i Stockholm −2 och i Malmö 3 grader.', '−2は−12より{大|おお}きいので、ストックホルムのほうが{暖|あたた}かかったです。')])
conv = ('Ni pratar om att jämföra och ordna saker, till exempel priser, temperaturer och längder.',
 ['Hur ordnar du saker hemma, till exempel böcker eller kläder?', 'När jämför du priser, och hur gör du det?',
  'Vilken stad i Japan är betydligt varmare eller kallare än den stad där du bor?', 'När är det bättre att visa tal i tabellform än i en text?'])
gk(35, 'att-jamfora-och-ordna-tal', 'Att jämföra och ordna tal', '{数|かず}を{比|くら}べて{並|なら}べる',
   'Lär dig jämföra tal med tecken och ord, ordna dem efter storlek åt båda hållen och hitta talet mittemellan två andra.',
   '{記号|きごう}と{言葉|ことば}で{数|かず}を{比|くら}べ、{大|おお}きさの{順|じゅん}にどちらの{向|む}きにも{並|なら}べ、2つの{数|かず}のちょうど{真|ま}ん{中|なか}の{数|かず}を{見|み}つけられるようになります。',
   'B1', reading, conv, tags=['matematik', 'tal'])
