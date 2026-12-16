import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.antändningstemperatur.1', examples=[
 {'sv': 'Papper har en antändningstemperatur på ungefär 230 grader.', 'ja': '{紙|かみ}の{発火点|はっかてん}はおよそ 230 {度|ど}です。'},
 {'sv': 'När träet når sin antändningstemperatur börjar det brinna.', 'ja': '{木|き}が{発火点|はっかてん}に{達|たっ}すると、{燃|も}え{始|はじ}めます。'}],
 explanation={'sv': 'Antändningstemperaturen är olika för olika ämnen. Ett ämne börjar inte brinna förrän det har blivit så varmt. Därför kan man inte tända en stor bit trä direkt med en tändsticka, men tunna pinnar och papper blir snabbt varma nog. I brandtriangeln är det värmen som ska nå upp till antändningstemperaturen.',
  'ja': '{発火点|はっかてん}は{物質|ぶっしつ}によって{違|ちが}います。その{温度|おんど}になるまで、{物質|ぶっしつ}は{燃|も}え{始|はじ}めません。だから{大|おお}きな{木|き}の{塊|かたまり}はマッチですぐには{火|ひ}がつきませんが、{細|ほそ}い{枝|えだ}や{紙|かみ}はすぐに{十分|じゅうぶん}{熱|あつ}くなります。{燃焼|ねんしょう}の{三要素|さんようそ}では、{熱|ねつ}が{発火点|はっかてん}まで{上|あ}がることが{必要|ひつよう}です。'})
fix('s.glöd.1', explanation={'sv': 'Glöd är de röda, heta resterna av en eld, när det inte längre finns några lågor. Glöd kan vara mycket het länge och kan lätt bränna huden eller starta en ny brand. Därför ska man släcka glöden med vatten när man har grillat eller haft en eld ute. Ordet kan också användas om en stark känsla.',
 'ja': '「glöd」は、もう{炎|ほのお}がない{火|ひ}の、{赤|あか}く{熱|あつ}い{残|のこ}りです。{燠火|おきび}は{長|なが}い{間|あいだ}とても{熱|あつ}いままで、やけどをしたり{新|あたら}しい{火事|かじ}を{起|お}こしたりしやすいです。そのため、バーベキューやキャンプファイヤーのあとは{水|みず}で{消|け}すべきです。{強|つよ}い{感情|かんじょう}を{表|あらわ}す{比喩|ひゆ}としても{使|つか}います。'})
reading = ('Vad händer när något brinner?', [
 'När något brinner reagerar ett bränsle med syret i luften. Det kallas förbränning. Bränslet kan vara trä, kol, olja eller gas. Vid förbränningen bildas värme och ljus, och den ljusa, heta delen av elden kallas låga. Det bildas också nya ämnen, oftast koldioxid och vattenånga.',
 'Syret i luften är tvåatomigt, och därför skriver man O₂ i en reaktionsformel. När metan brinner kan reaktionen skrivas CH₄ + 2O₂ → CO₂ + 2H₂O. Förhållandet mellan metan och syre är alltså 1 till 2. Om det finns mer syre än som behövs, finns syret i överskott, och en del blir kvar efteråt.',
 'Ett ämne börjar inte brinna av sig själv. Först måste det värmas till sin antändningstemperatur. Papper börjar till exempel brinna vid ungefär 230 grader. Därför tänder man papper och tunna pinnar först, innan man lägger på större bitar trä.',
 'Brandtriangeln visar de tre saker som en eld behöver: bränsle, syre och värme. Tar man bort en av dem slocknar elden. Vatten tar bort värme. Om det brinner i en stekpanna kan man i stället kväva elden med ett lock, så att inget syre kommer till.',
 'När lågorna har slocknat ligger det ofta glöd kvar, röda bitar som fortfarande är mycket heta. Glöden kan starta en ny eld, och därför ska man släcka den ordentligt när man har grillat eller eldat ute.'],
 [ch('q1', 'detail', 'Vilka ämnen bildas oftast vid förbränning?', ['Koldioxid och vattenånga', 'Syre och kväve', 'Salt och vatten', 'Väte och syre'],
     'Det bildas också nya ämnen, oftast koldioxid och vattenånga.', '{燃焼|ねんしょう}では、たいてい{二酸化炭素|にさんかたんそ}と{水蒸気|すいじょうき}ができます。'),
  ch('q2', 'usage', 'Vad betyder det att syret finns i överskott?', ['Det finns mer syre än som behövs', 'Det fattas syre', 'Syret är tvåatomigt', 'Syret har tagit slut'],
     'Om det finns mer syre än som behövs, finns syret i överskott, och en del blir kvar efteråt.', '{必要|ひつよう}な{量|りょう}より{酸素|さんそ}が{多|おお}いと、{酸素|さんそ}は{過剰|かじょう}で、{一部|いちぶ}が{残|のこ}ります。'),
  tf('q3', 'detail', 'Papper börjar brinna vid ungefär 100 grader.', False,
     'Papper börjar till exempel brinna vid ungefär 230 grader.', '{紙|かみ}が{燃|も}え{始|はじ}めるのは{約|やく}230{度|ど}です。'),
  tf('q4', 'inference', 'Ett lock på en brinnande stekpanna tar bort ett av hörnen i brandtriangeln.', True,
     'Om det brinner i en stekpanna kan man i stället kväva elden med ett lock, så att inget syre kommer till.', 'ふたをすると{酸素|さんそ}が{入|はい}らなくなり、{三要素|さんようそ}の{一|ひと}つがなくなります。'),
  ch('q5', 'detail', 'Varför ska man släcka glöden ordentligt?', ['Den kan starta en ny eld', 'Den luktar illa', 'Den blir till vatten', 'Den blir snabbt kall'],
     'Glöden kan starta en ny eld, och därför ska man släcka den ordentligt när man har grillat eller eldat ute.', '{燠火|おきび}は{新|あたら}しい{火事|かじ}を{起|お}こすことがあるので、しっかり{消|け}す{必要|ひつよう}があります。')])
conv = ('Ni pratar om eld, grillning och säkerhet hemma.',
 ['Hur tänder du en eld i en grill eller en kamin?', 'Vad skulle du göra om det började brinna i en stekpanna?',
  'Har ni brandvarnare hemma? Hur ofta kontrollerar ni dem?', 'Vilka bränslen används för att värma hus i Sverige och i Japan?'])
fo(202, 'forbranning', 'Förbränning', '{燃焼|ねんしょう}',
   'Lär dig förklara vad som händer när något brinner, vad en eld behöver och hur man släcker den säkert.',
   'ものが{燃|も}えるときに{何|なに}が{起|お}こるか、{火|ひ}に{何|なに}が{必要|ひつよう}か、そして{安全|あんぜん}な{消|け}し{方|かた}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'förbränning'])
