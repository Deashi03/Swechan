import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från krig till kallt krig', [
 'Våren 1945 var andra världskriget på väg mot sitt slut i Europa. I maj kom befrielsen för Danmark och Norge, och den 8 maj kapitulerade Tyskland. I Asien fortsatte kriget. I augusti fällde USA atombomber över Hiroshima och Nagasaki, och kort därefter kapitulerade också Japan.',
 'När soldaterna kom in i de tyska koncentrationslägren såg världen vad som hade hänt. Omkring sex miljoner judar och många andra människor hade dödats. Det kallas i dag Förintelsen. År 1948 bestämde länderna i FN att folkmord är ett brott som alltid ska straffas, var det än händer.',
 'Efter kriget fanns det två supermakter: USA och Sovjetunionen. De hade helt olika idéer om hur ett samhälle ska styras. I USA fanns fria val och privata företag, men i Sovjetunionen bestämde ett enda parti, och staten ägde företagen. Europa delades i två delar, och konflikten fick namnet kalla kriget. Den kallades kall eftersom supermakterna aldrig krigade direkt mot varandra.',
 'Ändå var många rädda. Båda supermakterna hade atombomber, och ett nytt krig kunde förstöra hela städer. Sverige var neutralt, men man byggde tusentals skyddsrum i källare och under jorden. Man testade också flyglarmet regelbundet. Det görs fortfarande i dag, fyra gånger om året.',
 'Den 9 november 1989 föll muren i Berlin, och människor från öst och väst kunde mötas igen. Två år senare, 1991, upplöstes Sovjetunionen. Kalla kriget var slut, och många hoppades på en lång tid av fred.',
 ], [
  ch('q1', 'detail', 'När kapitulerade Tyskland?', ['Den 8 maj 1945', 'Den 9 november 1989', 'I augusti 1945', 'År 1948'],
     'I maj kom befrielsen för Danmark och Norge, och den 8 maj kapitulerade Tyskland.', '5{月|がつ}にデンマークとノルウェーが{解放|かいほう}され、5{月|がつ}8{日|にち}にドイツが{降伏|こうふく}しました。'),
  tf('q2', 'detail', 'År 1948 bestämde FN att folkmord ska straffas.', True,
     'År 1948 bestämde länderna i FN att folkmord är ett brott som alltid ska straffas, var det än händer.', '1948{年|ねん}、{国連|こくれん}の{国々|くにぐに}は、ジェノサイドはどこで{起|お}きても{必|かなら}ず{罰|ばっ}せられるべき{犯罪|はんざい}だと{決|き}めました。'),
  ch('q3', 'usage', 'Varför kallas konflikten kalla kriget?', ['Supermakterna krigade aldrig direkt mot varandra', 'Det var mycket kallt i Europa', 'Kriget fördes mest på vintern', 'Det började i Sovjetunionen'],
     'Den kallades kall eftersom supermakterna aldrig krigade direkt mot varandra.', '{超大国|ちょうたいこく}どうしが{直接|ちょくせつ}{戦争|せんそう}をしなかったので、「{冷|つめ}たい」{戦争|せんそう}と{呼|よ}ばれました。'),
  ch('q4', 'inference', 'Varför byggde Sverige skyddsrum under kalla kriget?', ['Man var rädd för ett krig med atombomber', 'Man behövde fler förråd', 'Sverige var med i kriget', 'Man ville ha fler bostäder'],
     'Båda supermakterna hade atombomber, och ett nytt krig kunde förstöra hela städer.', '{両方|りょうほう}の{超大国|ちょうたいこく}が{原子爆弾|げんしばくだん}を{持|も}っていて、{新|あたら}しい{戦争|せんそう}が{起|お}これば{町|まち}がまるごと{破壊|はかい}されるおそれがありました。'),
  tf('q5', 'inference', 'Flyglarmet i Sverige används inte längre.', False,
     'Det görs fortfarande i dag, fyra gånger om året.', '{空襲警報|くうしゅうけいほう}のテストは、{今|いま}でも{年|ねん}に4{回|かい}{行|おこな}われています。'),
 ])
conv = ('Ni pratar om krigets slut och om kalla kriget.',
 ['Varför är det viktigt att minnas Förintelsen?', 'Vet du var det närmaste skyddsrummet finns där du bor?',
  'Hur minns man atombomberna i Japan i dag?', 'Finns det supermakter i världen i dag? Vilka?'])
fd(92, 'krigets-slut-och-kalla-kriget', 'Krigets slut och kalla kriget', '{戦争|せんそう}の{終|お}わりと{冷戦|れいせん}',
   'Lär dig berätta hur andra världskriget slutade, vad världen fick veta om lägren och varför freden efter kriget blev ett kallt krig mellan två supermakter.',
   '{第二次世界大戦|だいにじせかいたいせん}がどのように{終|お}わったか、{世界|せかい}が{収容所|しゅうようじょ}について{何|なに}を{知|し}ったか、そして{戦後|せんご}の{平和|へいわ}がなぜ{二|ふた}つの{超大国|ちょうたいこく}の{冷戦|れいせん}になったのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'kalla kriget'])
