import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "helgon", "symbol", "Lucia" och "årstid" lärs inte ut före modulen.
fix('s.minnesdag.1', examples=[
    {'sv': 'Varje år har landet en minnesdag för dem som dog i kriget.', 'ja': '{毎年|まいとし}、その{国|くに}では{戦争|せんそう}で{亡|な}くなった{人々|ひとびと}の{記念日|きねんび}があります。'},
    {'sv': 'På minnesdagen tände man ljus för de döda.', 'ja': '{記念日|きねんび}には、{亡|な}くなった{人|ひと}のためにろうそくをともしました。'}])
fix('s.ljusfest.1', examples=[
    {'sv': 'Många religioner har en ljusfest mitt i vintern.', 'ja': '{多|おお}くの{宗教|しゅうきょう}に、{真冬|まふゆ}の{光|ひかり}の{祭|まつ}りがあります。'},
    {'sv': 'I Sverige firar man en ljusfest i december.', 'ja': 'スウェーデンでは12{月|がつ}に{光|ひかり}の{祭|まつ}りを{祝|いわ}います。'}],
    explanation={'sv': 'Ljusfester finns i många religioner och kulturer, både i Asien och i Europa. Ljuset kan stå för att ljuset vinner över mörkret, eller för hopp om att solen ska komma tillbaka.',
                 'ja': '{光|ひかり}の{祭|まつ}りは、アジアにもヨーロッパにも、さまざまな{宗教|しゅうきょう}や{文化|ぶんか}にあります。{光|ひかり}は、{光|ひかり}が{闇|やみ}に{勝|か}つことや、{太陽|たいよう}が{戻|もど}ってくることへの{希望|きぼう}を{表|あらわ}すことがあります。'})

fix('s.högtidlighålla.1', examples=[
 {'sv': 'Dagen högtidlighålls med en ceremoni i templet.', 'ja': 'その{日|ひ}は、{寺院|じいん}での{式典|しきてん}によって{記念|きねん}されます。'},
 {'sv': 'Skolan högtidlighöll att den hade funnits i hundra år.', 'ja': 'その{学校|がっこう}は、100{年|ねん}の{歴史|れきし}を{記念|きねん}して{式典|しきてん}を{行|おこな}いました。'}])
reading = ('Högtider genom året', [
 'Alla religioner har högtider. Det är återkommande dagar när man firar eller minns något viktigt. I många länder är de största högtiderna också helgdagar, så att de flesta är lediga från jobb och skola.',
 'Högtiderna följer ofta en egen kalender. En del följer en månkalender, och därför kommer de på olika datum varje år. Andra kommer på samma tid varje år, som en skördefest på hösten eller en ljusfest mitt i den mörka vintern.',
 'Till ett firande hör ofta traditioner och seder. Man dekorerar hemmet, ger varandra gåvor och klär sig fint. En del dagar högtidlighåller man med en ceremoni i ett gudshus, medan andra mest firas hemma med familjen.',
 'I flera religioner finns det en fasta före eller under en högtid. Då fastar man, till exempel från morgon till kväll eller från vissa sorters mat. När fastan är slut äter man ofta en stor festmåltid tillsammans.',
 'Det finns också minnesdagar, när man tänker på dem som har dött. I både Sverige och Japan besöker många människor familjens gravar och tänder ljus eller rökelse. Många högtider har religiösa rötter, men i dag firas de också av människor som inte är troende. Julen är till exempel en kristen högtid, men i Sverige firar nästan alla jul.'],
 [ch('q1', 'inference', 'Varför kommer vissa högtider på olika datum varje år?', ['De följer en månkalender', 'Regeringen bestämmer det varje år', 'De firas bara när det är fint väder', 'Man har glömt det rätta datumet'],
     'En del följer en månkalender, och därför kommer de på olika datum varje år.', '{太陰暦|たいいんれき}にしたがっているので、{毎年|まいとし}{日付|ひづけ}が{変|か}わります。'),
  ch('q2', 'detail', 'När firar man en skördefest, enligt texten?', ['På hösten', 'Mitt i vintern', 'På våren', 'På sommaren'],
     'Andra kommer på samma tid varje år, som en skördefest på hösten eller en ljusfest mitt i den mörka vintern.', '{収穫祭|しゅうかくさい}は{秋|あき}に{祝|いわ}います。'),
  ch('q3', 'detail', 'Vad gör man ofta när fastan är slut?', ['Äter en stor festmåltid tillsammans', 'Fastar en vecka till', 'Dekorerar en grav', 'Köper en ny kalender'],
     'När fastan är slut äter man ofta en stor festmåltid tillsammans.', '{断食|だんじき}が{終|お}わると、みんなでごちそうを{食|た}べることがよくあります。'),
  tf('q4', 'usage', 'På en minnesdag tänker man på dem som har dött.', True,
     'Det finns också minnesdagar, när man tänker på dem som har dött.', '{記念日|きねんび}には、{亡|な}くなった{人|ひと}のことを{思|おも}います。'),
  tf('q5', 'inference', 'Bara troende firar högtider som har religiösa rötter.', False,
     'Julen är till exempel en kristen högtid, men i Sverige firar nästan alla jul.', 'クリスマスはキリスト{教|きょう}の{祝日|しゅくじつ}ですが、スウェーデンではほとんどの{人|ひと}がクリスマスを{祝|いわ}います。')])
conv = ('Ni berättar för varandra om högtider och traditioner i era hemländer.',
 ['Vilken högtid är viktigast i ditt hemland?', 'Vad äter ni på en festmåltid hemma?',
  'Har du någon gång fastat? Varför eller varför inte?', 'Vilken svensk tradition tycker du om?'])
gk(237, 'hogtider-genom-aret', 'Högtider genom året', '{一年|いちねん}の{祝祭日|しゅくさいじつ}',
   'Lär dig om religiösa högtider och traditioner: varför de kommer på olika datum, hur man firar dem och varför många firar dem utan att vara troende.',
   '{宗教的|しゅうきょうてき}な{祭|まつ}りや{伝統|でんとう}について、なぜ{日付|ひづけ}が{変|か}わるのか、どのように{祝|いわ}うのか、そしてなぜ{信者|しんじゃ}でない{人|ひと}も{祝|いわ}うのかを{学|まな}びます。',
   'B1', reading, conv, tags=['religion', 'högtider'],
   factSources=[('Ett år i en ren månkalender, som den islamiska, är ungefär elva dagar kortare än ett solår, och därför flyttar sig högtiderna i förhållande till årstiderna.', 'Nationalencyklopedin, islamisk tideräkning', 'aldrig'),
                ('Fasta före eller under högtider förekommer bland annat i kristendom, islam och judendom.', 'Nationalencyklopedin, fasta', 'aldrig'),
                ('I Sverige tänder många ljus på gravarna vid allhelgona, och i Japan besöker man familjens gravar vid obon och higan.', 'Nationalencyklopedin, allhelgonadagen; Japan National Tourism Organization, japan.travel', 'aldrig'),
                ('Ljusfester som divali, chanukka och lucia firas i många kulturer.', 'Nationalencyklopedin, ljusfest', 'aldrig')])
