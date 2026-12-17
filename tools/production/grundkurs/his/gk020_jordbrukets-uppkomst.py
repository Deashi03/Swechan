import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.bördig.1', explanation={
    'sv': 'Bördig används om jord och mark där växter växer bra. Bördig jord innehåller mycket av det som växter behöver, och den har tillräckligt med vatten. Det område i Mellanöstern där jordbruket började kallas ofta Bördiga halvmånen.',
    'ja': '「bördig」は、{植物|しょくぶつ}がよく{育|そだ}つ{土|つち}や{土地|とち}について{使|つか}います。{肥沃|ひよく}な{土|つち}には{植物|しょくぶつ}に{必要|ひつよう}なものが{多|おお}く{含|ふく}まれ、{水|みず}も{十分|じゅうぶん}にあります。{農業|のうぎょう}が{始|はじ}まった{中東|ちゅうとう}の{地域|ちいき}は、よく「Bördiga halvmånen（{肥沃|ひよく}な{三日月地帯|みかづきちたい}）」と{呼|よ}ばれます。'})

fix('s.jordbruk.1', defSv='Att odla jorden och ha djur för att göra mat.',
    defJa='{土地|とち}を{耕|たがや}して{作物|さくもつ}を{育|そだ}てたり{家畜|かちく}を{飼|か}ったりして、{食料|しょくりょう}を{作|つく}ること。')
fix('s.bonde.1', examples=[
 {'sv': 'Bonden arbetar ute på sin gård.', 'ja': '{農家|のうか}の{人|ひと}が{自分|じぶん}の{農場|のうじょう}で{外|そと}の{仕事|しごと}をしています。'}])
fix('s.säd.1', explanation={
 'sv': 'Säd är ett gammalt ord för spannmål, alltså vete, råg, korn och havre. Man kan mena både själva kornen och växterna som de sitter på. Ordet används mest i historiska texter och i uttryck som att så säd. I dag säger man oftare spannmål.',
 'ja': '「säd」は、{小麦|こむぎ}、ライ{麦|むぎ}、{大麦|おおむぎ}、オーツ{麦|むぎ}などの{穀物|こくもつ}を{表|あらわ}す{古|ふる}い{言葉|ことば}です。{粒|つぶ}そのものも、それがついている{植物|しょくぶつ}も{指|さ}します。{主|おも}に{歴史|れきし}の{文章|ぶんしょう}や「så säd（{種|たね}をまく）」のような{表現|ひょうげん}で{使|つか}います。{今|いま}は「spannmål」のほうがよく{使|つか}われます。'})
reading = ('När jordbruket började', [
 'Länge levde alla människor som jägare och samlare. Sedan började man på några platser att odla växter och ha djur. Det kallas jordbruk. Det första jordbruket började i Mellanöstern för ungefär 11 000 år sedan.',
 'Där fanns det bördig jord nära stora floder. I bördig jord växer mycket, och därför var platsen bra för odling. Människorna sparade de största kornen och satte dem i jorden nästa år. På så sätt blev säden bättre och bättre.',
 'En bonde odlade säd på en åker och hade djur, till exempel får. Bönderna måste skydda sina åkrar mot vilda djur som ville äta säden. Det var ett tungt arbete, och därför måste alla i familjen och i byn samarbeta, till exempel när säden skulle tas in på hösten.',
 'Jordbruket spred sig långsamt till Europa. Till Sverige kom det för ungefär 6 000 år sedan, först i söder. Bönderna i Norden måste anpassa sig till ett kallare klimat och en kortare sommar.',
 'Jordbruket förändrade livet. Bönderna kunde spara mat till vintern, och fler människor kunde bo på samma plats. Byarna växte, och människorna fick en ny gemenskap: de bodde, arbetade och firade tillsammans hela året.'],
 [ch('q1', 'detail', 'Var började det första jordbruket, enligt texten?', ['I Mellanöstern', 'I Norden', 'I Japan', 'På Grönland'],
     'Det första jordbruket började i Mellanöstern för ungefär 11 000 år sedan.', '{最初|さいしょ}の{農業|のうぎょう}は、{約|やく}1{万|まん}1000{年前|ねんまえ}に{中東|ちゅうとう}で{始|はじ}まりました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Vid floden var jorden …, så det växte mycket där.”', ['bördig', 'bofast', 'ätlig', 'permanent'],
     'I bördig jord växer mycket, och därför var platsen bra för odling.', '{植物|しょくぶつ}がよく{育|そだ}つ{土|つち}は「bördig（{肥沃|ひよく}な）」と{言|い}います。'),
  tf('q3', 'detail', 'Säden blev bättre eftersom människorna sparade de största kornen.', True,
     'Människorna sparade de största kornen och satte dem i jorden nästa år.', '{人々|ひとびと}はいちばん{大|おお}きな{粒|つぶ}を{取|と}っておき、{次|つぎ}の{年|とし}に{土|つち}に{植|う}えました。'),
  ch('q4', 'inference', 'Varför var det svårare att vara bonde i Norden?', ['Klimatet var kallare och sommaren kortare', 'Jorden var för bördig', 'Det fanns inga floder', 'Det fanns inga djur'],
     'Bönderna i Norden måste anpassa sig till ett kallare klimat och en kortare sommar.', '{北欧|ほくおう}の{農民|のうみん}は、より{寒|さむ}い{気候|きこう}と{短|みじか}い{夏|なつ}に{適応|てきおう}しなければなりませんでした。'),
  tf('q5', 'inference', 'En bonde kunde göra allt arbete ensam, utan hjälp från andra.', False,
     'Det var ett tungt arbete, och därför måste alla i familjen och i byn samarbeta, till exempel när säden skulle tas in på hösten.', '{重|おも}い{仕事|しごと}だったので、{家族|かぞく}や{村|むら}の{全員|ぜんいん}が{協力|きょうりょく}しなければなりませんでした。')])
conv = ('Ni pratar om hur jordbruket förändrade människornas liv.',
 ['Vad var bättre med att vara bonde än med att vara jägare och samlare? Vad var sämre?', 'Vilken mat i ditt land kommer från säd, till exempel ris eller vete?',
  'När behöver människor samarbeta i dag?', 'Var känner du gemenskap: i familjen, på jobbet, i skolan eller någon annanstans?'])
gk(20, 'jordbrukets-uppkomst', 'Jordbrukets uppkomst', '{農業|のうぎょう}の{始|はじ}まり',
   'Lär dig var och hur jordbruket började, hur det kom till Norden och hur det förändrade människornas sätt att bo och leva tillsammans.',
   '{農業|のうぎょう}がどこでどのように{始|はじ}まり、どのように{北欧|ほくおう}に{伝|つた}わったか、そして{人々|ひとびと}の{住|す}み{方|かた}や{共|とも}に{暮|く}らす{方法|ほうほう}をどう{変|か}えたかを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'förhistoria', 'jordbruk'],
   factSources=[('Jordbruket började för omkring 11 000 år sedan i Mellanöstern.', 'Nationalencyklopedin, ”jordbruk”', 'aldrig'),
                ('Jordbruket kom till södra Sverige för omkring 6 000 år sedan, i början av yngre stenåldern.', 'Statens historiska museer (historiska.se), ”Stenåldern”', 'aldrig')])
