import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.hjälplinje.1', examples=[{'sv': 'Rita hjälplinjer med en vanlig penna innan du börjar skriva med bläck.', 'ja': 'インクで{書|か}き{始|はじ}める{前|まえ}に、ふつうのペンで{補助線|ほじょせん}を{引|ひ}きましょう。'}])

reading = ('Pensel och stålpenna', [
 'Yuki lärde sig japansk kalligrafi i skolan. Då skrev hon med pensel och svart tusch på tunt rispapper. Varje penseldrag måste bli rätt direkt, och streckordningen var viktig för varje skrivtecken.',
 'Nu går hon en kurs i europeisk kalligrafi i Uppsala. Där skriver man med stålpenna och bläck. Yuki doppar pennan i bläckhornet och drar ett streck: tunt uppåt, tjockt nedåt. Efter några bokstäver måste hon doppa igen.',
 'Läraren Per visar hur man ritar tunna hjälplinjer med en vanlig penna. De gör att bokstäverna blir lika höga och får samma lutning. – Din vanliga handstil spelar ingen roll, säger han. Här ritar vi bokstäverna långsamt.',
 'Det svåraste är snirklarna på de stora bokstäverna. Yuki övar samma bokstav tjugo gånger. En gång håller hon pennan för hårt, och då blir det en bläckplump mitt på papperet. Hon skrattar och tar ett nytt papper.',
 'I juni gifter sig Yukis vän Emma. Yuki har lovat att skriva alla placeringskort till middagen, sextio namn. Hon ska också göra små blommor av vitt silkespapper till borden. – Med pensel hade det gått fortare, säger hon. Men lugnet är detsamma, vilket redskap hon än skriver med.',
 ], [
 ch('q1', 'detail', 'Vad skrev Yuki med i skolan i Japan?', ['Pensel och tusch', 'Stålpenna och bläck', 'En dator', 'En vanlig penna'],
    'Då skrev hon med pensel och svart tusch på tunt rispapper.', '{筆|ふで}と{黒|くろ}い{墨|すみ}で{書|か}いていました。'),
 ch('q2', 'usage', 'Varför ritar man hjälplinjer?', ['För att bokstäverna ska bli lika höga', 'För att bläcket ska torka fortare', 'För att papperet ska bli tjockare', 'För att man ska slippa doppa pennan'],
    'De gör att bokstäverna blir lika höga och får samma lutning.', '{文字|もじ}の{高|たか}さと{傾|かたむ}きをそろえるためです。'),
 ch('q3', 'cause', 'Varför blir det en bläckplump på papperet?', ['Yuki håller pennan för hårt', 'Bläckhornet faller i golvet', 'Papperet är för tunt', 'Per stöter till bordet'],
    'En gång håller hon pennan för hårt, och då blir det en bläckplump mitt på papperet.', 'ペンを{強|つよ}く{握|にぎ}りすぎたからです。'),
 tf('q4', 'detail', 'Med stålpenna blir strecken tjocka uppåt.', False,
    'Yuki doppar pennan i bläckhornet och drar ett streck: tunt uppåt, tjockt nedåt.', '{上|うえ}に{向|む}かう{線|せん}は{細|ほそ}く、{下|した}に{向|む}かう{線|せん}が{太|ふと}くなります。'),
 tf('q5', 'inference', 'Yuki känner sig lugn när hon skriver kalligrafi.', True,
    'Men lugnet är detsamma, vilket redskap hon än skriver med.', '{筆|ふで}でもペンでも、{書|か}いているときの{落|お}ち{着|つ}いた{気持|きも}ちは{同|おな}じだと{言|い}っています。'),
 ])
conv = ('Ni pratar om handstil och om att skriva vackert för hand.',
 ['Hur ser din handstil ut? Är den lätt att läsa?', 'Lärde du dig kalligrafi med pensel i skolan? Vad tyckte du om det?', 'När skriver du för hand i dag?', 'Vad är svårast för dig: svenska bokstäver eller japanska skrivtecken? Varför?'])
v3(117, 'kalligrafi', 'Kalligrafi', 'カリグラフィーと{書道|しょどう}',
   'Du lär dig att tala om konsten att skriva vackert för hand och att jämföra japansk kalligrafi med pensel och tusch med europeisk kalligrafi med stålpenna och bläck.',
   '{手|て}で{美|うつく}しく{字|じ}を{書|か}く{技術|ぎじゅつ}について{話|はな}せるようになります。{筆|ふで}と{墨|すみ}を{使|つか}う{日本|にほん}の{書道|しょどう}と、つけペンとインクを{使|つか}うヨーロッパのカリグラフィーを{比|くら}べます。',
   'B1', reading, conv, tags=['hobby', 'hantverk', 'skrift'])
