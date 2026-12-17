import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kriget på och under havet', [
 'I de två världskrigen var havet lika viktigt som fronten på land. Länder som Storbritannien och Japan behövde fartyg för att få mat, olja och vapen. Den som kunde stoppa fiendens fartyg kunde vinna kriget utan stora slag.',
 'Det farligaste vapnet var ubåten, ett fartyg som kan gå under vattnet. En ubåt kunde komma nära utan att synas och skjuta en torped, ett långt vapen som åker under vattnet och går av när det träffar. Under första världskriget sänkte ubåtar från Tyskland tusentals fartyg. År 1915 sänktes ett stort fartyg med passagerare, och över tusen människor dog. Haven var också fulla av sjöminor, som låg i vattnet och gick av när ett fartyg körde på dem.',
 'Under andra världskriget lärde man sig att skydda sig bättre. Handelsfartygen seglade över Atlanten i stora konvojer, med hundra fartyg eller fler. Jagare, snabba krigsfartyg, eskorterade dem och jagade ubåtarna. Ändå sänktes många fartyg, och tusentals sjömän dog i det kalla vattnet.',
 'I Stilla havet såg sjöslagen annorlunda ut. Där var hangarfartyget det viktigaste fartyget. Från dess platta däck startade flygplan som kunde anfalla fiendens fartyg långt borta. I flera stora sjöslag mellan Japan och USA såg fartygen aldrig varandra, eftersom striden fördes av flygplan.',
 'Flottorna behövdes också för att föra soldater till fiendens kust. Den största landstigningen i historien skedde i norra Frankrike i juni 1944. Tusentals fartyg förde över soldater, stridsvagnar och lastbilar från England, och på några dagar var mer än hundratusen soldater i land.'],
 [ch('q1', 'detail', 'Hur kunde en ubåt anfalla ett fartyg?', ['Den kom nära utan att synas och sköt en torped', 'Den körde på fartyget', 'Den släppte bomber från luften', 'Den sköt med stora kanoner från land'],
     'En ubåt kunde komma nära utan att synas och skjuta en torped, ett långt vapen som åker under vattnet och går av när det träffar.', '{潜水艦|せんすいかん}は{見|み}えないまま{近|ちか}づき、{水中|すいちゅう}を{進|すす}んで{当|あ}たると{爆発|ばくはつ}する{魚雷|ぎょらい}を{撃|う}つことができました。'),
  tf('q2', 'usage', 'En sjömina ligger i vattnet och går av när ett fartyg kör på den.', True,
     'Haven var också fulla av sjöminor, som låg i vattnet och gick av när ett fartyg körde på dem.', '{海|うみ}には{機雷|きらい}もたくさんあり、{船|ふね}がぶつかると{爆発|ばくはつ}しました。'),
  ch('q3', 'inference', 'Varför seglade handelsfartygen i konvojer?', ['Så att krigsfartyg kunde skydda dem', 'För att det gick snabbare', 'För att de hade för lite olja', 'För att kunna anfalla ubåtar själva'],
     'Jagare, snabba krigsfartyg, eskorterade dem och jagade ubåtarna.', '{速|はや}い{軍艦|ぐんかん}である{駆逐艦|くちくかん}が{商船|しょうせん}を{護衛|ごえい}し、{潜水艦|せんすいかん}を{追|お}いかけました。'),
  tf('q4', 'detail', 'I sjöslagen i Stilla havet sköt fartygen alltid direkt på varandra.', False,
     'I flera stora sjöslag mellan Japan och USA såg fartygen aldrig varandra, eftersom striden fördes av flygplan.', '{日本|にほん}とアメリカの{大|おお}きな{海戦|かいせん}のいくつかでは、{戦|たたか}いが{飛行機|ひこうき}で{行|おこな}われたため、{船|ふね}どうしは{一度|いちど}も{相手|あいて}を{見|み}ませんでした。'),
  ch('q5', 'detail', 'Var skedde den största landstigningen i historien?', ['I norra Frankrike', 'På Hawaii', 'I Japan', 'I Norge'],
     'Den största landstigningen i historien skedde i norra Frankrike i juni 1944.', '{歴史上|れきしじょう}{最大|さいだい}の{上陸作戦|じょうりくさくせん}は、1944{年|ねん}6{月|がつ}にフランス{北部|ほくぶ}のノルマンディーで{行|おこな}われました。')])
conv = ('Ni pratar om kriget till sjöss i de två världskrigen.',
 ['Varför tror du att havet var så viktigt för länder som Storbritannien och Japan?', 'Hur tror du att det var att arbeta på ett handelsfartyg i en konvoj?',
  'Vad vet du om sjöslagen i Stilla havet?', 'Varför tror du att en landstigning är så svår att göra?'])
fd(464, 'sjostrider-och-ubatar', 'Sjöstrider och ubåtar', '{海戦|かいせん}と{潜水艦|せんすいかん}',
   'Lär dig förklara varför kriget till sjöss var så viktigt i de två världskrigen och hur ubåtar, minor och flygplan förändrade det. Du kan också beskriva hur fartygen skyddade sig och hur soldater fördes över havet.',
   '{二|ふた}つの{世界大戦|せかいたいせん}で{海|うみ}の{戦争|せんそう}がなぜそれほど{重要|じゅうよう}だったか、{潜水艦|せんすいかん}や{機雷|きらい}、{飛行機|ひこうき}がそれをどう{変|か}えたかを{説明|せつめい}できるようになります。また、{船|ふね}がどのように{身|み}を{守|まも}り、{兵士|へいし}がどのように{海|うみ}を{渡|わた}って{運|はこ}ばれたかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'världskrigen'])
