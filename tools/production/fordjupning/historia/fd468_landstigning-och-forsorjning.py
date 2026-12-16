import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Juni 1944: att ta sig i land och stanna där', [
 'I juni 1944 gick soldater från USA, Storbritannien, Kanada och andra länder i land i norra Frankrike. Det var den största landstigningen i historien, och den hade planerats i mer än ett år. Uppgiften var svår, eftersom Tyskland hade byggt ett starkt kustförsvar längs hela kusten.',
 'Längs stränderna stod bunkrar, små och starka hus av betong där soldater kunde skydda sig och skjuta. Framför dem fanns minfält, områden där vapen var gömda i marken och gick av när någon gick eller körde på dem. I vattnet stod hinder av järn som skulle stoppa båtarna.',
 'Natten före landstigningen hoppade tusentals fallskärmsjägare från flygplan bakom fiendens linjer. De skulle ta broar och vägar, så att Tyskland inte snabbt kunde skicka fler soldater till kusten. På morgonen landsatte flottan soldater på fem stränder. De åkte i landstigningsbåtar, platta båtar som kunde köra ända upp till stranden. På en av stränderna dog eller skadades tusentals soldater redan under de första timmarna.',
 'Efter den första dagen hade de ett strandhuvud, ett litet område på kusten som de kunde försvara. Nu började nästa stora uppgift: att få fram allt som armén behövde. Varje dag kom fartyg med materiel, alltså vapen, stridsvagnar, lastbilar, kläder och mat. Allt lades först i depåer, stora lager nära kusten.',
 'Men ju längre armén kom in i landet, desto längre blev försörjningslinjen. Lastbilar körde i långa konvojer dag och natt från kusten till fronten. På hösten 1944 räckte bensinen inte längre till, och stridsvagnarna fick stå still i flera veckor. Kriget handlade nu lika mycket om transporter som om strider.'],
 [ch('q1', 'detail', 'Vad hade Tyskland byggt längs kusten?', ['Ett starkt kustförsvar', 'Stora depåer', 'Landstigningsbåtar', 'Nya hamnar för fartyg'],
     'Uppgiften var svår, eftersom Tyskland hade byggt ett starkt kustförsvar längs hela kusten.', 'ドイツが{海岸|かいがん}{全体|ぜんたい}に{強|つよ}い{沿岸防衛|えんがんぼうえい}を{築|きず}いていたので、{任務|にんむ}は{困難|こんなん}でした。'),
  ch('q2', 'inference', 'Varför skulle fallskärmsjägarna ta broar och vägar?', ['Så att Tyskland inte snabbt kunde skicka fler soldater', 'Så att de kunde bygga bunkrar', 'Så att flygplanen kunde landa', 'Så att de kunde fly hem'],
     'De skulle ta broar och vägar, så att Tyskland inte snabbt kunde skicka fler soldater till kusten.', 'ドイツが{海岸|かいがん}へすぐに{兵士|へいし}を{送|おく}れないように、{空挺兵|くうていへい}は{橋|はし}や{道路|どうろ}を{押|お}さえることになっていました。'),
  tf('q3', 'usage', 'En landstigningsbåt kunde köra ända upp till stranden.', True,
     'De åkte i landstigningsbåtar, platta båtar som kunde köra ända upp till stranden.', '{兵士|へいし}は、{浜|はま}まで{乗|の}り{上|あ}げられる{平|たい}らな{上陸用舟艇|じょうりくようしゅうてい}に{乗|の}っていました。'),
  ch('q4', 'usage', 'Vad var ett strandhuvud?', ['Ett litet område på kusten som de kunde försvara', 'Den första båten som kom fram', 'En bunker på stranden', 'Ledaren för landstigningen'],
     'Efter den första dagen hade de ett strandhuvud, ett litet område på kusten som de kunde försvara.', '{最初|さいしょ}の{日|ひ}の{後|あと}、{連合軍|れんごうぐん}は{守|まも}ることのできる{海岸|かいがん}の{小|ちい}さな{地域|ちいき}、つまり{橋頭堡|きょうとうほ}を{得|え}ました。'),
  tf('q5', 'inference', 'När armén kom längre in i landet blev det lättare att få fram förnödenheter.', False,
     'Men ju längre armén kom in i landet, desto längre blev försörjningslinjen.', '{軍|ぐん}が{内陸|ないりく}へ{進|すす}むほど、{補給線|ほきゅうせん}は{長|なが}くなりました。')])
conv = ('Ni pratar om landstigningen 1944 och om hur en armé får det den behöver.',
 ['Vad tror du var svårast under landstigningen?', 'Varför tror du att det är så viktigt med mat och bensin i ett krig?',
  'Har du sett en film eller läst en bok om landstigningen? Vad minns du?', 'Hur tror du att det var att vara fallskärmsjägare den natten?'])
fd(468, 'landstigning-och-forsorjning', 'Landstigning och försörjning', '{上陸|じょうりく}と{補給|ほきゅう}',
   'Lär dig förklara hur landstigningen i Frankrike 1944 gick till och vilka hinder soldaterna mötte. Du kan också beskriva varför det var så svårt att få fram allt som en stor armé behövde.',
   '1944{年|ねん}のフランス{上陸作戦|じょうりくさくせん}がどのように{行|おこな}われ、{兵士|へいし}がどんな{障害|しょうがい}に{出会|であ}ったかを{説明|せつめい}できるようになります。また、{大|おお}きな{軍隊|ぐんたい}が{必要|ひつよう}とするものをすべて{届|とど}けるのがなぜそれほど{難|むずか}しかったかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'andra världskriget'])
