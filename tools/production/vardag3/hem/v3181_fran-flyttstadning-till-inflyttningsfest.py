import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Lisa och Per flyttar', [
 'Lisa och Per har bott i en liten etta i sex år. Nu har de fått en större lägenhet i ett annat område. På fredagen bär de ut de sista lådorna. Sedan ska de flyttstäda.',
 'De städar i hela lägenheten, även ugnen och kylskåpet. Det tar nästan hela dagen. På kvällen lämnar de nycklarna till hyresvärden. – Jag kommer att sakna den här lägenheten, säger Lisa. Från köket såg hon ut över den lugna innergården, och hon tyckte om att höra barnen på lekplatsen.',
 'Det nya huset är större. I källaren finns ett cykelrum, så att de inte behöver ha cyklarna på balkongen. Högst upp i huset har de också ett vindsförråd, där de ställer julsakerna och sommarkläderna.',
 'Två veckor senare har de inflyttningsfest. Tolv vänner kommer, och alla vill se lägenheten. Per visar runt, och Lisa bjuder på mat i köket.',
 'Mitt i festen kommer en vän ut från toaletten. – Förlåt, men det finns inget toalettpapper, säger han. Pappershållaren är tom. Per letar i alla lådor, men det finns inget. Till slut springer han till affären på hörnet. – Vi har tänkt på allt utom det viktigaste, skrattar Lisa.'],
 [ch('q1', 'detail', 'Vad gör Lisa och Per innan de lämnar nycklarna?', ['De flyttstädar hela lägenheten.', 'De har inflyttningsfest.', 'De handlar toalettpapper.', 'De målar om köket.'],
     'Sedan ska de flyttstäda.', '{鍵|かぎ}を{返|かえ}す{前|まえ}に、{退去時|たいきょじ}の{掃除|そうじ}をします。'),
  ch('q2', 'inference', 'Vad kommer Lisa att sakna?', ['Utsikten över innergården och ljudet från lekplatsen', 'Cykelrummet', 'Vindsförrådet', 'Den stora lägenheten'],
     'Från köket såg hon ut över den lugna innergården, och hon tyckte om att höra barnen på lekplatsen.', 'リサは{台所|だいどころ}から{中庭|なかにわ}を{眺|なが}め、{遊|あそ}び{場|ば}の{子|こ}どもの{声|こえ}を{聞|き}くのが{好|す}きでした。'),
  tf('q3', 'detail', 'I det nya huset finns ett cykelrum i källaren.', True,
     'I källaren finns ett cykelrum, så att de inte behöver ha cyklarna på balkongen.', '{新|あたら}しい{建物|たてもの}の{地下|ちか}には{駐輪室|ちゅうりんしつ}があります。'),
  ch('q4', 'usage', 'Vad är en inflyttningsfest?', ['En fest när man har flyttat in i en ny bostad', 'En fest när man flyttar hemifrån', 'En fest på innergården', 'En fest för grannarna i det gamla huset'],
     'Två veckor senare har de inflyttningsfest.', '「inflyttningsfest」は、{新|あたら}しい{住|す}まいに{引|ひ}っ{越|こ}したときに{開|ひら}くパーティーです。'),
  tf('q5', 'inference', 'Per hittar toalettpapper i en låda.', False,
     'Per letar i alla lådor, men det finns inget.', 'ペールは{引|ひ}き{出|だ}しを{全部|ぜんぶ}{探|さが}しますが、{見|み}つからず、お{店|みせ}に{走|はし}ります。')])
conv = ('Ni pratar om att flytta och om att bo i ett flerbostadshus.',
 ['Hur många gånger har du flyttat? Vad saknade du mest?', 'Vad måste man göra när man flyttar från en lägenhet i Japan?', 'Har ni inflyttningsfest i Japan? Vad tar man med sig?', 'Vilka gemensamma utrymmen finns där du bor?'])
v3(181, 'fran-flyttstadning-till-inflyttningsfest', 'Från flyttstädning till inflyttningsfest', '{退去|たいきょ}の{掃除|そうじ}から{引|ひ}っ{越|こ}し{祝|いわ}いまで',
   'Lär dig berätta om en flytt, från städningen i den gamla bostaden till festen i den nya, och beskriva utrymmen i ett flerbostadshus.',
   '{古|ふる}い{住|す}まいの{掃除|そうじ}から{新|あたら}しい{住|す}まいでのパーティーまで、{引|ひ}っ{越|こ}しについて{話|はな}し、{集合住宅|しゅうごうじゅうたく}の{共用|きょうよう}スペースを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'flytt'])
