import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Matklubben', [
 'Kenji, Elin, Johan och Yuki har en matklubb. En gång i månaden lagar en av dem middag till de andra, och varje gång väljer de mat från en ny världsdel.',
 'Förra gången var det Johans tur. Han gjorde en stor italiensk pizza på en bakplåt i ugnen. Till efterrätt fanns det en fransk kaka med mycket smör.',
 'Den här gången är det Elins tur. Hon har valt mexikansk mat och gör burritos med bönor, kyckling och grönsaker. – I Sverige äter många tacos på fredagar, säger hon. Men burritos är inte lika vanliga.',
 'Yuki berättar att hon tycker om thailändsk mat. – Den är stark och söt på samma gång. När jag kom till Sverige kändes den exotisk, men nu lagar jag den ofta.',
 'Sedan pratar de om matkultur. – Det japanska köket är mer än sushi, säger Kenji. Vi äter mycket soppa, ris och fisk, och det är viktigt hur maten ser ut på tallriken.',
 'Nästa månad blir det Kenjis tur. – Då lagar jag japansk mat hemma, säger han. Men ingen sushi!',
 ], [
  ch('q1', 'detail', 'Vad gjorde Johan förra gången?', ['En italiensk pizza', 'Mexikanska burritos', 'Thailändsk soppa', 'Japansk sushi'],
     'Han gjorde en stor italiensk pizza på en bakplåt i ugnen.', 'ヨハンはオーブンの{天板|てんばん}で{大|おお}きなイタリアのピザを{作|つく}りました。'),
  tf('q2', 'detail', 'Elin lagar mat från Frankrike.', False,
     'Hon har valt mexikansk mat och gör burritos med bönor, kyckling och grönsaker.', 'エリンはメキシコ{料理|りょうり}を{選|えら}び、ブリトーを{作|つく}ります。'),
  ch('q3', 'usage', 'Vad betyder det att maten kändes exotisk för Yuki?', ['Den kändes ovanlig och kom från långt bort.', 'Den var för stark.', 'Den var billig.', 'Den var svensk.'],
     'När jag kom till Sverige kändes den exotisk, men nu lagar jag den ofta.', '「exotisk」は、{遠|とお}い{国|くに}から{来|き}て、めずらしく{感|かん}じるという{意味|いみ}です。'),
  ch('q4', 'inference', 'Vad vill Kenji visa med sin middag?', ['Att det japanska köket är mer än sushi', 'Att sushi är bäst', 'Att svensk mat är god', 'Att han inte kan laga mat'],
     '– Det japanska köket är mer än sushi, säger Kenji.', 'ケンジは、{日本料理|にほんりょうり}はすしだけではないことを{見|み}せたいと{思|おも}っています。'),
  tf('q5', 'detail', 'Matklubben väljer mat från en ny världsdel varje gång.', True,
     'En gång i månaden lagar en av dem middag till de andra, och varje gång väljer de mat från en ny världsdel.', '{毎回|まいかい}、{新|あたら}しい{地域|ちいき}の{料理|りょうり}を{選|えら}びます。'),
 ])
conv = ('Ni pratar om mat från olika länder och om matkultur.',
 ['Vilken mat från ett annat land tycker du bäst om?', 'Vad tycker du är exotisk mat?', 'Vad hör till den japanska matkulturen, tycker du?', 'Vilken rätt skulle du laga om du hade en matklubb?'])
v2(88, 'mat-fran-olika-varldsdelar', 'Mat från olika världsdelar', '{世界|せかい}のいろいろな{地域|ちいき}の{料理|りょうり}',
   'Lär dig prata om mat från olika länder, säga var en rätt kommer ifrån och jämföra matkulturen i olika delar av världen.',
   'いろいろな{国|くに}の{料理|りょうり}について{話|はな}し、ある{料理|りょうり}がどこから{来|き}たかを{言|い}って、{世界|せかい}の{各地|かくち}の{食文化|しょくぶんか}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['mat', 'kultur', 'världen'])
