import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.dekor.1', examples=[
    {'sv': 'Krukan har en dekor av blommor.', 'ja': 'そのつぼには{花|はな}の{模様|もよう}が{描|えが}かれています。'},
    {'sv': 'Dekoren på kärlet visar hur gammalt det är.', 'ja': '{器|うつわ}の{装飾|そうしょく}から、それがどのくらい{古|ふる}いかがわかります。'}])
fix('s.hänkel.1', defSv='Ett handtag på en kruka, en mugg eller ett annat kärl.',
    defJa='つぼやマグなど、{器|うつわ}についている{取|と}っ{手|て}。',
    examples=[
    {'sv': 'Krukan har en hänkel på varje sida.', 'ja': 'そのつぼの{両側|りょうがわ}には{取|と}っ{手|て}がついています。'},
    {'sv': 'Hänkeln på muggen har gått sönder.', 'ja': 'マグの{取|と}っ{手|て}が{壊|こわ}れてしまいました。'}],
    explanation={'sv': 'En hänkel är ett handtag som sitter på ett kärl, till exempel på en kruka, en mugg eller en amfora. Ordet är ganska ovanligt i vardagen; där säger man oftast bara handtag. Men när man beskriver keramik på ett museum hör man ofta hänkel.',
                 'ja': '「hänkel」は、つぼやマグ、アンフォラなどの{器|うつわ}についている{取|と}っ{手|て}です。ふだんの{会話|かいわ}ではあまり{使|つか}わず、たいてい「handtag」と{言|い}います。でも{博物館|はくぶつかん}で{焼|や}き{物|もの}を{説明|せつめい}するときには、よく「hänkel」という{言葉|ことば}を{耳|みみ}にします。'})
reading = ('Vad kärl och smycken berättar', [
 'När arkeologer gräver på en gammal boplats hittar de sällan hela föremål. Trä, tyg och läder försvinner nästan alltid i jorden. Men keramik och metall finns kvar, och därför är kärl och smycken bland de viktigaste källorna till kunskap om människor som levde för länge sedan.',
 'Det vanligaste fyndet är krukskärvor, små bitar av kärl av lera som har gått sönder. Ibland kan man pussla ihop många skärvor, så att man ser hur kärlet en gång såg ut. Det kan vara en bägare som man drack ur, eller en stor kruka med en hänkel på varje sida. Dekoren är särskilt viktig. Under olika tider gjorde man olika mönster, med en pinne, ett snöre eller färg, och därför kan dekoren visa hur gammalt ett kärl är.',
 'Smycken av metall berättar mycket om vem som ägde dem. Från bronsåldern och järnåldern har man hittat tunga halsringar av brons, silver och guld. Både män och kvinnor kunde bära en armring, och under vikingatiden var armringar av silver också ett sätt att spara sin rikedom.',
 'Smycken var inte bara vackra. De hade också en uppgift, eftersom man inte hade knappar. Man höll ihop kläderna med en dräktnål eller med spännen. Kvinnor i slutet av järnåldern bar ofta två spännbucklor, stora spännen av brons som satt på var sin sida av bröstet. Mellan dem hängde ofta ett band med pärlor.',
 'Många av de finaste smyckena gjordes av skickliga hantverkare. En guldsmed kunde göra mycket fina mönster i guld och silver. När man hittar sådana smycken i en grav vet man att den döda troligen var rik eller viktig.',
 ], [
  ch('q1', 'detail', 'Varför är kärl och smycken så viktiga för arkeologer?', ['De finns kvar i jorden när trä och tyg försvinner', 'De är alltid gjorda av guld', 'De är lätta att hitta i skogen', 'De har text på sig'],
     'Men keramik och metall finns kvar, och därför är kärl och smycken bland de viktigaste källorna till kunskap om människor som levde för länge sedan.', '{焼|や}き{物|もの}や{金属|きんぞく}は{土|つち}の{中|なか}に{残|のこ}るので、{器|うつわ}やアクセサリーは{古代|こだい}を{知|し}るための{最|もっと}も{大切|たいせつ}な{手|て}がかりの{一|ひと}つです。'),
  ch('q2', 'usage', 'Hur kan dekoren hjälpa forskarna?', ['Den kan visa hur gammalt ett kärl är', 'Den visar vem som gjorde kärlet', 'Den gör kärlet starkare', 'Den visar vad man drack'],
     'Under olika tider gjorde man olika mönster, med en pinne, ett snöre eller färg, och därför kan dekoren visa hur gammalt ett kärl är.', '{時代|じだい}によって{模様|もよう}が{違|ちが}うので、{装飾|そうしょく}から{器|うつわ}の{古|ふる}さがわかります。'),
  tf('q3', 'detail', 'Armringar av silver kunde vara ett sätt att spara rikedom.', True,
     'Både män och kvinnor kunde bära en armring, och under vikingatiden var armringar av silver också ett sätt att spara sin rikedom.', 'ヴァイキング{時代|じだい}には、{銀|ぎん}の{腕輪|うでわ}は{富|とみ}を{蓄|たくわ}える{手段|しゅだん}でもありました。'),
  tf('q4', 'inference', 'Man behövde dräktnålar och spännen eftersom det inte fanns knappar.', True,
     'De hade också en uppgift, eftersom man inte hade knappar.', 'ボタンがなかったので、アクセサリーには{服|ふく}を{留|と}める{役目|やくめ}もありました。'),
  ch('q5', 'inference', 'Vad visar fina smycken i en grav?', ['Att den döda troligen var rik eller viktig', 'Att den döda var guldsmed', 'Att graven är från vår tid', 'Att den döda var ett barn'],
     'När man hittar sådana smycken i en grav vet man att den döda troligen var rik eller viktig.', 'そのようなアクセサリーが{墓|はか}から{見|み}つかれば、{亡|な}くなった{人|ひと}はおそらく{豊|ゆた}かで{重要|じゅうよう}な{人|ひと}だったとわかります。'),
 ])
conv = ('Ni pratar om gamla föremål och vad de berättar.',
 ['Har du sett gammal keramik eller gamla smycken på ett museum? Vad minns du?', 'Vad vet du om Jomonkeramik från Japan?', 'Vilket föremål från i dag tror du att arkeologer hittar om tusen år?', 'Bär du något smycke som har en särskild betydelse för dig?'])
fd(332, 'gamla-karl-och-smycken', 'Gamla kärl och smycken', '{古代|こだい}の{器|うつわ}とアクセサリー',
   'Lär dig beskriva kärl och smycken som arkeologer hittar och vad de berättar om människorna som använde dem. Du kan också förklara på svenska hur man kan se hur gammalt ett föremål är.',
   '{考古学者|こうこがくしゃ}が{見|み}つける{器|うつわ}やアクセサリーと、それらが{使|つか}っていた{人々|ひとびと}について{何|なに}を{教|おし}えてくれるかを{説明|せつめい}できるようになります。また、{物|もの}がどのくらい{古|ふる}いかをどうやって{知|し}ることができるかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'arkeologi', 'föremål'])
