import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.exoterm.1', defSv='Om en reaktion eller process: som ger värme till det som finns runt omkring, så att det blir varmare.')
fix('s.endoterm.1', defSv='Om en reaktion eller process: som tar värme från det som finns runt omkring, så att det blir kallare.',
 explanation={'sv': 'En endoterm reaktion eller process tar upp energi. Den måste få värme utifrån för att kunna gå, och därför blir det kallare runt omkring. Fotosyntesen är endoterm: den får sin energi från solljuset. Motsatsen är exoterm.',
  'ja': '「endoterm」な{反応|はんのう}や{変化|へんか}は、エネルギーを{吸収|きゅうしゅう}します。{進|すす}むためには{外|そと}から{熱|ねつ}をもらう{必要|ひつよう}があるので、{周|まわ}りが{冷|つめ}たくなります。{光合成|こうごうせい}は{吸熱反応|きゅうねつはんのう}で、{太陽|たいよう}の{光|ひかり}からエネルギーを{得|え}ています。{反対|はんたい}は「exoterm」です。'})
fix('s.bakpulver.1', defSv='Ett vitt pulver som man har i kakor och bröd. Det bildar gasbubblor som gör att degen växer och blir stor.',
 defJa='ケーキやパンに{入|い}れる{白|しろ}い{粉|こな}。ガスの{泡|あわ}ができて、{生地|きじ}がふくらんで{大|おお}きくなる。')
reading = ('Vad händer i en kemisk reaktion?', [
 'Allt som händer med ett ämne är inte kemi. Vid en fysikalisk förändring blir ämnet kvar som det är och byter bara form eller aggregationstillstånd. När smör smälter i en kastrull blir det flytande, men det är fortfarande smör. När det blir kallt blir det fast igen.',
 'Vid en kemisk förändring bildas nya ämnen med andra egenskaper. Ämnena som finns i början kallas reaktanter, och de nya ämnena kallas produkter. I en reaktionsformel står reaktanterna till vänster om pilen och produkterna till höger. När kol brinner är kol och syre reaktanter, och koldioxid är produkten.',
 'Hur ser man att det har hänt en kemisk reaktion? Ofta bildas det en gas, så att det bubblar. Det händer när man lägger en brustablett i vatten. Bakpulver ger också gasbubblor av koldioxid, och därför blir en kaka stor i ugnen. Ett ämne kan också byta färg, som när smör blir brunt i en varm stekpanna.',
 'Många reaktioner ger ifrån sig värme. De kallas exoterma. Allt som brinner är exotermt, och en värmepåse blir varm av en exoterm reaktion. Andra reaktioner tar i stället upp värme. De kallas endoterma, och det blir kallare runt omkring. En kylpåse som man lägger på en skadad fot blir kall av en endoterm process.',
 'En kemisk förändring går oftast inte att göra om. En färdig kaka kan man inte göra om till mjöl, ägg och socker igen.'],
 [ch('q1', 'detail', 'Vad kallas de ämnen som finns i början av en reaktion?', ['Reaktanter', 'Produkter', 'Gaser', 'Bubblor'],
     'Ämnena som finns i början kallas reaktanter, och de nya ämnena kallas produkter.', '{反応|はんのう}の{始|はじ}めにある{物質|ぶっしつ}は{反応物|はんのうぶつ}と{呼|よ}ばれます。'),
  tf('q2', 'usage', 'När smör smälter är det en kemisk förändring.', False,
     'När smör smälter i en kastrull blir det flytande, men det är fortfarande smör.', 'バターが{溶|と}けても、バターのままなので{物理変化|ぶつりへんか}です。'),
  ch('q3', 'detail', 'Varför blir en kaka stor i ugnen?', ['Bakpulver ger gasbubblor av koldioxid', 'Smöret smälter', 'Ugnen gör degen exoterm', 'Mjölet byter färg'],
     'Bakpulver ger också gasbubblor av koldioxid, och därför blir en kaka stor i ugnen.', 'ベーキングパウダーから{二酸化炭素|にさんかたんそ}の{泡|あわ}ができるので、ケーキがふくらみます。'),
  tf('q4', 'inference', 'När trä brinner i en öppen spis är det en exoterm reaktion.', True,
     'Allt som brinner är exotermt, och en värmepåse blir varm av en exoterm reaktion.', '{燃|も}えるものはすべて{発熱反応|はつねつはんのう}です。'),
  ch('q5', 'usage', 'Vad händer runt en endoterm reaktion?', ['Det blir kallare', 'Det blir varmare', 'Det börjar brinna', 'Det bildas salt'],
     'De kallas endoterma, och det blir kallare runt omkring.', '{吸熱反応|きゅうねつはんのう}では{周|まわ}りの{熱|ねつ}が{取|と}られるので、{冷|つめ}たくなります。')])
conv = ('Ni pratar om kemi i köket och i vardagen.',
 ['Vilka kemiska förändringar ser du när du lagar mat?', 'Har du använt en värmepåse eller en kylpåse? När?',
  'Vad bakar du helst, och använder du bakpulver?', 'Vilka förändringar i naturen är fysikaliska, tror du?'])
fo(192, 'reaktanter-och-produkter', 'Reaktanter och produkter', '{反応物|はんのうぶつ}と{生成物|せいせいぶつ}',
   'Lär dig skilja mellan kemiska och fysikaliska förändringar och beskriva vad som händer i en reaktion.',
   '{化学変化|かがくへんか}と{物理変化|ぶつりへんか}を{区別|くべつ}し、{反応|はんのう}で{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'kemi', 'reaktioner'])
