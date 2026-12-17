import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kriget som stod still', [
 'När första världskriget började 1914 trodde många att det skulle vara slut före jul. Men redan efter några månader stod fronten i Belgien och Frankrike nästan helt still. Båda sidor hade grävt skyttegravar från Nordsjön ända till Schweiz. Ett sådant krig kallas ställningskrig.',
 'Mellan de två sidornas skyttegravar låg ingenmansland, en bit mark där ingen sida hade makten. Marken var full av hål efter granater, och där fanns inga träd eller hus kvar. Den som sprang över ingenmansland kunde inte skydda sig. Det berodde framför allt på kulsprutan, ett vapen som sköt många kulor mycket snabbt efter varandra. Några få soldater med en kulspruta kunde stoppa hundratals som anföll.',
 'Arméerna sökte nya vapen. Från 1915 använde båda sidor giftgas, som kunde skada lungorna och ögonen. Snart fick alla soldater en gasmask, som de måste ta på sig så fort gasen kom.',
 'Generalerna planerade stora offensiver för att få ett genombrott, alltså ta sig igenom fiendens försvar. Under slaget vid Somme 1916 dog eller skadades över en miljon soldater, men fronten flyttades bara några kilometer. Kriget blev ett utnötningskrig. Till slut handlade det om vem som hade flest soldater, mest mat och mest vapen kvar.',
 'För att komma över skyttegravar och taggtråd byggde Storbritannien ett nytt vapen: stridsvagnen. Den kördes för första gången vid Somme 1916. Den hade tjockt pansar av metall som skyddade besättningen mot kulorna. De första stridsvagnarna var långsamma och gick ofta sönder, men de visade hur krig skulle föras i framtiden.'],
 [ch('q1', 'usage', 'Vad var ingenmansland?', ['Marken mellan de två sidornas skyttegravar', 'Ett land som inte var med i kriget', 'En stad som alla hade lämnat', 'Ett läger bakom fronten'],
     'Mellan de två sidornas skyttegravar låg ingenmansland, en bit mark där ingen sida hade makten.', '{両軍|りょうぐん}の{塹壕|ざんごう}の{間|あいだ}には、どちらの{側|がわ}も{支配|しはい}していない{中間地帯|ちゅうかんちたい}がありました。'),
  ch('q2', 'inference', 'Varför var det så farligt att anfalla över ingenmansland?', ['På grund av kulsprutan', 'På grund av kylan', 'Det fanns djur där', 'Marken var för hård'],
     'Det berodde framför allt på kulsprutan, ett vapen som sköt många kulor mycket snabbt efter varandra.', 'それは{主|おも}に、{多|おお}くの{弾|たま}を{次々|つぎつぎ}に{速|はや}く{撃|う}てる{機関銃|きかんじゅう}のせいでした。'),
  tf('q3', 'detail', 'Soldaterna fick gasmasker för att skydda sig mot giftgas.', True,
     'Snart fick alla soldater en gasmask, som de måste ta på sig så fort gasen kom.', 'まもなく、すべての{兵士|へいし}がガスマスクを{持|も}ち、ガスが{来|く}るとすぐにつけなければなりませんでした。'),
  tf('q4', 'detail', 'Offensiven vid Somme flyttade fronten långt.', False,
     'Under slaget vid Somme 1916 dog eller skadades över en miljon soldater, men fronten flyttades bara några kilometer.', 'ソンムの{戦|たたか}いでは100{万人|まんにん}{以上|いじょう}が{死傷|ししょう}しましたが、{前線|ぜんせん}は{数|すう}キロしか{動|うご}きませんでした。'),
  ch('q5', 'detail', 'Vad skyddade besättningen i stridsvagnen?', ['Tjockt pansar av metall', 'Taggtråd runt vagnen', 'En gasmask', 'En skyttegrav'],
     'Den hade tjockt pansar av metall som skyddade besättningen mot kulorna.', '{戦車|せんしゃ}には{金属|きんぞく}の{厚|あつ}い{装甲|そうこう}があり、{乗員|じょういん}を{弾|たま}から{守|まも}りました。')])
conv = ('Ni pratar om första världskriget och de nya vapnen.',
 ['Varför tror du att kriget inte tog slut före jul, som många trodde?', 'Vilket av de nya vapnen tycker du förändrade kriget mest?',
  'Hur tror du att det var att leva i en skyttegrav i flera månader?', 'Vad vet du om Japans roll i första världskriget?'])
fd(450, 'stallningskrig-och-genombrott', 'Ställningskrig och genombrott', '{陣地戦|じんちせん}と{突破|とっぱ}',
   'Lär dig förklara varför fronten i första världskriget stod still i flera år och varför det var så svårt att anfalla. Du kan också beskriva vilka nya vapen arméerna använde för att få ett genombrott.',
   '{第一次世界大戦|だいいちじせかいたいせん}で{前線|ぜんせん}が{何年|なんねん}も{動|うご}かなかった{理由|りゆう}と、{攻撃|こうげき}がとても{難|むずか}しかった{理由|りゆう}を{説明|せつめい}できるようになります。また、{突破|とっぱ}のために{軍隊|ぐんたい}が{使|つか}った{新|あたら}しい{兵器|へいき}についても{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'första världskriget'])
