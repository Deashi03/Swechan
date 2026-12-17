import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Lilla Ellen kommer', [
 'Sara och Johan väntade sitt första barn i april. När förlossningen började fick Sara lustgas mot smärtan. Men efter många timmar gick det inte längre, och läkaren bestämde att det fick bli kejsarsnitt.',
 'Allt gick bra. Barnmorskan kontrollerade att barnet andades och att luftvägarna var fria. Johan fick klippa navelsträngen. Sedan lade de den lilla flickan hud mot hud på Johans bröst, medan läkarna tog hand om Sara. De kallade henne Ellen.',
 'På hösten var Sara tillbaka på jobbet, och Johan var föräldraledig. Han gick med i en föräldragrupp som BVC hade ordnat. På tisdagarna gick de på babysim, och på torsdagarna satt han på kafé med de andra papporna. – Nu är du en riktig lattepappa, skrattade Sara.',
 'När Ellen var ett halvt år bjöd de hela släkten på fest. Johans pappa ställde fram ett långbord i trädgården, så att alla vuxna fick plats. Kusinerna fick ett eget barnbord med saft och bullar.',
 'Mitt i festen höll mormor ett kort tal. – För trettio år sedan fick pappor nästan aldrig vara hemma med sina barn, sa hon. Nu ser jag Johan med Ellen och blir så glad. Alla höjde sina glas för den lilla.'],
 [ch('q1', 'detail', 'Vad fick Sara mot smärtan?', ['Lustgas', 'Ett kejsarsnitt', 'En kudde', 'Vatten'],
     'När förlossningen började fick Sara lustgas mot smärtan.', '{痛|いた}みを{和|やわ}らげるために{笑気|しょうき}ガスを{使|つか}いました。'),
  tf('q2', 'detail', 'Barnmorskan klippte navelsträngen.', False,
     'Johan fick klippa navelsträngen.', 'へその{緒|お}を{切|き}ったのはヨハンです。'),
  ch('q3', 'usage', 'Vad betyder det att Ellen låg hud mot hud på Johans bröst?', ['Hon låg utan kläder direkt mot hans kropp.', 'Hon låg i en säng bredvid honom.', 'Hon hade varma kläder på sig.', 'Hon låg i en vagn.'],
     'Sedan lade de den lilla flickan hud mot hud på Johans bröst, medan läkarna tog hand om Sara.', '{服|ふく}を{着|き}ないで、{直接|ちょくせつ}ヨハンの{胸|むね}の{上|うえ}に{寝|ね}かせたということです。'),
  ch('q4', 'detail', 'Var satt barnen på festen?', ['Vid ett eget barnbord', 'Vid långbordet', 'I köket', 'På gräset'],
     'Kusinerna fick ett eget barnbord med saft och bullar.', 'いとこたちは{子|こ}ども{用|よう}のテーブルに{座|すわ}りました。'),
  tf('q5', 'inference', 'Mormor tycker att det är bra att pappor är hemma med sina barn.', True,
     'Nu ser jag Johan med Ellen och blir så glad.', 'ヨハンがエレンと{一緒|いっしょ}にいるのを{見|み}てうれしいと{言|い}っているので、よいことだと{思|おも}っています。')],
)
conv = ('Ni pratar om att få barn och om föräldraledighet.',
 ['Vad vet du om föräldraledighet i Sverige?', 'Vad tycker du om ordet lattepappa?',
  'Hur firar man ett nytt barn i din familj?', 'Hur skiljer sig förlossningar och föräldraledighet i Japan och i Sverige?'])
v4(93, 'ett-nytt-barn-i-familjen', 'Ett nytt barn i familjen', '{家族|かぞく}に{赤|あか}ちゃんが{生|う}まれる',
   'Lär dig berätta om en förlossning, om livet som föräldraledig och om en fest med hela släkten.',
   '{出産|しゅっさん}、{育休中|いくきゅうちゅう}の{生活|せいかつ}、{親戚|しんせき}みんなで{開|ひら}くお{祝|いわ}いについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'föräldraledighet'])
