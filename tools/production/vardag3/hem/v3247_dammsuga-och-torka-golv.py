import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Storstädning före besöket', [
 'På lördag kommer Takeshis föräldrar från Japan på besök. På fredag eftermiddag bestämmer han och hans sambo Elin att de ska storstäda lägenheten.',
 'De har en robotdammsugare, men den har fastnat under soffan igen, och den kommer inte in i hörnen. Under sängen hittar Elin stora dammråttor. – Den här gången tar vi den vanliga dammsugaren, säger hon.',
 'Efter fem minuter slutar dammsugaren att suga. Dammsugarpåsen är full, och Takeshi får springa till affären och köpa nya. Sedan byter han till det smala munstycket och dammsuger längs alla väggar.',
 'I hallen är det mycket smuts från skorna. Elin sopar golvet och tar upp gruset på en skyffel. Sedan tar Takeshi fram moppen från städskåpet. Han moppar köksgolvet, och Elin våttorkar golvet i hallen med en trasa.',
 'När de är klara sätter de sig i soffan. – Mina föräldrar tar av sig skorna i hallen ändå, säger Takeshi, men nu kan de gå på golvet i strumpor. – Det kan vi också, skrattar Elin.',
 ], [
  ch('q1', 'detail', 'Varför använder de inte robotdammsugaren?', ['Den har fastnat och kommer inte in i hörnen.', 'Den är trasig.', 'Den är för dyr att använda.', 'Den har ingen påse.'],
     'De har en robotdammsugare, men den har fastnat under soffan igen, och den kommer inte in i hörnen.', 'ロボット{掃除機|そうじき}はソファの{下|した}で{引|ひ}っかかっていて、{隅|すみ}にも{入|はい}れません。'),
  ch('q2', 'detail', 'Vad hittar Elin under sängen?', ['Dammråttor', 'En skyffel', 'Ett munstycke', 'Smuts från skorna'],
     'Under sängen hittar Elin stora dammråttor.', 'エリンはベッドの{下|した}で{大|おお}きな{綿|わた}ぼこりを{見|み}つけます。'),
  tf('q3', 'inference', 'Dammsugaren slutar att suga eftersom påsen är full.', True,
     'Dammsugarpåsen är full, och Takeshi får springa till affären och köpa nya.', '{紙|かみ}パックがいっぱいになったので、{掃除機|そうじき}が{吸|す}わなくなりました。'),
  ch('q4', 'usage', 'Vad gör Elin med skyffeln?', ['Hon tar upp gruset på den.', 'Hon torkar golvet med den.', 'Hon dammsuger med den.', 'Hon sätter den på dammsugaren.'],
     'Elin sopar golvet och tar upp gruset på en skyffel.', 'エリンは{床|ゆか}を{掃|は}いて、{砂利|じゃり}をちりとりに{取|と}ります。'),
  tf('q5', 'detail', 'Takeshi våttorkar golvet i hallen.', False,
     'Han moppar köksgolvet, och Elin våttorkar golvet i hallen med en trasa.', '{玄関|げんかん}の{床|ゆか}を{水|みず}ぶきするのはエリンで、タケシは{台所|だいどころ}の{床|ゆか}にモップをかけます。'),
 ])
conv = ('Ni pratar om att städa golven hemma.',
 ['Hur ofta dammsuger du?', 'Vad tycker du om robotdammsugare?', 'Tar man av sig skorna inomhus i Sverige och i Japan?', 'Vilket städjobb tycker du sämst om?'])
v3(247, 'dammsuga-och-torka-golv', 'Dammsuga och torka golv', '{掃除機|そうじき}がけと{床|ゆか}ふき',
   'Lär dig berätta hur du gör rent golven hemma och vad du behöver för att göra det.',
   '{家|いえ}の{床|ゆか}をどうやってきれいにするか、そのために{何|なに}が{必要|ひつよう}かを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'städning', 'hemmet'])
