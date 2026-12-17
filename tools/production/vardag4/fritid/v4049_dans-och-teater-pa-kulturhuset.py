import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.derniär.1', explanation={
    'sv': 'Derniären är den allra sista föreställningen av en uppsättning, ofta efter många veckor eller månader. På derniären är stämningen ofta speciell, och skådespelarna får blommor. Ordet kommer från franskan och är vanligt på teatrar, men mindre känt i vardagen, där man oftare säger sista föreställningen.',
    'ja': 'derniär は、ある{上演|じょうえん}の、{何週間|なんしゅうかん}も{何|なん}か{月|げつ}も{続|つづ}いたあとの、いちばん{最後|さいご}の{公演|こうえん}です。{千秋楽|せんしゅうらく}は{特別|とくべつ}な{雰囲気|ふんいき}になることが{多|おお}く、{俳優|はいゆう}たちは{花|はな}をもらいます。フランス{語|ご}から{来|き}た{言葉|ことば}で、{劇場|げきじょう}ではよく{使|つか}われますが、{日常|にちじょう}ではあまり{知|し}られておらず、sista föreställningen（{最後|さいご}の{公演|こうえん}）と{言|い}うほうが{多|おお}いです。'},
    synonyms=[{'senseId': 's.premiär.1', 'relation': 'related'}])
reading = ('Hiroshi dansar på scen', [
 'Hiroshi har bott i Sverige i ett år. Varje onsdag går han på en dansklass för vuxna på kulturhuset. Läraren, Ingrid, lär dem olika pardanser. Förra månaden dansade de tango, och nu dansar de bugg.',
 'Varje lektion börjar med uppvärmning. – Sväng med armarna fram och tillbaka, säger Ingrid. Svep med armen över golvet! Sedan hoppar de. – Landa mjukt, med böjda knän! Hiroshi hoppar för högt och landar för hårt, och alla skrattar.',
 'I vår ska gruppen vara med i en föreställning på kulturhusets teater. I en scen ska Hiroshi falla långsamt till golvet, som om han är trött. Första gången överspelar han, och det ser mest roligt ut. – Mindre, säger Ingrid. Publiken ska tro på dig.',
 'Kvällen före den första föreställningen är det genrep, med kostymer, ljus och musik. Bredvid scenen sitter inspicienten med hörlurar och säger till när ljuset ska ändras och när dansarna ska gå in.',
 'Föreställningen spelas tio gånger. Efter derniären får alla dansare blommor, och Ingrid håller ett litet tal. – Nästa år gör vi en ny föreställning, säger hon. Hiroshi är redan sugen.'],
 [ch('q1', 'detail', 'Vilken dans dansar gruppen nu?', ['Bugg', 'Tango', 'Vals', 'Polska'],
     'Förra månaden dansade de tango, och nu dansar de bugg.', '{先月|せんげつ}はタンゴで、{今|いま}はブッグを{踊|おど}っています。'),
  ch('q2', 'usage', 'Vad vill Ingrid när hon säger ”Mindre”?', ['Att Hiroshi inte ska överspela', 'Att Hiroshi ska hoppa högre', 'Att gruppen ska bli mindre', 'Att Hiroshi ska dansa snabbare'],
     'Första gången överspelar han, och det ser mest roligt ut.', 'ヒロシが{大|おお}げさに{演|えん}じすぎたので、もっと{控|ひか}えめにしてほしいのです。'),
  tf('q3', 'detail', 'På genrepet har dansarna inga kostymer.', False,
     'Kvällen före den första föreställningen är det genrep, med kostymer, ljus och musik.', 'ゲネプロは{衣装|いしょう}、{照明|しょうめい}、{音楽|おんがく}もそろえて{行|おこな}います。'),
  ch('q4', 'detail', 'Vad gör inspicienten?', ['Säger till när ljuset ska ändras och när dansarna ska gå in', 'Dansar i den första scenen', 'Säljer biljetter', 'Lär ut tango'],
     'Bredvid scenen sitter inspicienten med hörlurar och säger till när ljuset ska ändras och när dansarna ska gå in.', '{舞台監督|ぶたいかんとく}は、{照明|しょうめい}を{変|か}えるときやダンサーが{出|で}るときに{合図|あいず}を{出|だ}します。'),
  tf('q5', 'inference', 'Hiroshi vill vara med nästa år också.', True,
     'Hiroshi är redan sugen.', 'ヒロシはもう{次|つぎ}の{公演|こうえん}が{楽|たの}しみなのです。')])
conv = ('Ni pratar om att dansa och om att stå på scen.',
 ['Tycker du om att dansa? Vilken dans?', 'Har du stått på en scen någon gång? Hur kändes det?',
  'Vilka pardanser är populära i Japan?', 'Vad tror du är svårast med att dansa inför publik?'])
v4(49, 'dans-och-teater-pa-kulturhuset', 'Dans och teater på kulturhuset', 'カルチャーセンターのダンスと{舞台|ぶたい}',
   'Lär dig förstå instruktioner i en dansklass och prata om hur en föreställning går till, från genrep till sista kvällen.',
   'ダンスのクラスでの{指示|しじ}がわかり、ゲネプロから{最終日|さいしゅうび}まで、{公演|こうえん}がどのように{行|おこな}われるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'dans'])
