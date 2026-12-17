import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.linjär-sökning.1',
 examples=[{'sv': 'Med linjär sökning kan det ta lång tid att hitta ett namn i en lång lista.', 'ja': '{線形探索|せんけいたんさく}では、{長|なが}いリストから{名前|なまえ}を{見|み}つけるのに{時間|じかん}がかかることがあります。'},
  {'sv': 'En linjär sökning fungerar också när listan inte står i ordning.', 'ja': '{線形探索|せんけいたんさく}は、リストが{順番|じゅんばん}に{並|なら}んでいなくても{使|つか}えます。'}],
 explanation={
 'sv': 'Vid linjär sökning börjar man med den första saken och fortsätter en i taget tills man hittar det man letar efter. Listan behöver inte stå i ordning. Om listan är dubbelt så lång tar det i genomsnitt dubbelt så lång tid.',
 'ja': '「linjär sökning」では、{最初|さいしょ}のものから{始|はじ}めて、{探|さが}しているものが{見|み}つかるまで{一|ひと}つずつ{進|すす}みます。リストが{順番|じゅんばん}に{並|なら}んでいる{必要|ひつよう}はありません。リストが{二倍|にばい}{長|なが}くなると、{平均|へいきん}して{二倍|にばい}の{時間|じかん}がかかります。'})
fix('s.binär-sökning.1',
 defSv='Ett sätt att söka i en lista som står i ordning, där man tittar i mitten och sedan bara fortsätter med den halva där svaret kan finnas.',
 explanation={
 'sv': 'Binär sökning fungerar bara om listan står i ordning. Man jämför med saken i mitten: är det man söker mindre, fortsätter man i den första halvan, annars i den andra. Varje steg halverar det som är kvar, så även mycket långa listor går snabbt. Leken där man gissar ett tal och får svaret ”högre” eller ”lägre” bygger på samma idé.',
 'ja': '「binär sökning」は、リストが{順番|じゅんばん}に{並|なら}んでいるときだけ{使|つか}えます。{真|ま}ん{中|なか}のものと{比|くら}べて、{探|さが}しているものが{小|ちい}さければ{前|まえ}の{半分|はんぶん}、そうでなければ{後|うし}ろの{半分|はんぶん}で{続|つづ}けます。{一回|いっかい}ごとに{残|のこ}りが{半分|はんぶん}になるので、とても{長|なが}いリストでもすぐに{見|み}つかります。{数|かず}を{当|あ}てて「もっと{大|おお}きい」「もっと{小|ちい}さい」と{答|こた}えてもらう{遊|あそ}びも、{同|おな}じ{考|かんが}え{方|かた}です。'})
fix('s.rekursion.1', examples=[
 {'sv': 'Rekursion är vanligt i datorprogram.', 'ja': '{再帰|さいき}はコンピューターのプログラムでよく{使|つか}われます。'},
 {'sv': 'Datorprogrammet använder rekursion för att gå igenom alla mappar.', 'ja': 'そのプログラムは、すべてのフォルダーを{調|しら}べるのに{再帰|さいき}を{使|つか}います。'}])
fix('s.fraktal.1',
 examples=[{'sv': 'En snöflinga kan se ut nästan som en fraktal.', 'ja': '{雪|ゆき}の{結晶|けっしょう}はほとんどフラクタルのように{見|み}えることがあります。'},
  {'sv': 'Kustlinjer liknar fraktaler: de ser ungefär likadana ut på nära och på långt håll.', 'ja': '{海岸線|かいがんせん}はフラクタルに{似|に}ています。{近|ちか}くから{見|み}ても{遠|とお}くから{見|み}ても、だいたい{同|おな}じように{見|み}えます。'}],
 explanation={
 'sv': 'I en fraktal kommer samma form tillbaka om och om igen i mindre och mindre storlek. Man kan rita en fraktal med en regel som man använder om och om igen, till exempel genom att dela en triangel i mindre trianglar och göra samma sak med varje ny triangel. I naturen liknar snöflingor, blixtar och kustlinjer fraktaler.',
 'ja': '「fraktal」では、{同|おな}じ{形|かたち}がどんどん{小|ちい}さくなりながらくり{返|かえ}されます。たとえば{三角形|さんかっけい}を{小|ちい}さな{三角形|さんかっけい}に{分|わ}け、{新|あたら}しい{三角形|さんかっけい}にも{同|おな}じことをする、という{決|き}まりを{何度|なんど}も{使|つか}って{描|か}くことができます。{自然|しぜん}の{中|なか}では、{雪|ゆき}の{結晶|けっしょう}、{稲妻|いなずま}、{海岸線|かいがんせん}などがフラクタルに{似|に}ています。'})
fix('s.sorteringsalgoritm.1',
 defSv='Ett sätt för en dator att ställa saker i en bestämd ordning, till exempel tal från minst till störst.',
 defJa='コンピューターが、{数|かず}を{小|ちい}さい{順|じゅん}に{並|なら}べるなど、ものを{決|き}まった{順番|じゅんばん}に{並|なら}べる{方法|ほうほう}。',
 explanation={
 'sv': 'En sorteringsalgoritm tar en lista där sakerna ligger i fel ordning och ger tillbaka samma saker i ordning, till exempel i alfabetisk ordning eller efter storlek. Det finns många olika sätt att göra det. Enkla sätt jämför alla saker med alla andra och blir långsamma för långa listor, medan bättre sätt delar upp listan i mindre delar.',
 'ja': '「sorteringsalgoritm」は、ばらばらのリストを{受|う}け{取|と}り、アルファベット{順|じゅん}や{大|おお}きさの{順|じゅん}などに{並|なら}べて{返|かえ}します。いろいろな{方法|ほうほう}があります。{簡単|かんたん}な{方法|ほうほう}は、すべてをほかのすべてと{比|くら}べるので{長|なが}いリストでは{遅|おそ}くなります。よりよい{方法|ほうほう}はリストを{小|ちい}さな{部分|ぶぶん}に{分|わ}けます。'})
reading = ('Problem inuti problem', [
 'När man letar efter något i en lista gör man en sökning. Det lättaste sättet är linjär sökning: man tittar på en sak i taget, från början till slutet. Om listan är lång kan det ta lång tid.',
 'Om namnen står i alfabetisk ordning kan man i stället använda binär sökning. Man tittar på namnet i mitten och fortsätter sedan bara i den halva där namnet kan finnas. Därför är det viktigt med en bra sorteringsalgoritm, som ställer saker i ordning snabbt.',
 'Många sådana metoder bygger på rekursion. Man löser ett problem genom att först lösa en mindre del av samma problem. En bild för rekursion är en matrjosjka: inuti varje docka finns en mindre docka, tills man kommer till den minsta, som inte går att öppna. I en rekursion kallas det sista och lättaste fallet basfallet. Utan basfall skulle det aldrig ta slut.',
 'Även en talföljd kan beskrivas med rekursion. Ett glas te som är 81 grader står i ett rum där det är 21 grader. Varje minut minskar skillnaden mot rumstemperatur med en tiondel: 81, 75, 69,6 och så vidare. Varje tal räknas ut från det förra, och talföljden närmar sig 21 grader.',
 'I geometrin ger rekursion figurer som kallas fraktaler. Där ser varje liten del ut som hela figuren i mindre storlek.'],
 [ch('q1', 'detail', 'Hur gör man vid linjär sökning?', ['Tittar på en sak i taget från början till slutet', 'Tittar i mitten av listan', 'Ställer listan i ordning först', 'Börjar med den minsta dockan'],
     'Det lättaste sättet är linjär sökning: man tittar på en sak i taget, från början till slutet.', '{線形探索|せんけいたんさく}では、{最初|さいしょ}から{最後|さいご}まで{一|ひと}つずつ{見|み}ていきます。'),
  tf('q2', 'inference', 'Binär sökning fungerar bara om listan står i ordning.', True,
     'Om namnen står i alfabetisk ordning kan man i stället använda binär sökning.', '{二分探索|にぶんたんさく}は、リストが{順番|じゅんばん}に{並|なら}んでいるときに{使|つか}えます。'),
  ch('q3', 'usage', 'Vad kallas det sista och lättaste fallet i en rekursion?', ['Basfallet', 'En fraktal', 'En matrjosjka', 'En sökning'],
     'I en rekursion kallas det sista och lättaste fallet basfallet.', '{再帰|さいき}のいちばん{簡単|かんたん}な{最後|さいご}の{場合|ばあい}を{基底|きてい}ケースと{言|い}います。'),
  ch('q4', 'detail', 'Vilken temperatur närmar sig teet?', ['21 grader', '81 grader', '75 grader', 'Noll grader'],
     'Varje tal räknas ut från det förra, och talföljden närmar sig 21 grader.', 'お{茶|ちゃ}の{温度|おんど}は{室温|しつおん}の21{度|ど}に{近|ちか}づきます。'),
  tf('q5', 'detail', 'I en fraktal ser varje liten del ut som hela figuren.', True,
     'Där ser varje liten del ut som hela figuren i mindre storlek.', 'フラクタルでは、どの{小|ちい}さな{部分|ぶぶん}も{全体|ぜんたい}を{小|ちい}さくした{形|かたち}です。')])
conv = ('Ni pratar om att söka, sortera och lösa problem steg för steg.',
 ['Hur letar du efter ett namn i en lång lista på papper?', 'Har du sett en matrjosjka? Var då?',
  'Kan du komma på något i naturen som liknar en fraktal?', 'Hur skulle du förklara rekursion för en vän som inte läser matematik?'])
fo(136, 'rekursion', 'Rekursion', '{再帰|さいき}',
   'Lär dig förklara olika sätt att söka i en lista och hur man kan lösa ett problem genom att först lösa en mindre del av samma problem.',
   'リストの{中|なか}を{探|さが}すいろいろな{方法|ほうほう}と、{同|おな}じ{問題|もんだい}のより{小|ちい}さな{部分|ぶぶん}を{先|さき}に{解|と}くことで{問題|もんだい}を{解|と}く{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'datavetenskap'])
