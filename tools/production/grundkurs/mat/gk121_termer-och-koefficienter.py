import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# andra betydelser av variabel och koefficient: utan sömn, program, balanserad
fix('s.variabel.1', examples=[
    {'sv': 'Forskarna studerade två variabler: ålder och vikt.', 'ja': '{研究者|けんきゅうしゃ}たちは、{年齢|ねんれい}と{体重|たいじゅう}という{二|ふた}つの{変数|へんすう}を{調|しら}べました。'},
    {'sv': 'Om man ändrar flera variabler samtidigt vet man inte vad som påverkade resultatet.', 'ja': '{複数|ふくすう}の{変数|へんすう}を{同時|どうじ}に{変|か}えると、{何|なに}が{結果|けっか}に{影響|えいきょう}したのかわかりません。'}])
fix('s.variabel.3', defSv='Ett namn i en kod som står för ett värde som kan ändras medan koden körs.',
    defJa='コードの{中|なか}で、{動|うご}いている{間|あいだ}に{変|か}わることのある{値|あたい}を{表|あらわ}す{名前|なまえ}。')
fix('s.koefficient.2', examples=[
    {'sv': 'I 2H₂O är koefficienten 2.', 'ja': '2H₂Oの{係数|けいすう}は2です。'},
    {'sv': 'Han ändrade koefficienterna tills det fanns lika många atomer på båda sidor.', 'ja': '{彼|かれ}は、{両側|りょうがわ}の{原子|げんし}の{数|かず}が{同|おな}じになるまで{係数|けいすう}を{変|か}えました。'}])
# s.utelämna.1 (från m.kritiskt-lasa-en-nyhet): utan vilseleda
fix('s.fast-avgift.1', explanation={
    'sv': 'En fast avgift är lika stor varje gång, hur mycket man än använder. Ett exempel är det man betalar för mobilen varje månad, även om man inte ringer. Motsatsen är en avgift som ändras.',
    'ja': '「fast avgift（{固定料金|こていりょうきん}）」は、どれだけ{使|つか}っても{毎回|まいかい}{同|おな}じ{金額|きんがく}です。たとえば、{電話|でんわ}をかけなくても{毎月|まいつき}{払|はら}う{携帯電話|けいたいでんわ}の{料金|りょうきん}です。{反対|はんたい}は、{変|か}わる{料金|りょうきん}です。'})
fix('s.utelämna.1', examples=[
    {'sv': 'Artikeln utelämnade att forskaren fick betalt av företaget.', 'ja': 'その{記事|きじ}は、{研究者|けんきゅうしゃ}が{会社|かいしゃ}からお{金|かね}をもらっていたことを{書|か}きませんでした。'},
    {'sv': 'Viktiga uppgifter hade utelämnats ur texten.', 'ja': '{文章|ぶんしょう}からは{大事|だいじ}な{情報|じょうほう}が{省|はぶ}かれていました。'}])
fix('s.utelämna.1', explanation={
    'sv': 'Att utelämna något betyder att man låter bli att ta med det. Ibland är det för att texten ska bli kort, men ibland är det för att läsaren inte ska få veta allt. Det som en text utelämnar kan vara lika viktigt som det den säger. Ordet är formellt.',
    'ja': '「utelämna」は、{何|なに}かを{含|ふく}めないでおくことです。{文章|ぶんしょう}を{短|みじか}くするためのこともありますが、{読|よ}む{人|ひと}にすべてを{知|し}らせないためのこともあります。{文章|ぶんしょう}が{書|か}かなかったことは、{書|か}いたことと{同|おな}じくらい{大切|たいせつ}な{場合|ばあい}があります。かたい{言葉|ことば}です。'})
reading = ('Termer och koefficienter', [
 'Ett gym har en fast avgift på 200 kronor i månaden. Dessutom kostar varje besök 30 kronor. Hur mycket man betalar varierar, eftersom det beror på hur många gånger man går dit. Antalet besök kan vi kalla x. Då är x en variabel, alltså en bokstav som står för ett tal som kan ändras.',
 'Priset för en månad kan man skriva som ett algebraiskt uttryck: 200 + 30x. Uttrycket har två termer, 200 och 30x. Termerna skiljs åt av plus eller minus. Talet 30 framför x kallas koefficient. Det visar vad man ska ta x gånger.',
 'Om man går dit 5 gånger, kan man sätta in x = 5 i uttrycket: 200 + 30 · 5 = 350. Det kostar alltså 350 kronor den månaden. Termen 200 är samma varje månad, men termen 30x är rörlig.',
 'När man skriver 30x, utelämnar man tecknet för gånger. 30x betyder alltså 30 · x. Om det inte står något tal framför bokstaven, som i x + 4, är koefficienten 1. Man utelämnar ettan.',
 'Gymmet frågade sina 200 medlemmar hur ofta de tränar. 50 av dem tränar varje vecka. Den relativa frekvensen är då 50/200, alltså 25 procent. Med relativ frekvens kan man jämföra grupper som är olika stora.'],
 [ch('q1', 'detail', 'Vad är koefficienten i termen 30x?', ['30', 'x', '200', '1'],
     'Talet 30 framför x kallas koefficient.', 'xの{前|まえ}の30が{係数|けいすう}です。'),
  ch('q2', 'inference', 'Hur mycket kostar gymmet en månad när man går dit 10 gånger?', ['500 kronor', '300 kronor', '230 kronor', '2 000 kronor'],
     'Om man går dit 5 gånger, kan man sätta in x = 5 i uttrycket: 200 + 30 · 5 = 350.', 'x = 10を{代入|だいにゅう}すると、200 + 30 · 10 = 500で、500クローナです。'),
  tf('q3', 'detail', 'Termen 200 ändras varje månad.', False,
     'Termen 200 är samma varje månad, men termen 30x är rörlig.', '200の{項|こう}は{毎月同|まいつきおな}じで、{変|か}わるのは30xの{項|こう}です。'),
  ch('q4', 'usage', 'Vilket uttryck passar? ”I 4y + 1 kan man … y = 2 och få 9.”', ['sätta in', 'utelämna', 'variera', 'skilja'],
     'Om man går dit 5 gånger, kan man sätta in x = 5 i uttrycket: 200 + 30 · 5 = 350.', '{文字|もじ}の{代|か}わりに{数|かず}を{入|い}れることを「sätta in（{代入|だいにゅう}する）」と{言|い}います。4 · 2 + 1 = 9です。'),
  tf('q5', 'inference', 'I uttrycket y + 7 är koefficienten framför y lika med 1.', True,
     'Om det inte står något tal framför bokstaven, som i x + 4, är koefficienten 1.', '{文字|もじ}の{前|まえ}に{数|かず}がなければ、{係数|けいすう}は1です。')])
conv = ('Ni pratar om kostnader som är fasta och kostnader som ändras, och om hur man kan skriva dem med bokstäver.',
 ['Vilka fasta avgifter betalar du varje månad?', 'Vad har du som har ett rörligt pris, till exempel el eller resor?',
  'Kan du skriva ett algebraiskt uttryck för något du betalar, till exempel kaffe eller bussresor?', 'Varför kan det vara bra att räkna med bokstäver i stället för med tal?'])
gk(121, 'termer-och-koefficienter', 'Termer och koefficienter', '{項|こう}と{係数|けいすう}',
   'Lär dig skriva en kostnad med en bokstav, beskriva delarna i ett sådant uttryck och räkna ut värdet när du vet vad bokstaven står för.',
   '{費用|ひよう}を{文字|もじ}を{使|つか}って{表|あらわ}し、その{式|しき}の{各部分|かくぶぶん}を{説明|せつめい}して、{文字|もじ}が{表|あらわ}す{数|かず}がわかれば{値|あたい}を{計算|けいさん}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'algebra'])
