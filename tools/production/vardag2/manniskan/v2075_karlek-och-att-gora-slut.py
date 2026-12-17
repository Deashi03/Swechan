import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.pussas.1', examples=[{'sv': 'De pussades på bussen.', 'ja': '{二人|ふたり}はバスの{中|なか}でキスし{合|あ}いました。'}])
fix('s.hand-i-hand.2', examples=[{'sv': 'Motion och hälsa går hand i hand.', 'ja': '{運動|うんどう}と{健康|けんこう}は{密接|みっせつ}に{関係|かんけい}しています。'}])
fix('s.parrelation.1', explanation={'sv': 'Parrelation är ett lite formellt ord för förhållandet mellan två personer som är ett par, till exempel sambor eller gifta. Ordet används ofta i artiklar och böcker, och när man söker hjälp för problem i en parrelation. I vardagen säger man oftare förhållande.',
    'ja': '「parrelation」は、{同棲|どうせい}している{二人|ふたり}や{夫婦|ふうふ}など、カップルである{二人|ふたり}の{関係|かんけい}を{表|あらわ}す{少|すこ}しかたい{言葉|ことば}です。{記事|きじ}や{本|ほん}でよく{使|つか}われ、「parrelation の{問題|もんだい}」で{助|たす}けを{求|もと}めるときにも{使|つか}います。ふだんは「förhållande」と{言|い}うほうが{多|おお}いです。'})

reading = ('Elins första kärlek', [
 'Elin är tjugo år. I höstas träffade hon Simon på universitetet. De gick hand i hand överallt, och de pussades så att alla såg. Simon kallade henne sötnos, och hon kallade honom älskling.',
 'På kvällarna gosade de i soffan och tittade på film. Elins mamma Eva tyckte att de var söta tillsammans. Hon hade själv separerat från Elins pappa när Elin var liten.',
 'Men efter ett halvår började de bråka. Simon ville alltid vara med sina vänner, och Elin kände sig ensam. En kväll i mars ville Simon göra slut. – Jag tror att vi ska gå skilda vägar, sa han.',
 'Elin grät i flera dagar. Hennes hjärtesorg var stor, och hon ville inte gå till föreläsningarna. Eva satt hos henne och lyssnade.',
 '– Den första kärleken är ofta den svåraste, sa Eva. Men du lär dig mycket om vad du vill ha i en parrelation. Efter några veckor började Elin skratta igen.',
 ], [
  ch('q1', 'detail', 'Var träffade Elin Simon?', ['På universitetet', 'På bussen', 'På en fest', 'På jobbet'],
     'I höstas träffade hon Simon på universitetet.', 'エリンは{去年|きょねん}の{秋|あき}、{大学|だいがく}でシモンに{出会|であ}いました。'),
  ch('q2', 'usage', 'Vad betyder det att de ”gosade” i soffan?', ['De satt nära och kramades.', 'De bråkade.', 'De sov.', 'De åt middag.'],
     'På kvällarna gosade de i soffan och tittade på film.', '{二人|ふたり}は{夜|よる}、ソファでくっついて{映画|えいが}を{見|み}ていました。'),
  tf('q3', 'detail', 'Det var Elin som gjorde slut.', False,
     'En kväll i mars ville Simon göra slut.', '3{月|がつ}のある{夜|よる}、{別|わか}れを{切|き}り{出|だ}したのはシモンでした。'),
  ch('q4', 'inference', 'Varför började Elin och Simon bråka?', ['Simon ville alltid vara med sina vänner.', 'Elin flyttade till en annan stad.', 'Simon tyckte inte om Eva.', 'Elin hade för mycket att göra.'],
     'Simon ville alltid vara med sina vänner, och Elin kände sig ensam.', 'シモンがいつも{友|とも}だちと{一緒|いっしょ}にいたがったので、エリンはさびしく{感|かん}じていました。'),
  tf('q5', 'inference', 'Eva vet själv hur det är när ett förhållande tar slut.', True,
     'Hon hade själv separerat från Elins pappa när Elin var liten.', 'エヴァも、エリンが{小|ちい}さいころにエリンの{父親|ちちおや}と{別|わか}れています。'),
 ])
conv = ('Ni pratar om kärlek, förhållanden och om när kärleken tar slut.',
 ['Vilka smeknamn använder par i Sverige och i Japan?', 'Är det vanligt att pussas på gatan där du kommer ifrån?', 'Hur kan man hjälpa en vän som har hjärtesorg?', 'Vad tycker du är viktigast i en parrelation?'])
v2(75, 'karlek-och-att-gora-slut', 'Kärlek och att göra slut', '{恋愛|れんあい}と{別|わか}れ',
   'Lär dig prata om hur ett par visar att de tycker om varandra och vad som händer när kärleken tar slut.',
   'カップルがどのように{愛情|あいじょう}を{示|しめ}すか、そして{恋|こい}が{終|お}わるとどうなるかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kärlek', 'relationer'])
