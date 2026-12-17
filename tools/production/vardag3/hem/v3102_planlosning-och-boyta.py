import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Kenji letar ny lägenhet', [
 'Kenji bor i en etta på 32 kvadratmeter. Nu ska hans syster Yuki flytta till Sverige, och de vill bo tillsammans. De behöver en tvåa eller en trea.',
 'På lördagen går de på visning. Lägenheten är en tvåa med en boyta på 58 kvadratmeter. Den har öppen planlösning: kök och vardagsrum är ett stort ljust rum. – Fint, säger Yuki, men var ska man laga mat när någon sover?',
 'Nästa lägenhet är en trea. Den är lite mindre, men planlösningen är bättre för dem. Där finns två små sovrum, så att var och en får ett eget rum. Fönstren är nya och täta, så det blir inte kallt på vintern.',
 'Kenji och Yuki väljer trean. Sedan börjar de packa i Kenjis etta. Frysen måste vara tom innan de flyttar.',
 'Yuki lägger bär och bröd i fryspåsar och stänger dem med gummisnoddar. – Ta en tät väska till påsarna, säger Kenji, annars blir allt blött i bilen. Hon skrattar: – Det är bara tio minuter till den nya lägenheten!'],
 [ch('q1', 'detail', 'Hur stor är Kenjis etta?', ['32 kvadratmeter', '58 kvadratmeter', '85 kvadratmeter', '12 kvadratmeter'],
     'Kenji bor i en etta på 32 kvadratmeter.', 'ケンジのワンルームは32{平方|へいほう}メートルです。'),
  ch('q2', 'usage', 'Vad betyder det att lägenheten har öppen planlösning?', ['Kök och vardagsrum är ett rum.', 'Alla fönster kan öppnas.', 'Den har många små rum.', 'Man kan flytta in i dag.'],
     'Den har öppen planlösning: kök och vardagsrum är ett stort ljust rum.', '「öppen planlösning」は、{台所|だいどころ}とリビングが1つの{部屋|へや}になっていることです。'),
  tf('q3', 'detail', 'Trean har större boyta än tvåan.', False,
     'Den är lite mindre, men planlösningen är bättre för dem.', '3{部屋|へや}のアパートのほうが{少|すこ}し{狭|せま}いですが、{間取|まど}りが{二人|ふたり}に{合|あ}っています。'),
  ch('q4', 'inference', 'Varför väljer de trean?', ['Var och en kan få ett eget rum.', 'Den är störst.', 'Den har öppen planlösning.', 'Den ligger nära Yukis skola.'],
     'Där finns två små sovrum, så att var och en får ett eget rum.', '{寝室|しんしつ}が2つあり、それぞれが{自分|じぶん}の{部屋|へや}を{持|も}てるからです。'),
  tf('q5', 'inference', 'Yuki tycker att det inte är så viktigt med en tät väska.', True,
     'Hon skrattar: – Det är bara tio minuter till den nya lägenheten!', 'ユキは「{新|あたら}しいアパートまで10{分|ぷん}だけ」と{笑|わら}っているので、あまり{心配|しんぱい}していません。')])
conv = ('Ni pratar om lägenheter och om hur man vill bo.',
 ['Hur stor är din bostad, och hur många rum har den?', 'Tycker du om öppen planlösning? Varför eller varför inte?', 'Hur beskriver man storleken på en lägenhet i Japan? Jämför med etta, tvåa och trea.', 'Vad är viktigast för dig när du letar bostad?'])
v3(102, 'planlosning-och-boyta', 'Planlösning och boyta', '{間取|まど}りと{居住面積|きょじゅうめんせき}',
   'Lär dig beskriva en lägenhet med antal rum, storlek och planlösning, och prata om vad du behöver när du letar bostad och flyttar.',
   '{部屋|へや}の{数|かず}や{広|ひろ}さ、{間取|まど}りでアパートを{説明|せつめい}し、{住|す}まいを{探|さが}すときや{引|ひ}っ{越|こ}すときに{必要|ひつよう}なことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'boende'])
