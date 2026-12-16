import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kemikalie.1', defSv='Ett ämne som har gjorts i en fabrik och som finns till exempel i färg, i det man städar med och i medel mot insekter.',
 defJa='ペンキ、{掃除用|そうじよう}の{洗剤|せんざい}、{虫|むし}よけの{薬|くすり}などに{使|つか}われる、{工場|こうじょう}で{作|つく}られた{物質|ぶっしつ}。')
fix('s.lagen-om-massans-bevarande.1', explanation={'sv': 'Lagen om massans bevarande säger att atomer inte kan försvinna eller bildas i en kemisk reaktion. De byter bara plats och sitter ihop på nya sätt. Därför väger produkterna lika mycket som reaktanterna. Om en gas bildas måste man ha en stängd burk eller flaska, annars försvinner gasen ut i luften och det ser ut som om massan blev mindre.',
 'ja': '{質量保存|しつりょうほぞん}の{法則|ほうそく}は、{化学反応|かがくはんのう}で{原子|げんし}がなくなったり{新|あたら}しくできたりしないことを{表|あらわ}します。{原子|げんし}は{場所|ばしょ}を{変|か}えて、{新|あたら}しい{組|く}み{合|あ}わせになるだけです。そのため、{生成物|せいせいぶつ}の{重|おも}さは{反応物|はんのうぶつ}と{同|おな}じです。ガスができるときは{閉|と}じた{瓶|びん}などが{必要|ひつよう}です。そうでないとガスが{空気中|くうきちゅう}に{逃|に}げて、{質量|しつりょう}が{減|へ}ったように{見|み}えます。'})
fix('s.kärl.1', explanation={'sv': 'Kärl är ett ord för allt som man kan ha mat eller vatten i, till exempel en skål eller en flaska.',
 'ja': '「kärl」は、ボウルや{瓶|びん}など、{食|た}べ{物|もの}や{水|みず}を{入|い}れられるものすべてを{指|さ}す{言葉|ことば}です。'})
reading = ('Lika många atomer på båda sidor', [
 'En reaktionsformel visar en kemisk reaktion med kemiska tecken, plustecken och en pil. Reaktanterna står till vänster om pilen och produkterna till höger. Pilen kan man läsa som ”blir till”. Formlerna ser likadana ut i hela världen, och de används både i skolan och av dem som arbetar med kemikalier.',
 'En viktig regel är lagen om massans bevarande. Den säger att inga atomer försvinner och inga nya kommer till i en kemisk reaktion. Atomerna byter bara plats. Om man har ämnena i ett stängt kärl och väger allt före och efter reaktionen, visar vågen samma sak.',
 'Därför måste man balansera en reaktionsformel, så att det finns lika många atomer av varje sort på båda sidor. Titta på när väte brinner: H₂ + O₂ → H₂O. Till vänster finns två syreatomer, men till höger bara en. Det fattas alltså en syreatom på höger sida.',
 'Man får inte ändra de små siffrorna i formlerna, för då blir det andra ämnen. Man får bara ändra koefficienterna, talen framför formlerna. Ofta får man pröva sig fram. Med 2H₂ + O₂ → 2H₂O finns det fyra väteatomer och två syreatomer på varje sida, och formeln stämmer.',
 'Samma regel gäller i naturen. Vid fotosyntesen gör växterna socker och syre av koldioxid och vatten: 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂. Räkna gärna själv: det finns lika många atomer av varje sort på båda sidor.'],
 [ch('q1', 'detail', 'Var står produkterna i en reaktionsformel?', ['Till höger om pilen', 'Till vänster om pilen', 'Under pilen', 'Framför koefficienterna'],
     'Reaktanterna står till vänster om pilen och produkterna till höger.', '{反応物|はんのうぶつ}は{矢印|やじるし}の{左|ひだり}、{生成物|せいせいぶつ}は{右|みぎ}に{書|か}きます。'),
  tf('q2', 'usage', 'När man balanserar en formel får man ändra de små siffrorna i formlerna.', False,
     'Man får inte ändra de små siffrorna i formlerna, för då blir det andra ämnen.', '{化学式|かがくしき}の{小|ちい}さな{数字|すうじ}を{変|か}えると{別|べつ}の{物質|ぶっしつ}になるので、{変|か}えてはいけません。'),
  ch('q3', 'detail', 'Vad säger lagen om massans bevarande?', ['Inga atomer försvinner och inga nya kommer till', 'Alla gaser försvinner', 'Massan blir större efter reaktionen', 'Atomer kan bli till andra atomer'],
     'Den säger att inga atomer försvinner och inga nya kommer till i en kemisk reaktion.', '{化学反応|かがくはんのう}では、{原子|げんし}がなくなることも、{新|あたら}しくできることもありません。'),
  tf('q4', 'inference', 'I formeln H₂ + O₂ → H₂O stämmer inte antalet syreatomer.', True,
     'Till vänster finns två syreatomer, men till höger bara en.', '{左|ひだり}には{酸素原子|さんそげんし}が2つありますが、{右|みぎ}には1つしかありません。'),
  ch('q5', 'usage', 'Vad betyder det att man får pröva sig fram?', ['Man försöker på olika sätt tills det fungerar', 'Man frågar läraren', 'Man gissar en enda gång', 'Man slutar försöka'],
     'Ofta får man pröva sig fram.', 'うまくいくまで、いろいろなやり{方|かた}を{試|ため}すという{意味|いみ}です。')])
conv = ('Ni pratar om kemi i skolan och om att lösa svåra uppgifter.',
 ['Har du balanserat reaktionsformler i skolan? Var det svårt?', 'Hur gör du när du måste pröva dig fram för att lösa en uppgift?',
  'Varför tror du att formlerna ser likadana ut i hela världen?', 'Vilka kemikalier har du hemma, och hur förvarar du dem?'])
fo(197, 'balansera-reaktioner', 'Balansera reaktioner', '{化学反応式|かがくはんのうしき}の{係数|けいすう}を{合|あ}わせる',
   'Lär dig läsa en reaktionsformel och balansera den så att det finns lika många atomer på båda sidor om pilen.',
   '{化学反応式|かがくはんのうしき}を{読|よ}み、{矢印|やじるし}の{両側|りょうがわ}で{原子|げんし}の{数|かず}が{同|おな}じになるように{係数|けいすう}を{合|あ}わせられるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'reaktioner'])
